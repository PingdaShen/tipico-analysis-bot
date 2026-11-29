# 投注建议 · 2026-11-29

覆盖 11-29 至 11-30 开赛的比赛 · 本金 €10 · 最低赔率 1.50 · 最低优势 3% · 分析了 60 场比赛

## 联赛

| # | 比赛 | 赛事 | 日期 | 选项 | 公平赔率 | **Tipico 最低赔率** | 可得赔率 | 注额 |
|---|---|---|---|---|---|---|---|---|
| 1 | Crystal Palace vs Hull | 英超 | 11-29 15:05 | 客胜 Hull | 3.36 | **3.46** | 3.85* | €1.00 |
| 2 | Standard vs Club Brugge | 比甲 | 11-29 18:30 | 小于 2.5 球 | 2.68 | **2.76** | 2.85* | €1.00 |
| 3 | Sunderland vs Tottenham | 英超 | 11-29 15:05 | 主胜 Sunderland | 3.42 | **3.52** | 3.62* | €1.00 |
| 4 | Atromitos vs Panathinaikos | 希超 | 11-29 16:00 | 平局 | 4.17 | **4.29** | 4.33* | €1.00 |
| 5 | Mallorca vs Castellon | 西乙 | 11-29 16:15 | 小于 2.5 球 | 1.87 | **1.93** | 1.94* | €1.00 |
| 6 | Benfica vs Famalicao | 葡超 | 11-30 21:15 | 小于 2.5 球 | 2.63 | **2.71** | 2.71* | €1.00 |

## 投注 ID

record-bet 表单要填这个（点代码块右上角可直接复制）：

**1. Crystal Palace vs Hull — 客胜 Hull**

```
20261129-E0-CrystalPalace-Hull-A
```

**2. Standard vs Club Brugge — 小于 2.5 球**

```
20261129-B1-Standard-ClubBrugge-U25
```

**3. Sunderland vs Tottenham — 主胜 Sunderland**

```
20261129-E0-Sunderland-Tottenham-H
```

**4. Atromitos vs Panathinaikos — 平局**

```
20261129-G1-Atromitos-Panathinaikos-D
```

**5. Mallorca vs Castellon — 小于 2.5 球**

```
20261129-SP2-Mallorca-Castellon-U25
```

**6. Benfica vs Famalicao — 小于 2.5 球**

```
20261130-P1-Benfica-Famalicao-U25
```

## 怎么用

1. 在 Tipico App 里找到比赛和对应选项。
2. **只有 Tipico 赔率 ≥ 最低赔率时才下注**，否则跳过这一注。
3. 下注后在 Actions 页面跑 **record-bet**，填 ID、实际赔率、注额。

<details><summary>用终端的话</summary>

```bash
python -m src.ledger add 20261129-E0-CrystalPalace-Hull-A --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261129-B1-Standard-ClubBrugge-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261129-E0-Sunderland-Tottenham-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261129-G1-Atromitos-Panathinaikos-D --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261129-SP2-Mallorca-Castellon-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261130-P1-Benfica-Famalicao-U25 --odds <Tipico赔率> --stake 1.00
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
| Standard vs Club Brugge | 客胜 Club Brugge + 小于 2.5 球 | 6.03 | **6.21** | 4.48 |
| Standard vs Club Brugge | 平局 + 小于 2.5 球 | 7.06 | **7.27** | 12.59 |
| Standard vs Club Brugge | 主胜 Standard + 小于 2.5 球 | 15.35 | **15.81** | 14.26 |
| Crystal Palace vs Hull | 平局 + 小于 2.5 球 | 4.63 | **4.77** | 7.16 |
| Crystal Palace vs Hull | 客胜 Hull + 大于 2.5 球 | 5.52 | **5.69** | 6.89 |
| Crystal Palace vs Hull | 客胜 Hull + 小于 2.5 球 | 8.59 | **8.84** | 6.56 |
| Sunderland vs Tottenham | 平局 + 小于 2.5 球 | 4.31 | **4.44** | 6.36 |
| Sunderland vs Tottenham | 主胜 Sunderland + 大于 2.5 球 | 6.05 | **6.23** | 7.51 |
| Sunderland vs Tottenham | 主胜 Sunderland + 小于 2.5 球 | 7.86 | **8.09** | 6.27 |
| Atromitos vs Panathinaikos | 平局 + 小于 2.5 球 | 5.07 | **5.23** | 8.12 |
| Atromitos vs Panathinaikos | 主胜 Atromitos + 大于 2.5 球 | 11.30 | **11.64** | 12.92 |
| Atromitos vs Panathinaikos | 主胜 Atromitos + 小于 2.5 球 | 14.16 | **14.59** | 12.24 |
| Atromitos vs Panathinaikos | 平局 + 大于 2.5 球 | 23.39 | **24.09** | 8.57 |
| Benfica vs Famalicao | 主胜 Benfica + 小于 2.5 球 | 4.27 | **4.40** | 3.47 |
| Benfica vs Famalicao | 平局 + 小于 2.5 球 | 9.49 | **9.77** | 17.55 |
| Benfica vs Famalicao | 客胜 Famalicao + 大于 2.5 球 | 19.13 | **19.71** | 17.31 |
| Benfica vs Famalicao | 平局 + 大于 2.5 球 | 22.55 | **23.22** | 10.78 |
| Mallorca vs Castellon | 平局 + 小于 2.5 球 | 4.41 | **4.54** | 6.54 |
| Mallorca vs Castellon | 主胜 Mallorca + 小于 2.5 球 | 5.76 | **5.93** | 4.47 |
| Mallorca vs Castellon | 客胜 Castellon + 小于 2.5 球 | 7.49 | **7.72** | 6.36 |

---
开球时间已换算成德国时间（report.kickoff_offset_hours），仍请以 Tipico 显示为准。本报告是模型输出，不保证盈利；只用亏得起的钱。