"""Fair prices for the small markets, derived from the big ones.

The 1X2 and over/under 2.5 markets are the most heavily bet and the most
carefully priced. Tipico also offers dozens of smaller markets on the same
match — both teams to score, double chance, draw no bet, other goal lines, team
goals, three-way handicaps — that are almost certainly built from those two
by a formula and watched far less. Where the formula is lazy, the small price
can be wrong while the big one is right.

So the de-vigged 1X2 and over/under 2.5 are turned back into the two teams'
expected goals (lambda, mu) under a Dixon-Coles score model, and every small
market is read off that score matrix. Nothing here uses this project's own
team ratings: the market decides how good each side is, the score model only
spreads that over the scorelines.

Each selection resolves to win, lose or push (draw no bet refunds on a draw),
so it carries a win and a push probability; the fair price is
(1 - p_push) / p_win.
"""
from __future__ import annotations

import math
import re

import numpy as np
from scipy.optimize import minimize
from scipy.stats import poisson

from .market import AVG_CLOSE, AVG_PRE, DEVIG, SHARP_CLOSE, SHARP_PRE, get_odds

MAX_GOALS = 10

# key -> (Chinese label, Tipico's German name to look for in the app).
# German handicaps are a virtual starting score: "Handicap 0:1" puts the away
# side a goal up, i.e. the home side gives one goal.
SELECTIONS = {
    "H": ("主胜", "Sieg Heim"),
    "D": ("平局", "Unentschieden"),
    "A": ("客胜", "Sieg Gast"),
    "O25": ("大于 2.5 球", "Über 2,5"),
    "U25": ("小于 2.5 球", "Unter 2,5"),
    "BTTS_Y": ("双方都进球：是", "Beide Teams treffen: Ja"),
    "BTTS_N": ("双方都进球：否", "Beide Teams treffen: Nein"),
    "O15": ("大于 1.5 球", "Über 1,5"),
    "U15": ("小于 1.5 球", "Unter 1,5"),
    "O35": ("大于 3.5 球", "Über 3,5"),
    "U35": ("小于 3.5 球", "Unter 3,5"),
    "DC_1X": ("双重机会：主胜或平", "Doppelte Chance 1X"),
    "DC_X2": ("双重机会：客胜或平", "Doppelte Chance X2"),
    "DC_12": ("双重机会：不平", "Doppelte Chance 12"),
    "DNB_H": ("平局退款：主胜", "Unentschieden keine Wette: Heim"),
    "DNB_A": ("平局退款：客胜", "Unentschieden keine Wette: Gast"),
    "HCH_H": ("主让 1 球（三项）：主胜", "Handicap 0:1 Heim"),
    "HCH_D": ("主让 1 球（三项）：平", "Handicap 0:1 Unentschieden"),
    "HCH_A": ("主让 1 球（三项）：客胜", "Handicap 0:1 Gast"),
    "HCA_H": ("客让 1 球（三项）：主胜", "Handicap 1:0 Heim"),
    "HCA_D": ("客让 1 球（三项）：平", "Handicap 1:0 Unentschieden"),
    "HCA_A": ("客让 1 球（三项）：客胜", "Handicap 1:0 Gast"),
    "H_O05": ("主队进球：大于 0.5", "Heim Tore Über 0,5"),
    "H_O15": ("主队进球：大于 1.5", "Heim Tore Über 1,5"),
    "H_U15": ("主队进球：小于 1.5", "Heim Tore Unter 1,5"),
    "A_O05": ("客队进球：大于 0.5", "Gast Tore Über 0,5"),
    "A_O15": ("客队进球：大于 1.5", "Gast Tore Über 1,5"),
    "A_U15": ("客队进球：小于 1.5", "Gast Tore Unter 1,5"),
}

# the compact list shown in the markdown file; everything goes in the CSV
SHOWN = ["BTTS_Y", "BTTS_N", "O15", "U15", "O35", "U35", "DC_1X", "DC_X2", "DC_12",
         "DNB_H", "DNB_A", "HCH_H", "HCA_A", "H_O15", "A_O15"]


def settle_value(sel: str, hg: int, ag: int) -> str:
    """'win', 'lose' or 'push' for one selection at a final score."""
    t, d = hg + ag, hg - ag
    win = {
        "H": d > 0, "D": d == 0, "A": d < 0, "O25": t > 2, "U25": t <= 2,
        "BTTS_Y": hg > 0 and ag > 0, "BTTS_N": hg == 0 or ag == 0,
        "O15": t > 1, "U15": t <= 1, "O35": t > 3, "U35": t <= 3,
        "DC_1X": d >= 0, "DC_X2": d <= 0, "DC_12": d != 0,
        "DNB_H": d > 0, "DNB_A": d < 0,
        "HCH_H": d >= 2, "HCH_D": d == 1, "HCH_A": d <= 0,
        "HCA_H": d >= 0, "HCA_D": d == -1, "HCA_A": d <= -2,
        "H_O05": hg > 0, "H_O15": hg > 1, "H_U15": hg <= 1,
        "A_O05": ag > 0, "A_O15": ag > 1, "A_U15": ag <= 1,
    }[sel]
    if sel.startswith("DNB_") and d == 0:
        return "push"
    return "win" if win else "lose"


def score_matrix(lam: float, mu: float, rho: float, max_goals: int = MAX_GOALS) -> np.ndarray:
    g = np.arange(max_goals + 1)
    m = np.outer(poisson.pmf(g, lam), poisson.pmf(g, mu))
    m[0, 0] *= 1 - lam * mu * rho
    m[0, 1] *= 1 + lam * rho
    m[1, 0] *= 1 + mu * rho
    m[1, 1] *= 1 - rho
    m = np.clip(m, 0, None)
    return m / m.sum()


_MASK_CACHE: dict[int, dict] = {}


def _cached_masks(n: int) -> dict:
    if n not in _MASK_CACHE:
        masks = {}
        for sel in SELECTIONS:
            win = np.zeros((n, n), dtype=bool)
            push = np.zeros((n, n), dtype=bool)
            for i in range(n):
                for j in range(n):
                    v = settle_value(sel, i, j)
                    win[i, j], push[i, j] = v == "win", v == "push"
            masks[sel] = (win, push)
        _MASK_CACHE[n] = masks
    return _MASK_CACHE[n]


def selection_probs(mat: np.ndarray) -> dict[str, tuple[float, float]]:
    """(p_win, p_push) for every selection, read off a score matrix."""
    return {sel: (float(mat[w].sum()), float(mat[p].sum()))
            for sel, (w, p) in _cached_masks(mat.shape[0]).items()}


def implied_rates(p_1x2: dict, p_over: float | None, rho: float) -> tuple[float, float, float]:
    """Expected goals (lam, mu) whose score matrix best reproduces the market.

    Fitted on home win, away win and over 2.5 (the draw follows from the other
    two); without an over/under price only the 1X2 is matched. Returns the
    root-mean-square miss so a poor fit can be flagged rather than trusted.
    """
    targets = [p_1x2["H"], p_1x2["A"]] + ([p_over] if p_over is not None else [])
    g = np.arange(MAX_GOALS + 1)
    tot = g[:, None] + g[None, :]

    def err(x):
        lam, mu = math.exp(x[0]), math.exp(x[1])
        m = score_matrix(lam, mu, rho)
        got = [float(np.tril(m, -1).sum()), float(np.triu(m, 1).sum())]
        if p_over is not None:
            got.append(float(m[tot >= 3].sum()))
        return sum((a - b) ** 2 for a, b in zip(got, targets))

    res = minimize(err, x0=[math.log(1.4), math.log(1.1)], method="Nelder-Mead",
                   options={"xatol": 1e-6, "fatol": 1e-12, "maxiter": 400})
    lam, mu = math.exp(res.x[0]), math.exp(res.x[1])
    return lam, mu, math.sqrt(res.fun / len(targets))


def market_inputs(row, closing: bool = False, method: str = "shin"
                  ) -> tuple[dict | None, float | None]:
    """De-vigged 1X2 and P(over 2.5) from a fixture or result row."""
    tables = (SHARP_CLOSE, AVG_CLOSE) if closing else (SHARP_PRE, AVG_PRE)
    fn = DEVIG[method]
    p_1x2 = p_over = None
    for t in tables:
        o = get_odds(row, t["1X2"])
        if o:
            p_1x2 = dict(zip(["H", "D", "A"], fn(o)))
            break
    for t in tables:
        o = get_odds(row, t["OU25"])
        if o:
            p_over = fn(o)[0]
            break
    return p_1x2, p_over


def fair_table(row, rho: float, closing: bool = False, method: str = "shin"
               ) -> dict | None:
    """Every selection's (p_win, p_push) plus the fitted rates, or None."""
    p_1x2, p_over = market_inputs(row, closing, method)
    if p_1x2 is None:
        return None
    lam, mu, miss = implied_rates(p_1x2, p_over, rho)
    probs = selection_probs(score_matrix(lam, mu, rho))
    # the big markets keep the market's own numbers rather than the refit
    for k in ("H", "D", "A"):
        probs[k] = (p_1x2[k], 0.0)
    if p_over is not None:
        probs["O25"], probs["U25"] = (p_over, 0.0), (1 - p_over, 0.0)
    return {"probs": probs, "lam": lam, "mu": mu, "miss": miss,
            "has_ou": p_over is not None}


def fair_odds(p_win: float, p_push: float) -> float | None:
    return (1 - p_push) / p_win if p_win > 0 else None


def expected_return(odds: float, p_win: float, p_push: float) -> float:
    """Return per unit staked at these odds: win pays odds, a push refunds."""
    return odds * p_win + p_push - 1


def match_id(date, div: str, home: str, away: str) -> str:
    raw = f"{date:%Y%m%d}-{div}-{home}-{away}"
    return re.sub(r"[^A-Za-z0-9\-]", "", raw.replace(" ", ""))


def derive_rows(fx, cfg: dict) -> list[dict]:
    """One row per selection for one fixture, for the markets file."""
    d = cfg.get("derived") or {}
    if not d.get("enabled", True):
        return []
    table = fair_table(fx, d.get("rho", 0.0), method=cfg.get("market", {}).get("devig", "shin"))
    # without an over/under price the goal lines are pinned by the 1X2 alone,
    # which says little about how many goals there will be — skip the match
    if table is None or not table["has_ou"]:
        return []
    edge = cfg["value"]["min_edge"]
    safety = d.get("safety") or {}
    mid = match_id(fx["date"], fx["div"], fx["home"], fx["away"])
    out = []
    for sel, (pw, pp) in table["probs"].items():
        fair = fair_odds(pw, pp)
        if fair is None:
            continue
        out.append({
            "match_id": mid, "div": fx["div"], "date": fx["date"],
            "time": fx.get("Time", ""), "home": fx["home"], "away": fx["away"],
            "kickoff_utc": fx.get("kickoff_utc"),
            "selection": sel, "label": SELECTIONS[sel][0], "tipico_name": SELECTIONS[sel][1],
            "p_win": pw, "p_push": pp, "fair_odds": fair,
            # the price at which expected_return reaches min_edge plus this
            # selection's known overestimate (derived.safety); with no push
            # and no safety it is the usual (1 + min_edge) / p
            "min_odds": (1 + edge + safety.get(sel, 0.0) - pp) / pw,
            "lam": table["lam"], "mu": table["mu"], "fit_miss": table["miss"],
            "has_ou": table["has_ou"],
        })
    return out
