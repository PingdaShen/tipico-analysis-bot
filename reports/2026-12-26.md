# 投注建议 · 2026-12-26

覆盖 12-26 至 12-27 开赛的比赛 · 本金 €10 · 最低赔率 1.50 · 最低优势 3% · 分析了 93 场比赛

## 联赛

| # | 比赛 | 赛事 | 日期 | 选项 | 公平赔率 | **Tipico 最低赔率** | 可得赔率 | 注额 |
|---|---|---|---|---|---|---|---|---|
| 1 | Hull vs Liverpool | 英超 | 12-26 18:30 | 主胜 Hull | 4.18 | **4.31** | 5.44* | €1.00 |
| 2 | Celtic vs Motherwell | 苏超 | 12-26 16:00 | 小于 2.5 球 | 3.08 | **3.17** | 3.36* | €1.00 |
| 3 | Standard vs St. Gilloise | 比甲 | 12-26 20:45 | 小于 2.5 球 | 2.06 | **2.12** | 2.22* | €1.00 |
| 4 | Shrewsbury vs Swindon | 英乙 | 12-26 16:00 | 客胜 Swindon | 3.20 | **3.30** | 3.44* | €1.00 |
| 5 | Leicester vs AFC Wimbledon | 英甲 | 12-26 16:00 | 小于 2.5 球 | 2.58 | **2.65** | 2.70* | €1.00 |
| 6 | Genk vs Lommel SK | 比甲 | 12-27 16:00 | 小于 2.5 球 | 2.72 | **2.80** | 2.87* | €1.00 |

## 投注 ID

record-bet 表单要填这个（点代码块右上角可直接复制）：

**1. Hull vs Liverpool — 主胜 Hull**

```
20261226-E0-Hull-Liverpool-H
```

**2. Celtic vs Motherwell — 小于 2.5 球**

```
20261226-SC0-Celtic-Motherwell-U25
```

**3. Standard vs St. Gilloise — 小于 2.5 球**

```
20261226-B1-Standard-StGilloise-U25
```

**4. Shrewsbury vs Swindon — 客胜 Swindon**

```
20261226-E3-Shrewsbury-Swindon-A
```

**5. Leicester vs AFC Wimbledon — 小于 2.5 球**

```
20261226-E2-Leicester-AFCWimbledon-U25
```

**6. Genk vs Lommel SK — 小于 2.5 球**

```
20261227-B1-Genk-LommelSK-U25
```

## 怎么用

1. 在 Tipico App 里找到比赛和对应选项。
2. **只有 Tipico 赔率 ≥ 最低赔率时才下注**，否则跳过这一注。
3. 下注后在 Actions 页面跑 **record-bet**，填 ID、实际赔率、注额。

<details><summary>用终端的话</summary>

```bash
python -m src.ledger add 20261226-E0-Hull-Liverpool-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261226-SC0-Celtic-Motherwell-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261226-B1-Standard-StGilloise-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261226-E3-Shrewsbury-Swindon-A --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261226-E2-Leicester-AFCWimbledon-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261227-B1-Genk-LommelSK-U25 --odds <Tipico赔率> --stake 1.00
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
| Standard vs St. Gilloise | 客胜 St. Gilloise + 小于 2.5 球 | 4.43 | **4.57** | 3.36 |
| Standard vs St. Gilloise | 平局 + 小于 2.5 球 | 5.40 | **5.56** | 9.00 |
| Standard vs St. Gilloise | 主胜 Standard + 小于 2.5 球 | 13.47 | **13.88** | 13.12 |
| Genk vs Lommel SK | 主胜 Genk + 小于 2.5 球 | 5.45 | **5.62** | 4.24 |
| Genk vs Lommel SK | 平局 + 小于 2.5 球 | 7.66 | **7.89** | 13.71 |
| Genk vs Lommel SK | 客胜 Lommel SK + 大于 2.5 球 | 9.40 | **9.69** | 9.85 |
| Genk vs Lommel SK | 客胜 Lommel SK + 小于 2.5 球 | 18.37 | **18.92** | 16.89 |
| Hull vs Liverpool | 平局 + 小于 2.5 球 | 5.59 | **5.76** | 9.27 |
| Hull vs Liverpool | 主胜 Hull + 大于 2.5 球 | 6.42 | **6.61** | 7.61 |
| Hull vs Liverpool | 主胜 Hull + 小于 2.5 球 | 12.03 | **12.39** | 9.30 |
| Leicester vs AFC Wimbledon | 主胜 Leicester + 小于 2.5 球 | 4.76 | **4.91** | 3.71 |
| Leicester vs AFC Wimbledon | 平局 + 小于 2.5 球 | 7.66 | **7.89** | 14.05 |
| Leicester vs AFC Wimbledon | 客胜 AFC Wimbledon + 大于 2.5 球 | 13.21 | **13.61** | 13.24 |
| Leicester vs AFC Wimbledon | 客胜 AFC Wimbledon + 小于 2.5 球 | 20.94 | **21.57** | 20.86 |
| Shrewsbury vs Swindon | 客胜 Swindon + 大于 2.5 球 | 5.18 | **5.34** | 6.17 |
| Shrewsbury vs Swindon | 客胜 Swindon + 小于 2.5 球 | 8.37 | **8.63** | 6.65 |
| Celtic vs Motherwell | 主胜 Celtic + 小于 2.5 球 | 5.19 | **5.35** | 4.09 |
| Celtic vs Motherwell | 平局 + 小于 2.5 球 | 10.49 | **10.81** | 20.96 |
| Celtic vs Motherwell | 客胜 Motherwell + 大于 2.5 球 | 15.71 | **16.18** | 14.69 |
| Celtic vs Motherwell | 客胜 Motherwell + 小于 2.5 球 | 26.87 | **27.67** | 30.49 |

---
开球时间已换算成德国时间（report.kickoff_offset_hours），仍请以 Tipico 显示为准。本报告是模型输出，不保证盈利；只用亏得起的钱。