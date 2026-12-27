"""How much does the model know that the market does not?

The backtest only looks at the bets the rules select, and selection hides the
question that decides everything else: what weight the model deserves next to
the market. This walks forward over EVERY match (refit weekly, strictly on data
before that week) and measures, per market:

- log loss of the model, of the pre-match market and of the closing market;
- w_result: the blend weight that minimises log loss on the actual results;
- w_close: the blend weight that best predicts the de-vigged closing line.
  The close is a far less noisy target than a single result, so this is the
  sharper estimate of the model's information share;
- slope: regression of the market's move (close - pre) on the model's
  divergence (model - pre). 1 would mean the market always moves all the way
  to the model; 0 means the divergence says nothing about where it goes.

`blend.model_weight` should sit near w_close. With a soft book's margin of 5-7%
and min_edge of 3%, a pick needs p_final * odds >= 1.03, which at a small w
needs an enormous divergence — so a correctly weighted model will rarely
produce a league pick at the market-average price. That is the honest result.

Usage: python -m src.calibrate [--seasons 2] [--leagues E0 D1]
"""
from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

from .config import ROOT, load_config
from .daily import fit_model
from .data import current_season_start, load_history, season_code
from .market import OUTCOMES, closing_probs, market_probs
from .value import devig_method

GRID = np.linspace(0, 1, 101)


def walk_forward(history: pd.DataFrame, cfg: dict, test_start: pd.Timestamp,
                 refit_days: int = 7) -> list[dict]:
    """One row per (match, market): model, pre-match and closing probabilities."""
    window = pd.Timedelta(days=365 * cfg["history_seasons"])
    method = devig_method(cfg)
    test = history[history["date"] >= test_start]
    rows, ref = [], test_start
    while not test.empty and ref <= test["date"].max():
        week = test[(test["date"] >= ref) & (test["date"] < ref + pd.Timedelta(days=refit_days))]
        if not week.empty:
            train = history[(history["date"] < ref) & (history["date"] >= ref - window)]
            try:
                model = fit_model(train, cfg, ref)
            except ValueError:
                ref += pd.Timedelta(days=refit_days)
                continue
            for _, g in week.iterrows():
                p = model.predict(g["home"], g["away"])
                if p is None:
                    continue
                for market in cfg["value"]["markets"]:
                    pre, _ = market_probs(g, market, method)
                    # same de-vigging as the anchor, or the gap between the
                    # two methods shows up as fake information
                    close, _ = closing_probs(g, market, method)
                    if pre is None or close is None:
                        continue
                    hg, ag = int(g["hg"]), int(g["ag"])
                    result = ({"H": hg > ag, "D": hg == ag, "A": hg < ag} if market == "1X2"
                              else {"O25": hg + ag > 2, "U25": hg + ag <= 2})
                    rows.append({"div": g["div"], "date": g["date"], "market": market,
                                 **{f"m_{o}": p[o] for o in OUTCOMES[market]},
                                 **{f"pre_{o}": pre[o] for o in OUTCOMES[market]},
                                 **{f"close_{o}": close[o] for o in OUTCOMES[market]},
                                 "won": next(o for o, v in result.items() if v)})
        ref += pd.Timedelta(days=refit_days)
    return rows


def _logloss(p: np.ndarray, y: np.ndarray) -> float:
    return float(-np.log(np.clip(p[np.arange(len(y)), y], 1e-12, 1)).mean())


def _xent(q: np.ndarray, p: np.ndarray) -> float:
    return float(-(q * np.log(np.clip(p, 1e-12, 1))).sum(1).mean())


def measure(rows: pd.DataFrame, market: str) -> dict | None:
    s = rows[rows["market"] == market]
    if s.empty:
        return None
    outs = OUTCOMES[market]
    m = s[[f"m_{o}" for o in outs]].to_numpy(float)
    pre = s[[f"pre_{o}" for o in outs]].to_numpy(float)
    close = s[[f"close_{o}" for o in outs]].to_numpy(float)
    y = s["won"].map({o: i for i, o in enumerate(outs)}).to_numpy()
    by_result = [_logloss(w * m + (1 - w) * pre, y) for w in GRID]
    by_close = [_xent(close, w * m + (1 - w) * pre) for w in GRID]
    move, div = (close - pre).ravel(), (m - pre).ravel()
    return {
        "market": market, "n": len(s),
        "ll_model": _logloss(m, y), "ll_pre": _logloss(pre, y), "ll_close": _logloss(close, y),
        "w_result": float(GRID[int(np.argmin(by_result))]),
        "w_close": float(GRID[int(np.argmin(by_close))]),
        "slope": float(move @ div / (div @ div)) if div @ div > 0 else float("nan"),
    }


def run(cfg: dict, n_test_seasons: int = 2, leagues: list[str] | None = None,
        history_loader=load_history, root: Path = ROOT, today=None) -> pd.DataFrame:
    today = today or date.today()
    last_complete = current_season_start(today) - 1
    first_test = last_complete - n_test_seasons + 1
    seasons = [season_code(y) for y in range(first_test - cfg["history_seasons"],
                                              current_season_start(today) + 1)]
    test_start = pd.Timestamp(f"{first_test}-07-01")
    cache = Path(root) / cfg["paths"]["cache"]
    rows = []
    for div in leagues or list(cfg["leagues"]):
        hist = history_loader(div, seasons, cache, today=today)
        if not hist.empty:
            rows += walk_forward(hist, cfg, test_start)
    df = pd.DataFrame(rows)
    if df.empty:
        print("没有可用的比赛")
        return pd.DataFrame()
    season_start = df["date"].apply(lambda d: d.year if d.month >= 7 else d.year - 1)
    out = []
    for label, part in [("全部", df), *((f"{y}/{(y + 1) % 100:02d}", g)
                                        for y, g in df.groupby(season_start))]:
        for market in cfg["value"]["markets"]:
            r = measure(part, market)
            if r:
                out.append({"period": label, **r})
    res = pd.DataFrame(out)
    print(res.to_string(index=False, float_format=lambda x: f"{x:.4f}"))
    print("\nw_close 是模型在市场之外的信息份额，blend.model_weight 应该接近它。")
    return res


def main() -> None:
    ap = argparse.ArgumentParser(description="Measure the model's information share")
    ap.add_argument("--seasons", type=int, default=2, help="completed seasons to test")
    ap.add_argument("--leagues", nargs="*", help="league codes, e.g. E0 D1")
    args = ap.parse_args()
    run(load_config(), args.seasons, args.leagues)


if __name__ == "__main__":
    main()
