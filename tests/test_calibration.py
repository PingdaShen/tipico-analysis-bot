"""Shin de-vigging, per-market blend weights, the shots-on-target blend,
the calibration diagnostic and the price-watch section."""
import copy

import numpy as np
import pandas as pd
import pytest

from src import backtest, calibrate, daily
from src.config import load_config
from src.market import devig, devig_shin, market_probs
from src.model import DixonColes
from src.value import model_weight
from tests.synthetic import loaders, make_league


@pytest.fixture(scope="module")
def league():
    return make_league(div="E0", n_teams=12, seasons=3, seed=4)


@pytest.fixture()
def cfg(tmp_path):
    c = copy.deepcopy(load_config())
    c["leagues"] = {"E0": "Premier League"}
    for k in ("cache", "reports"):
        c["paths"][k] = str(tmp_path / k)
    return c


# --- Shin ------------------------------------------------------------------

def test_shin_moves_margin_onto_the_long_shot():
    odds = [1.40, 4.60, 8.50]
    prop, shin = devig(odds), devig_shin(odds)
    assert abs(sum(shin) - 1) < 1e-9
    assert shin[0] > prop[0]          # favourite more likely than proportional says
    assert shin[2] < prop[2]          # long shot less likely


def test_shin_is_proportional_when_symmetric_or_marginless():
    assert np.allclose(devig_shin([1.90, 1.90]), [0.5, 0.5])
    fair = [2.0, 4.0, 4.0]            # no margin at all
    assert np.allclose(devig_shin(fair), devig(fair))


def test_market_probs_takes_the_method():
    row = pd.Series({"AvgH": 1.40, "AvgD": 4.60, "AvgA": 8.50})
    p_prop, src = market_probs(row, "1X2")
    p_shin, _ = market_probs(row, "1X2", "shin")
    assert src == "average"
    assert p_shin["H"] > p_prop["H"] and p_shin["A"] < p_prop["A"]


def test_model_weight_scalar_or_per_market():
    assert model_weight({"blend": {"model_weight": 0.3}}, "OU25") == 0.3
    c = {"blend": {"model_weight": {"1X2": 0.02, "OU25": 0.05}}}
    assert model_weight(c, "1X2") == 0.02 and model_weight(c, "OU25") == 0.05


# --- shots on target -------------------------------------------------------

def _with_shots(hist, truth, seed=0, rate=3.0):
    """Shots on target drawn from each side's true scoring rate."""
    rng = np.random.default_rng(seed)
    idx = {t: i for i, t in enumerate(truth["teams"])}
    h = hist["home"].map(idx).to_numpy()
    a = hist["away"].map(idx).to_numpy()
    lam = np.exp(truth["home"] + truth["att"][h] + truth["def"][a])
    mu = np.exp(truth["att"][a] + truth["def"][h])
    return hist.assign(HST=rng.poisson(lam * rate), AST=rng.poisson(mu * rate))


def test_sot_weight_zero_or_missing_columns_is_plain_goals(league):
    hist_raw, fix_raw, today, truth = league
    hist = loaders(hist_raw, fix_raw)[0]("E0", [], None, today=today)
    plain = DixonColes(xi=0.001).fit(hist, today)
    no_cols = DixonColes(xi=0.001, sot_weight=0.5).fit(hist, today)
    zero = DixonColes(xi=0.001, sot_weight=0.0).fit(_with_shots(hist, truth), today)
    assert np.allclose(plain.attack, no_cols.attack)
    assert np.allclose(plain.attack, zero.attack)


def test_sparse_shot_data_falls_back_to_goals(league):
    hist_raw, fix_raw, today, truth = league
    hist = loaders(hist_raw, fix_raw)[0]("E0", [], None, today=today)
    shots = _with_shots(hist, truth)
    shots.loc[shots.index[: len(shots) // 2], ["HST", "AST"]] = np.nan
    plain = DixonColes(xi=0.001).fit(hist, today)
    sparse = DixonColes(xi=0.001, sot_weight=0.5).fit(shots, today)
    assert np.allclose(plain.attack, sparse.attack)


def test_shots_recover_true_strength_better_from_a_short_window(league):
    """With half a season of data, goals alone are noisy; shots carry more signal."""
    hist_raw, fix_raw, today, truth = league
    hist = loaders(hist_raw, fix_raw)[0]("E0", [], None, today=today)
    hist = _with_shots(hist, truth, seed=1)
    short = hist[hist["date"] >= hist["date"].max() - pd.Timedelta(days=120)]
    ref = short["date"].max() + pd.Timedelta(days=1)
    order = None
    scores = {}
    for wgt in (0.0, 0.5):
        m = DixonColes(xi=0.001, sot_weight=wgt, min_team_matches=1).fit(short, ref)
        order = [m.teams[t] for t in truth["teams"]]
        scores[wgt] = np.corrcoef(m.attack[order] - m.defence[order],
                                  truth["att"] - truth["def"])[0, 1]
    assert scores[0.5] > scores[0.0]
    # the blend is rescaled to goals, so the overall scoring level is unchanged
    m = DixonColes(xi=0.001, sot_weight=0.5, min_team_matches=1).fit(short, ref)
    lam, mu = m.rates(truth["teams"][0], truth["teams"][1])
    assert 0.5 < lam + mu < 5


# --- calibration diagnostic -----------------------------------------------

def test_calibrate_reports_information_share(league, cfg, tmp_path):
    hist_raw, fix_raw, today, _ = league
    hl, _ = loaders(hist_raw, fix_raw)
    res = calibrate.run(cfg, 1, ["E0"], history_loader=hl, root=tmp_path, today=today.date())
    assert set(res["market"]) == {"1X2", "OU25"}
    assert res["w_close"].between(0, 1).all() and res["w_result"].between(0, 1).all()
    assert np.isfinite(res[["ll_model", "ll_pre", "ll_close"]].to_numpy()).all()


def test_measure_finds_zero_weight_for_a_useless_model():
    rng = np.random.default_rng(0)
    n = 3000
    pre = rng.dirichlet([4, 3, 3], n)
    won = np.array([rng.choice(3, p=p) for p in pre])
    noise = rng.dirichlet([4, 3, 3], n)       # a "model" that knows nothing
    rows = pd.DataFrame({"market": "1X2",
                         **{f"m_{o}": noise[:, i] for i, o in enumerate("HDA")},
                         **{f"pre_{o}": pre[:, i] for i, o in enumerate("HDA")},
                         **{f"close_{o}": pre[:, i] for i, o in enumerate("HDA")},
                         "won": np.array(list("HDA"))[won]})
    r = calibrate.measure(rows, "1X2")
    assert r["w_close"] == 0.0 and r["w_result"] <= 0.05


# --- backtest uses the report's price and anchor ---------------------------

def test_backtest_prices_on_the_configured_source(league, cfg):
    hist_raw, fix_raw, today, _ = league
    hist = loaders(hist_raw, fix_raw)[0]("E0", [], None, today=today)
    cfg["blend"]["model_weight"] = 0.5        # loose enough to select something
    start = hist["date"].max() - pd.Timedelta(days=200)
    for source, col in (("avg", "AvgH"), ("b365", "B365H")):
        cfg["value"]["price_source"] = source
        bets = pd.DataFrame(backtest.backtest_league(hist, cfg, start))
        assert not bets.empty
        h = bets[bets["outcome"] == "H"].merge(hist, on=["date", "home", "away"])
        assert np.allclose(h["odds"], pd.to_numeric(h[col]))
    s = backtest.summarize(bets)
    assert {"claimed", "move"} <= set(s.columns)
    assert s.loc["ALL", "claimed"] > 0


# --- price-watch section ---------------------------------------------------

def _row(**kw):
    base = {"date": pd.Timestamp("2026-12-27"), "time": "16:00", "home": "A", "away": "B",
            "market": "1X2", "outcome": "H", "label": "主胜 A", "min_odds": 2.20,
            "max_odds": 2.30, "avg_odds": 2.05, "is_candidate": False}
    return {**base, **kw}


def test_watch_section_lists_prices_above_the_bar(cfg):
    df = pd.DataFrame([_row(),
                       _row(home="C", away="D", max_odds=2.10),          # below the bar
                       _row(home="E", away="F", is_candidate=True)])     # already a pick
    text = "\n".join(daily._watch_section(df, cfg))
    assert "A vs B" in text and "C vs D" not in text and "E vs F" not in text
    cfg["value"]["watch_rows"] = 0
    assert daily._watch_section(df, cfg) == []


def test_closing_probs_can_match_the_anchor_method():
    from src.market import closing_probs
    row = pd.Series({"AvgCH": 1.40, "AvgCD": 4.60, "AvgCA": 8.50})
    prop, _ = closing_probs(row, "1X2")
    shin, _ = closing_probs(row, "1X2", "shin")
    assert shin["A"] < prop["A"]                       # default stays proportional
    assert np.allclose(list(shin.values()), devig_shin([1.40, 4.60, 8.50]))
