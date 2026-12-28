"""Your own log: Tipico prices you saw, and your own pre-match judgements.

Two questions the data feeds cannot answer, because nobody saves the numbers:

1. Does Tipico misprice the small markets? (kind = price)
   The markets file gives a fair price and a threshold for every small market.
   When Tipico's price is at or above the threshold, write it down. Nothing
   else in the project knows Tipico's prices, so this log is the only way
   the idea can ever be tested.

2. Does your own reading of a match know something the price does not?
   (kind = lean)
   Lineup surprises, rotation, a coach's plan: write the side you lean to
   before kick-off, with the reason, and the Tipico price if you have it.

Both are judged the same way as everything else here — against the closing
line, not the result. `clv` is the return per unit at your Tipico price under
the de-vigged closing probabilities (a push refunds), and for a lean `move` is
how far the closing market moved toward your side from the morning snapshot.
Results come too, but a few dozen results say nothing; the closing line starts
to say something after a hundred or two.

Only league matches settle on their own: their results and closing odds come
from football-data.co.uk a day or two later. European and national-team rows
are kept but stay open.

Usage:
  python -m src.observe add MATCH_ID BTTS_Y --odds 1.95
  python -m src.observe add MATCH_ID A --lean --reason lineup --note "帕尔默替补"
  python -m src.observe settle
  python -m src.observe summary
"""
from __future__ import annotations

import argparse
import math
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from .config import ROOT, load_config
from .data import load_history
from .derived import SELECTIONS, expected_return, fair_table, settle_value
from .ledger import results_for_div

COLUMNS = ["id", "logged_at", "kind", "match_id", "div", "date", "home", "away",
           "selection", "label", "tipico_odds", "p_win_pre", "p_push_pre", "fair_pre",
           "min_odds_pre", "edge_pre", "reason", "note", "status", "score", "outcome",
           "p_win_close", "p_push_close", "clv", "move", "pnl"]

TEXT_COLUMNS = ["id", "logged_at", "kind", "match_id", "div", "home", "away", "selection",
                "label", "reason", "note", "status", "score", "outcome"]

REASONS = {"lineup": "首发/阵容意外", "injury": "伤停", "rotation": "轮换",
           "tactics": "战术/教练意图", "motivation": "战意/赛程形势",
           "fatigue": "赛程密度/体能", "weather": "天气/场地", "other": "其他"}

# how many recent markets files to search for a match id
LOOKBACK_FILES = 10


def path_for(cfg: dict, root: Path = ROOT) -> Path:
    return Path(root) / cfg["paths"].get("observations", "bets/observations.csv")


def load(path: Path) -> pd.DataFrame:
    if not path.exists():
        return pd.DataFrame(columns=COLUMNS)
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"])
    for c in COLUMNS:
        if c not in df.columns:
            df[c] = None
    # columns that are still empty read back as float, and then refuse text
    for c in TEXT_COLUMNS:
        df[c] = df[c].astype(object)
    return df[COLUMNS]


def save(df: pd.DataFrame, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    out = df.copy()
    out["date"] = pd.to_datetime(out["date"]).dt.strftime("%Y-%m-%d")
    out.to_csv(path, index=False)


def find_snapshot(match_id: str, selection: str, cfg: dict, root: Path = ROOT) -> dict:
    """The morning's fair price for this selection, from the newest markets file."""
    reports = Path(root) / cfg["paths"]["reports"]
    files = sorted(reports.glob("*_markets.csv"), reverse=True)[:LOOKBACK_FILES]
    for f in files:
        df = pd.read_csv(f)
        hit = df[(df["match_id"] == match_id) & (df["selection"] == selection)]
        if not hit.empty:
            r = hit.iloc[0].to_dict()
            r["date"] = pd.Timestamp(r["date"])
            return r
    same_day = sorted({m for f in files for m in pd.read_csv(f, usecols=["match_id"])["match_id"]
                       if m.startswith(match_id[:8])})[:8]
    hint = f" 同一天的比赛 ID：{', '.join(same_day)}" if same_day else ""
    raise SystemExit(f"在最近 {len(files)} 份小盘口文件里找不到 {match_id}（{selection}）。{hint}")


def add(match_id: str, selection: str, cfg: dict, root: Path = ROOT, odds: float | None = None,
        lean: bool = False, reason: str | None = None, note: str | None = None,
        now: datetime | None = None) -> dict:
    if selection not in SELECTIONS:
        raise SystemExit(f"不认识的选项 {selection}。可选：{', '.join(SELECTIONS)}")
    if not lean and odds is None:
        raise SystemExit("价格记录必须填 Tipico 赔率（--odds）。")
    if odds is not None and not (odds > 1.0 and math.isfinite(odds)):
        raise SystemExit(f"赔率 {odds} 不对，应该大于 1，例如 1.95。")
    if reason is not None and reason not in REASONS:
        raise SystemExit(f"不认识的理由 {reason}。可选：{', '.join(REASONS)}")
    snap = find_snapshot(match_id, selection, cfg, root)
    now = now or datetime.now(timezone.utc)
    pw, pp = float(snap["p_win"]), float(snap["p_push"])
    row = {
        "id": f"{match_id}-{selection}-{now:%H%M%S}",
        "logged_at": now.strftime("%Y-%m-%d %H:%M"),
        "kind": "lean" if lean else "price",
        "match_id": match_id, "div": snap["div"], "date": snap["date"],
        "home": snap["home"], "away": snap["away"],
        "selection": selection, "label": SELECTIONS[selection][0],
        "tipico_odds": odds, "p_win_pre": round(pw, 4), "p_push_pre": round(pp, 4),
        "fair_pre": round(float(snap["fair_odds"]), 3),
        "min_odds_pre": round(float(snap["min_odds"]), 3),
        "edge_pre": round(expected_return(odds, pw, pp), 4) if odds else None,
        "reason": reason, "note": note, "status": "open",
    }
    path = path_for(cfg, root)
    df = load(path)
    save(pd.concat([df, pd.DataFrame([row])], ignore_index=True)[COLUMNS], path)
    return row


def settle(cfg: dict, root: Path = ROOT, history_loader=load_history, today=None) -> int:
    """Fill in result, closing probabilities, CLV and move where the data has arrived."""
    path = path_for(cfg, root)
    df = load(path)
    todo = df[(df["status"] == "open") & df["div"].isin(cfg["leagues"])]
    if todo.empty:
        return 0
    rho = (cfg.get("derived") or {}).get("rho", 0.0)
    method = cfg.get("market", {}).get("devig", "shin")
    cache = Path(root) / cfg["paths"]["cache"]
    done = 0
    for div in todo["div"].unique():
        hist = results_for_div(div, cfg, cache, today=today, history_loader=history_loader,
                               root=root)
        if hist.empty:
            continue
        for idx, r in todo[todo["div"] == div].iterrows():
            m = hist[(hist["home"] == r["home"]) & (hist["away"] == r["away"])
                     & ((hist["date"] - pd.Timestamp(r["date"])).abs() <= pd.Timedelta(days=3))]
            if m.empty:
                continue
            g = m.iloc[0]
            close = fair_table(g, rho, closing=True, method=method)
            if close is None:
                continue        # result in, closing odds not yet: wait for the next run
            hg, ag = int(g["hg"]), int(g["ag"])
            out = settle_value(r["selection"], hg, ag)
            pw, pp = close["probs"][r["selection"]]
            odds = r["tipico_odds"]
            has_odds = pd.notna(odds)
            df.loc[idx, ["status", "score", "outcome"]] = ["settled", f"{hg}-{ag}", out]
            df.loc[idx, ["p_win_close", "p_push_close"]] = [round(pw, 4), round(pp, 4)]
            df.loc[idx, "move"] = round(pw - float(r["p_win_pre"]), 4)
            if has_odds:
                df.loc[idx, "clv"] = round(expected_return(float(odds), pw, pp), 4)
                df.loc[idx, "pnl"] = {"win": float(odds) - 1, "push": 0.0, "lose": -1.0}[out]
            done += 1
    save(df, path)
    return done


def _mean_ci(x: pd.Series) -> str:
    x = pd.to_numeric(x, errors="coerce").dropna()
    if x.empty:
        return "—"
    if len(x) < 2:
        return f"{x.mean() * 100:+.1f}%（1 条）"
    half = 1.96 * x.std(ddof=1) / math.sqrt(len(x))
    return f"{x.mean() * 100:+.1f}% ± {half * 100:.1f}%"


def summarize(df: pd.DataFrame) -> str:
    if df.empty:
        return "还没有任何记录。"
    lines = []
    for kind, title in (("price", "价格记录（Tipico 小盘口价 ≥ 门槛）"),
                        ("lean", "我的判断")):
        s = df[df["kind"] == kind]
        if s.empty:
            continue
        settled = s[s["status"] == "settled"]
        lines.append(f"{title}：共 {len(s)} 条，已结算 {len(settled)} 条")
        if kind == "price" or s["tipico_odds"].notna().any():
            lines.append(f"  CLV（按收盘去水概率）：{_mean_ci(settled['clv'])}")
        if kind == "lean":
            mv = pd.to_numeric(settled["move"], errors="coerce").dropna()
            if not mv.empty:
                lines.append(f"  市场朝你的方向移动：{_mean_ci(settled['move']).replace('%', ' 点')}，"
                             f"朝你移动的比例 {(mv > 0).mean():.0%}")
        pnl = pd.to_numeric(settled["pnl"], errors="coerce").dropna()
        if not pnl.empty:
            lines.append(f"  每注 1 单位的盈亏：{pnl.sum():+.2f}（{len(pnl)} 注，ROI {pnl.mean():+.1%}）")
    lines.append("区间是 95% 置信区间。区间跨过 0 就说明还看不出东西；一般要一两百条才开始有意义。")
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser(description="Tipico 价格和赛前判断的记录")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add")
    a.add_argument("match_id")
    a.add_argument("selection", help=f"选项：{', '.join(SELECTIONS)}")
    a.add_argument("--odds", type=float, help="Tipico 赔率")
    a.add_argument("--lean", action="store_true", help="这是我自己的判断，而不是价格记录")
    a.add_argument("--reason", choices=list(REASONS))
    a.add_argument("--note")
    sub.add_parser("settle")
    sub.add_parser("summary")
    args = ap.parse_args()
    cfg = load_config()
    if args.cmd == "add":
        r = add(args.match_id, args.selection, cfg, odds=args.odds, lean=args.lean,
                reason=args.reason, note=args.note)
        msg = f"已记录：{r['home']} vs {r['away']} · {r['label']}"
        if r["tipico_odds"]:
            msg += (f" @ {r['tipico_odds']}（公平 {r['fair_pre']}，门槛 {r['min_odds_pre']}，"
                    f"按早上的市场算期望 {r['edge_pre']:+.1%}）")
        print(msg)
    elif args.cmd == "settle":
        print(f"结算了 {settle(cfg)} 条记录")
    else:
        print(summarize(load(path_for(cfg))))


if __name__ == "__main__":
    main()
