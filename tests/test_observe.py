"""Small-market fair prices (src/derived.py) and the price / judgement log (src/observe.py)."""
import copy
from datetime import datetime, timezone

import numpy as np
import pandas as pd
import pytest

from src import daily, derived, observe
from src.config import load_config


def _row(h=2.00, d=3.60, a=3.90, over=1.85, under=2.00, **kw):
    return pd.Series({"div": "E0", "date": pd.Timestamp("2026-12-28"), "Time": "16:00",
                      "home": "Chelsea", "away": "Aston Villa",
                      "AvgH": h, "AvgD": d, "AvgA": a, "Avg>2.5": over, "Avg<2.5": under, **kw})


@pytest.fixture()
def cfg(tmp_path):
    c = copy.deepcopy(load_config())
    c["leagues"] = {"E0": "Premier League"}
    for k in ("cache", "reports"):
        c["paths"][k] = str(tmp_path / k)
    c["paths"]["observations"] = str(tmp_path / "bets/observations.csv")
    c["paths"]["manual_results"] = str(tmp_path / "manual_results.csv")
    return c


# --- derived ---------------------------------------------------------------

def test_implied_rates_recover_the_generating_goals():
    lam, mu, rho = 1.7, 1.1, -0.05
    m = derived.score_matrix(lam, mu, rho)
    tot = np.add.outer(np.arange(m.shape[0]), np.arange(m.shape[0]))
    p = {"H": np.tril(m, -1).sum(), "D": np.trace(m), "A": np.triu(m, 1).sum()}
    got_lam, got_mu, miss = derived.implied_rates(p, m[tot >= 3].sum(), rho)
    assert abs(got_lam - lam) < 1e-3 and abs(got_mu - mu) < 1e-3 and miss < 1e-6


def test_selections_add_up():
    p = derived.selection_probs(derived.score_matrix(1.5, 1.2, -0.05))
    w = {k: v[0] for k, v in p.items()}
    assert w["BTTS_Y"] + w["BTTS_N"] == pytest.approx(1)
    assert w["O15"] + w["U15"] == pytest.approx(1)
    assert w["HCH_H"] + w["HCH_D"] + w["HCH_A"] == pytest.approx(1)
    assert w["HCA_H"] + w["HCA_D"] + w["HCA_A"] == pytest.approx(1)
    assert w["DC_1X"] == pytest.approx(w["H"] + w["D"])
    assert w["HCA_H"] == pytest.approx(w["DC_1X"])      # away gives a goal: home wins or draws
    assert p["DNB_H"][1] == pytest.approx(w["D"])       # draw no bet pushes on the draw
    assert w["H_O05"] * w["A_O05"] != pytest.approx(w["BTTS_Y"])  # rho makes them dependent


def test_settle_value_handicaps_and_push():
    assert derived.settle_value("DNB_H", 1, 1) == "push"
    assert derived.settle_value("DNB_H", 2, 1) == "win"
    assert derived.settle_value("HCH_D", 2, 1) == "win"     # home by exactly one: handicap draw
    assert derived.settle_value("HCH_H", 2, 1) == "lose"
    assert derived.settle_value("HCA_A", 0, 2) == "win"
    assert derived.settle_value("BTTS_N", 3, 0) == "win"


def test_expected_return_and_fair_odds_agree():
    pw, pp = 0.45, 0.25
    fair = derived.fair_odds(pw, pp)
    assert derived.expected_return(fair, pw, pp) == pytest.approx(0)


def test_derive_rows_threshold_includes_safety(cfg):
    rows = {r["selection"]: r for r in derived.derive_rows(_row(), cfg)}
    edge, safety = cfg["value"]["min_edge"], cfg["derived"]["safety"]["HCH_H"]
    r = rows["HCH_H"]
    assert r["min_odds"] == pytest.approx((1 + edge + safety) / r["p_win"])
    assert rows["BTTS_Y"]["min_odds"] == pytest.approx((1 + edge) / rows["BTTS_Y"]["p_win"])
    # the big markets keep the market's own de-vigged price
    assert rows["H"]["fair_odds"] > 2.00
    assert rows["H"]["match_id"] == "20261228-E0-Chelsea-AstonVilla"


def test_no_over_under_price_means_no_rows(cfg):
    assert derived.derive_rows(_row(over=None, under=None), cfg) == []


def test_markets_markdown_lists_each_match(cfg):
    text = daily.markets_markdown(derived.derive_rows(_row(), cfg), "2026-12-28", cfg)
    assert "### Chelsea vs Aston Villa" in text
    assert "20261228-E0-Chelsea-AstonVilla" in text
    assert "Handicap 0:1 Heim" in text          # home gives a goal = virtual 0:1 start
    assert "不是推荐" in text


# --- observe ---------------------------------------------------------------

def _snapshot(cfg):
    reports = observe.Path(cfg["paths"]["reports"])
    reports.mkdir(parents=True)
    pd.DataFrame(derived.derive_rows(_row(), cfg)).to_csv(
        reports / "2026-12-28_markets.csv", index=False)


NOW = datetime(2026, 12, 28, 12, 0, tzinfo=timezone.utc)


def test_add_price_and_lean(cfg, tmp_path):
    _snapshot(cfg)
    r = observe.add("20261228-E0-Chelsea-AstonVilla", "BTTS_Y", cfg, tmp_path, odds=1.95, now=NOW)
    assert r["kind"] == "price" and r["edge_pre"] == pytest.approx(1.95 * r["p_win_pre"] - 1, abs=1e-3)
    observe.add("20261228-E0-Chelsea-AstonVilla", "A", cfg, tmp_path, lean=True,
                reason="lineup", note="帕尔默替补", now=NOW)
    df = observe.load(observe.path_for(cfg, tmp_path))
    assert list(df["kind"]) == ["price", "lean"] and df["tipico_odds"].isna().iloc[1]


def test_add_rejects_bad_input(cfg, tmp_path):
    _snapshot(cfg)
    mid = "20261228-E0-Chelsea-AstonVilla"
    with pytest.raises(SystemExit, match="必须填"):
        observe.add(mid, "BTTS_Y", cfg, tmp_path)              # price without odds
    with pytest.raises(SystemExit, match="不认识的选项"):
        observe.add(mid, "XYZ", cfg, tmp_path, odds=2.0)
    with pytest.raises(SystemExit, match="找不到.*同一天的比赛 ID"):
        observe.add("20261228-E0-Chelsea-Villa", "BTTS_Y", cfg, tmp_path, odds=2.0)
    with pytest.raises(SystemExit, match="赔率"):
        observe.add(mid, "BTTS_Y", cfg, tmp_path, odds=0.9)


def test_settle_uses_the_closing_line(cfg, tmp_path):
    _snapshot(cfg)
    mid = "20261228-E0-Chelsea-AstonVilla"
    observe.add(mid, "BTTS_Y", cfg, tmp_path, odds=1.95, now=NOW)
    observe.add(mid, "DNB_H", cfg, tmp_path, odds=1.50, now=NOW)
    observe.add(mid, "H", cfg, tmp_path, lean=True, reason="tactics", now=NOW)
    result = pd.DataFrame([{"div": "E0", "date": pd.Timestamp("2026-12-28"), "home": "Chelsea",
                            "away": "Aston Villa", "hg": 1, "ag": 1,
                            "AvgCH": 1.90, "AvgCD": 3.70, "AvgCA": 4.10,
                            "AvgC>2.5": 1.80, "AvgC<2.5": 2.05}])

    def loader(div, seasons, cache, today=None, fresh=False):
        return result if div == "E0" else result.iloc[:0]

    assert observe.settle(cfg, tmp_path, history_loader=loader) == 3
    df = observe.load(observe.path_for(cfg, tmp_path)).set_index("selection")
    close = derived.fair_table(result.iloc[0], cfg["derived"]["rho"], closing=True)["probs"]
    assert df.loc["BTTS_Y", "outcome"] == "win"
    assert df.loc["BTTS_Y", "clv"] == pytest.approx(
        derived.expected_return(1.95, *close["BTTS_Y"]), abs=1e-4)
    assert df.loc["DNB_H", "outcome"] == "push" and df.loc["DNB_H", "pnl"] == 0
    assert df.loc["H", "outcome"] == "lose" and pd.isna(df.loc["H", "clv"])
    assert df.loc["H", "move"] == pytest.approx(close["H"][0] - df.loc["H", "p_win_pre"], abs=1e-4)
    text = observe.summarize(observe.load(observe.path_for(cfg, tmp_path)))
    assert "价格记录" in text and "我的判断" in text and "市场朝你的方向移动" in text


def test_settle_waits_for_closing_odds(cfg, tmp_path):
    _snapshot(cfg)
    observe.add("20261228-E0-Chelsea-AstonVilla", "O15", cfg, tmp_path, odds=1.30, now=NOW)
    bare = pd.DataFrame([{"div": "E0", "date": pd.Timestamp("2026-12-28"), "home": "Chelsea",
                          "away": "Aston Villa", "hg": 2, "ag": 0}])
    assert observe.settle(cfg, tmp_path, history_loader=lambda *a, **k: bare) == 0
    assert observe.load(observe.path_for(cfg, tmp_path))["status"].iloc[0] == "open"
