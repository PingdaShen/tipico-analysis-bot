# 投注建议 · 2026-12-02

覆盖 12-02 至 12-03 开赛的比赛 · 本金 €10 · 最低赔率 1.50 · 最低优势 3% · 分析了 17 场比赛

## 联赛

| # | 比赛 | 赛事 | 日期 | 选项 | 公平赔率 | **Tipico 最低赔率** | 可得赔率 | 注额 |
|---|---|---|---|---|---|---|---|---|
| 1 | Hull vs Nott'm Forest | 英超 | 12-02 20:30 | 主胜 Hull | 3.25 | **3.35** | 3.80* | €1.00 |
| 2 | Rangers vs Dundee United | 苏超 | 12-02 20:45 | 小于 2.5 球 | 3.55 | **3.66** | 3.66* | €1.00 |
| 3 | Tottenham vs Fulham | 英超 | 12-03 21:00 | 客胜 Fulham | 4.23 | **4.35** | 4.50* | €1.00 |

## 投注 ID

record-bet 表单要填这个（点代码块右上角可直接复制）：

**1. Hull vs Nott'm Forest — 主胜 Hull**

```
20261202-E0-Hull-NottmForest-H
```

**2. Rangers vs Dundee United — 小于 2.5 球**

```
20261202-SC0-Rangers-DundeeUnited-U25
```

**3. Tottenham vs Fulham — 客胜 Fulham**

```
20261203-E0-Tottenham-Fulham-A
```

## 怎么用

1. 在 Tipico App 里找到比赛和对应选项。
2. **只有 Tipico 赔率 ≥ 最低赔率时才下注**，否则跳过这一注。
3. 下注后在 Actions 页面跑 **record-bet**，填 ID、实际赔率、注额。

<details><summary>用终端的话</summary>

```bash
python -m src.ledger add 20261202-E0-Hull-NottmForest-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261202-SC0-Rangers-DundeeUnited-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261203-E0-Tottenham-Fulham-A --odds <Tipico赔率> --stake 1.00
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
| Hull vs Nott'm Forest | 平局 + 小于 2.5 球 | 4.45 | **4.58** | 6.65 |
| Hull vs Nott'm Forest | 主胜 Hull + 大于 2.5 球 | 5.56 | **5.73** | 7.05 |
| Hull vs Nott'm Forest | 主胜 Hull + 小于 2.5 球 | 7.80 | **8.04** | 6.02 |
| Tottenham vs Fulham | 平局 + 小于 2.5 球 | 5.00 | **5.15** | 7.79 |
| Tottenham vs Fulham | 客胜 Fulham + 大于 2.5 球 | 7.12 | **7.33** | 8.33 |
| Tottenham vs Fulham | 客胜 Fulham + 小于 2.5 球 | 10.41 | **10.72** | 8.58 |
| Rangers vs Dundee United | 主胜 Rangers + 小于 2.5 球 | 6.27 | **6.46** | 4.77 |
| Rangers vs Dundee United | 平局 + 小于 2.5 球 | 11.36 | **11.70** | 23.83 |
| Rangers vs Dundee United | 客胜 Dundee United + 大于 2.5 球 | 13.62 | **14.03** | 12.92 |
| Rangers vs Dundee United | 客胜 Dundee United + 小于 2.5 球 | 29.10 | **29.97** | 32.92 |

---
开球时间已换算成德国时间（report.kickoff_offset_hours），仍请以 Tipico 显示为准。本报告是模型输出，不保证盈利；只用亏得起的钱。