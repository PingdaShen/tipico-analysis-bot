"""Walk-forward backtest on completed seasons.

Tipico odds are not in the data, so the price is the same proxy the daily
report uses (`value.price_source`, the market average by default) and the
market anchor is de-vigged the same way (`market.devig`). The backtest used to
price on Bet365 against a Pinnacle anchor while the report priced on the
average against an average anchor, so the two were not measuring the same
thing. Each week the model is refit on data strictly before that week (no
look-ahead).

Besides CLV it reports how far the market actually moved toward each pick
between the pre-match snapshot and the close (`move`), next to how far the
model claimed it was off (`claimed`). Their ratio is the model's real
information share; see src/calibrate.py.

Usage: python -m src.backtest [--seasons 2] [--leagues E0 D1] [--model-weight 0.3]
                              [--price avg|b365|max]
"""
from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

import pandas as pd

from .config import ROOT, load_config
from .daily import fit_model
from .data import current_season_start, load_history, season_code
from .market import (OUTCOMES, closing_odds, closing_probs, market_probs,
                     outcome_won)
from .value import available_odds, blend, devig_method, model_weight


def backtest_league(history: pd.DataFrame, cfg: dict, test_start: pd.Timestamp,
                    refit_days: int = 7) -> list[dict]:
    v = cfg["value"]
    source, method = v.get("price_source", "avg"), devig_method(cfg)
    window = pd.Timedelta(days=365 * cfg["history_seasons"])
    test = history[history["date"] >= test_start]
    bets = []
    ref = test_start
    while ref <= test["date"].max():
        week = test[(test["date"] >= ref) & (test["date"] < ref + pd.Timedelta(days=refit_days))]
        if not week.empty:
            train = history[(history["date"] < ref) & (history["date"] >= ref - window)]
            try:
                model = fit_model(train, cfg, ref)
            except ValueError:
                ref += pd.Timedelta(days=refit_days)
                continue
            for _, g in week.iterrows():
                p_model = model.predict(g["home"], g["away"])
                if p_model is None:
                    continue
                for market in v["markets"]:
                    p_mkt, _ = market_probs(g, market, method)
                    price, _ = available_odds(g, market, source)
                    if p_mkt is None or not price:
                        continue
                    p_final = blend(p_model, p_mkt, model_weight(cfg, market))
                    cp, _ = closing_probs(g, market)
                    for o in OUTCOMES[market]:
                        odds = price.get(o)
                        if odds is None or not (v["min_odds"] <= odds <= v["max_odds"]):
                            continue
                        if p_model[o] <= p_mkt[o] or p_final[o] * odds < 1 + v["min_edge"]:
                            continue
                        won = outcome_won(o, int(g["hg"]), int(g["ag"]))
                        close, close_source = closing_odds(g, market, o)
                        bets.append({
                            "date": g["date"], "div": g["div"], "home": g["home"],
                            "away": g["away"], "market": market, "outcome": o,
                            "odds": odds, "p_final": p_final[o], "won": won,
                            "pnl": odds - 1 if won else -1.0,
                            "clv": odds / close - 1 if close else None,
                            # comparable across closing lines of different margin
                            "clv_novig": odds * cp[o] - 1 if cp else None,
                            "close_source": close_source,
                            "claimed": p_model[o] - p_mkt[o],
                            "move": cp[o] - p_mkt[o] if cp else None,
                        })
        ref += pd.Timedelta(days=refit_days)
    return bets


def _sharp_clv(s: pd.DataFrame) -> float:
    """Average CLV counting only bets priced against Pinnacle's closing line."""
    sharp = s.loc[s["close_source"] == "pinnacle", "clv"].dropna()
    return float(sharp.mean()) if not sharp.empty else float("nan")


def _sharp_n(s: pd.DataFrame) -> int:
    return int((s["close_source"] == "pinnacle").sum())


def summarize(bets: pd.DataFrame) -> pd.DataFrame:
    """Per-league and overall summary.

    clv_novig is the number to look at: it divides by a de-vigged closing
    probability, so a bet priced against the market average means the same as
    one priced against Pinnacle. avg_clv keeps the raw formula and is not
    comparable between the two. See market.closing_probs.
    """
    if bets.empty:
        return pd.DataFrame()
    if "close_source" not in bets.columns:
        bets = bets.assign(close_source=None)
    if "clv_novig" not in bets.columns:
        bets = bets.assign(clv_novig=None)

    for c in ("claimed", "move"):
        if c not in bets.columns:
            bets = bets.assign(**{c: None})

    def row_for(s):
        return {"bets": len(s), "pnl": s["pnl"].sum(), "hit_rate": s["won"].mean(),
                "claimed": pd.to_numeric(s["claimed"], errors="coerce").mean(),
                "move": pd.to_numeric(s["move"], errors="coerce").mean(),
                "clv_novig": pd.to_numeric(s["clv_novig"], errors="coerce").mean(),
                "avg_clv": s["clv"].mean(), "sharp_n": _sharp_n(s),
                "sharp_clv": _sharp_clv(s)}

    rows = {div: row_for(s) for div, s in bets.groupby("div")}
    rows["ALL"] = row_for(bets)
    out = pd.DataFrame.from_dict(rows, orient="index")
    out["roi"] = out["pnl"] / out["bets"]
    return out


def run(cfg: dict, n_test_seasons: int = 2, leagues: list[str] | None = None,
        history_loader=load_history, root: Path = ROOT, today=None) -> pd.DataFrame:
    today = today or date.today()
    last_complete = current_season_start(today) - 1
    first_test = last_complete - n_test_seasons + 1
    seasons = [season_code(y) for y in range(first_test - cfg["history_seasons"], last_complete + 1)]
    test_start = pd.Timestamp(f"{first_test}-07-01")
    cache = Path(root) / cfg["paths"]["cache"]

    all_bets = []
    for div in leagues or list(cfg["leagues"]):
        hist = history_loader(div, seasons, cache, today=today)
        if hist.empty:
            print(f"[warn] {div}: no data")
            continue
        all_bets += backtest_league(hist, cfg, test_start)
        print(f"{div}: done")
    bets = pd.DataFrame(all_bets)
    out_dir = Path(root) / cfg["paths"]["reports"]
    out_dir.mkdir(parents=True, exist_ok=True)
    if not bets.empty:
        bets.to_csv(out_dir / "backtest_bets.csv", index=False)
    summary = summarize(bets)
    print(summary.to_string(float_format=lambda x: f"{x:.3f}") if not summary.empty else "没有产生任何投注")
    return summary


def main() -> None:
    ap = argparse.ArgumentParser(description="Walk-forward backtest")
    ap.add_argument("--seasons", type=int, default=2, help="number of completed seasons to test")
    ap.add_argument("--leagues", nargs="*", help="league codes, e.g. E0 D1")
    ap.add_argument("--model-weight", type=float, help="override blend.model_weight")
    ap.add_argument("--price", choices=["avg", "b365", "max"],
                    help="override value.price_source")
    args = ap.parse_args()
    cfg = load_config()
    if args.model_weight is not None:
        cfg["blend"]["model_weight"] = args.model_weight
    if args.price:
        cfg["value"]["price_source"] = args.price
    run(cfg, args.seasons, args.leagues)


if __name__ == "__main__":
    main()
