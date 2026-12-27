"""Odds column maps (football-data.co.uk) and market helpers."""
from __future__ import annotations

import math

OUTCOMES = {"1X2": ["H", "D", "A"], "OU25": ["O25", "U25"]}

SHARP_PRE = {"1X2": ["PSH", "PSD", "PSA"], "OU25": ["P>2.5", "P<2.5"]}
SHARP_CLOSE = {"1X2": ["PSCH", "PSCD", "PSCA"], "OU25": ["PC>2.5", "PC<2.5"]}
AVG_PRE = {"1X2": ["AvgH", "AvgD", "AvgA"], "OU25": ["Avg>2.5", "Avg<2.5"]}
AVG_CLOSE = {"1X2": ["AvgCH", "AvgCD", "AvgCA"], "OU25": ["AvgC>2.5", "AvgC<2.5"]}
MAX_PRE = {"1X2": ["MaxH", "MaxD", "MaxA"], "OU25": ["Max>2.5", "Max<2.5"]}
SOFT_PRE = {"1X2": ["B365H", "B365D", "B365A"], "OU25": ["B365>2.5", "B365<2.5"]}
# Tipico's own price, only ever present on hand-entered rows (see manual.py).
# When it is there it beats Max*: it is the price actually available to the
# user, not the best price some book somewhere happened to show.
TIPICO_PRE = {"1X2": ["TipicoH", "TipicoD", "TipicoA"],
              "OU25": ["Tipico>2.5", "Tipico<2.5"]}


def get_odds(row, cols: list[str]) -> list[float] | None:
    vals = []
    for c in cols:
        try:
            v = float(row.get(c))
        except (TypeError, ValueError):
            return None
        if not math.isfinite(v) or v <= 1.0:
            return None
        vals.append(v)
    return vals


def odds_dict(row, table: dict, market: str) -> dict | None:
    odds = get_odds(row, table[market])
    return dict(zip(OUTCOMES[market], odds)) if odds else None


def devig(odds: list[float]) -> list[float]:
    inv = [1 / o for o in odds]
    s = sum(inv)
    return [i / s for i in inv]


def devig_shin(odds: list[float]) -> list[float]:
    """Shin's method: the margin falls more heavily on the long shots.

    Proportional de-vigging spreads the margin evenly, but books load more of
    it onto the long shots (the favourite-longshot bias), so dividing evenly
    leaves the long shots too likely and the favourite too unlikely. Shin models
    the margin as protection against a share z of insiders and solves for z.
    On the market-average pre-match 1X2 over 22 leagues it beat proportional
    in every period: log loss 0.9991 -> 0.9986 (2024/25), 1.0020 -> 1.0011
    (2025/26), 0.9830 -> 0.9812 (2026/27 so far). For a two-way market it is
    nearly the same as proportional.
    """
    pi = [1 / o for o in odds]
    total = sum(pi)
    if total <= 1:
        return [p / total for p in pi]

    def probs(z):
        return [(math.sqrt(z * z + 4 * (1 - z) * p * p / total) - z) / (2 * (1 - z))
                for p in pi]

    lo, hi = 0.0, 0.4
    if sum(probs(hi)) > 1:
        return devig(odds)
    for _ in range(60):  # bisection: sum(probs) falls as z rises
        mid = (lo + hi) / 2
        if sum(probs(mid)) > 1:
            lo = mid
        else:
            hi = mid
    p = probs((lo + hi) / 2)
    s = sum(p)
    return [v / s for v in p]


DEVIG = {"proportional": devig, "shin": devig_shin}


def market_probs(row, market: str, method: str = "proportional"
                 ) -> tuple[dict | None, str | None]:
    """De-vigged market probabilities: Pinnacle first, market average as fallback.

    `method` is `market.devig` in the config. Closing probabilities (the CLV
    benchmark) stay proportional so the ledger's numbers remain comparable
    across time; see closing_probs.
    """
    fn = DEVIG[method]
    for name, table in (("pinnacle", SHARP_PRE), ("average", AVG_PRE)):
        odds = get_odds(row, table[market])
        if odds:
            return dict(zip(OUTCOMES[market], fn(odds))), name
    return None, None


def closing_odds(row, market: str, outcome: str) -> tuple[float | None, str | None]:
    """Closing odds and which line they came from.

    The source matters and must not be thrown away. Pinnacle's closing line
    carries about a 2% margin; the market average carries 4-6%. Beating the
    average close by 3% says almost nothing, while beating Pinnacle's close at
    all is the real test. Mixing the two silently makes CLV — the project's
    main metric — read far better than it is: in the 22-league backtest the
    bets that fell back to the average close showed CLV +3.3%, while the ones
    priced against Pinnacle's close showed -0.6%.
    """
    for table, name in ((SHARP_CLOSE, "pinnacle"), (AVG_CLOSE, "average")):
        d = odds_dict(row, table, market)
        if d:
            return d[outcome], name
    return None, None


def closing_probs(row, market: str, method: str = "proportional"
                  ) -> tuple[dict | None, str | None]:
    """De-vigged closing probabilities, and which line they came from.

    `closing_odds` divided by a raw closing price, which bakes that line's
    margin into the CLV and makes two lines incomparable. Pinnacle's closing
    1X2 carries about 3.6% across the 22 leagues here and the market average
    6.6% — a 2.9 point gap that explained nearly all of the 3.9 point CLV
    difference between the two groups in the backtest. Dividing by a de-vigged
    probability removes it, so a CLV measured against a soft line means the
    same thing as one measured against a sharp line.

    This stays proportional even though the pre-match anchor can use Shin
    (`market.devig`): every clv_novig in the ledger was computed this way, and
    a metric that changes definition mid-sample cannot be read as a trend.
    Shin would be about 1 point stricter on the picks this model makes, most
    of which are long shots — so the proportional figure flatters slightly.

    Anything that compares the close with a pre-match anchor (src/calibrate.py)
    must pass the anchor's own method: a Shin anchor against a proportional
    close builds in a gap on every long shot, and a model that rates long shots
    a little higher than the market then looks as if it predicts the close.
    That artefact alone read as a 1X2 information share of 0.07 instead of ~0.01.
    """
    fn = DEVIG[method]
    for table, name in ((SHARP_CLOSE, "pinnacle"), (AVG_CLOSE, "average")):
        d = odds_dict(row, table, market)
        if d:
            return dict(zip(d, fn(list(d.values())))), name
    return None, None


def outcome_won(outcome: str, hg: int, ag: int) -> bool:
    return {
        "H": hg > ag,
        "D": hg == ag,
        "A": hg < ag,
        "O25": hg + ag > 2,
        "U25": hg + ag <= 2,
    }[outcome]
