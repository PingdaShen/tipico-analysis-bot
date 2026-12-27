# 投注建议 · 2026-12-27

覆盖 12-27 至 12-28 开赛的比赛 · 本金 €10 · 最低赔率 1.50 · 最低优势 3% · 分析了 30 场比赛

## 联赛

| # | 比赛 | 赛事 | 日期 | 选项 | 公平赔率 | **Tipico 最低赔率** | 可得赔率 | 注额 |
|---|---|---|---|---|---|---|---|---|
| 1 | Genk vs Lommel SK | 比甲 | 12-27 16:00 | 小于 2.5 球 | 2.72 | **2.80** | 2.87* | €1.00 |
| 2 | Porto vs Nacional | 葡超 | 12-28 21:45 | 小于 2.5 球 | 2.95 | **3.03** | 3.15* | €1.00 |

## 投注 ID

record-bet 表单要填这个（点代码块右上角可直接复制）：

**1. Genk vs Lommel SK — 小于 2.5 球**

```
20261227-B1-Genk-LommelSK-U25
```

**2. Porto vs Nacional — 小于 2.5 球**

```
20261228-P1-Porto-Nacional-U25
```

## 怎么用

1. 在 Tipico App 里找到比赛和对应选项。
2. **只有 Tipico 赔率 ≥ 最低赔率时才下注**，否则跳过这一注。
3. 下注后在 Actions 页面跑 **record-bet**，填 ID、实际赔率、注额。

<details><summary>用终端的话</summary>

```bash
python -m src.ledger add 20261227-B1-Genk-LommelSK-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261228-P1-Porto-Nacional-U25 --odds <Tipico赔率> --stake 1.00
```

</details>

「可得赔率」带 * 的是市场最高赔率（只说明这个价格在市场上存在，
不一定在 Tipico）；不带 * 的是你自己填进来的 Tipico 赔率。

## 同场组合参考（胜负 + 大小球）

没有数据源报组合赔率，所以这些**不是推荐**，只是阈值：
在 Tipico 的组合投注里找到对应选项，**赔率 ≥ 最低赔率才值得下**。
注意组合的公平赔率不等于两个盘口相乘——平局和大球强烈负相关。

| 比赛 | 组合 | 公平赔率 | **最低赔率** | 相乘会误算成 |
|---|---|---|---|---|
| Genk vs Lommel SK | 主胜 Genk + 小于 2.5 球 | 5.45 | **5.62** | 4.24 |
| Genk vs Lommel SK | 平局 + 小于 2.5 球 | 7.66 | **7.89** | 13.71 |
| Genk vs Lommel SK | 客胜 Lommel SK + 大于 2.5 球 | 9.40 | **9.69** | 9.85 |
| Genk vs Lommel SK | 客胜 Lommel SK + 小于 2.5 球 | 18.37 | **18.92** | 16.89 |
| Porto vs Nacional | 主胜 Porto + 小于 2.5 球 | 4.36 | **4.49** | 3.53 |
| Porto vs Nacional | 平局 + 小于 2.5 球 | 11.72 | **12.08** | 26.20 |
| Porto vs Nacional | 客胜 Nacional + 大于 2.5 球 | 35.64 | **36.71** | 28.65 |
| Porto vs Nacional | 客胜 Nacional + 小于 2.5 球 | 40.37 | **41.58** | 55.77 |

---
开球时间已换算成德国时间（report.kickoff_offset_hours），仍请以 Tipico 显示为准。本报告是模型输出，不保证盈利；只用亏得起的钱。