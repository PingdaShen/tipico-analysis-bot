# 投注建议 · 2026-12-13

覆盖 12-13 至 12-14 开赛的比赛 · 本金 €10 · 最低赔率 1.50 · 最低优势 3% · 分析了 63 场比赛

## 联赛

| # | 比赛 | 赛事 | 日期 | 选项 | 公平赔率 | **Tipico 最低赔率** | 可得赔率 | 注额 |
|---|---|---|---|---|---|---|---|---|
| 1 | Parma vs Fiorentina | 意甲 | 12-13 18:00 | 主胜 Parma | 4.82 | **4.97** | 5.45* | €1.00 |
| 2 | Real Madrid vs Osasuna | 西甲 | 12-13 21:00 | 小于 2.5 球 | 3.30 | **3.39** | 3.54* | €1.00 |
| 3 | Kocaelispor vs Genclerbirligi | 土超 | 12-13 11:30 | 小于 2.5 球 | 1.75 | **1.80** | 1.85* | €1.00 |
| 4 | Sudtirol vs Verona | 意乙 | 12-13 15:00 | 主胜 Sudtirol | 3.51 | **3.61** | 3.68* | €1.00 |
| 5 | Osnabruck vs St Pauli | 德乙 | 12-13 13:30 | 小于 2.5 球 | 1.91 | **1.97** | 2.00* | €1.00 |
| 6 | Hull vs Tottenham | 英超 | 12-14 21:00 | 主胜 Hull | 3.32 | **3.42** | 4.51* | €1.00 |
| 7 | Sochaux vs Montpellier | 法乙 | 12-14 20:45 | 小于 2.5 球 | 1.68 | **1.73** | 1.79* | €1.00 |

## 投注 ID

record-bet 表单要填这个（点代码块右上角可直接复制）：

**1. Parma vs Fiorentina — 主胜 Parma**

```
20261213-I1-Parma-Fiorentina-H
```

**2. Real Madrid vs Osasuna — 小于 2.5 球**

```
20261213-SP1-RealMadrid-Osasuna-U25
```

**3. Kocaelispor vs Genclerbirligi — 小于 2.5 球**

```
20261213-T1-Kocaelispor-Genclerbirligi-U25
```

**4. Sudtirol vs Verona — 主胜 Sudtirol**

```
20261213-I2-Sudtirol-Verona-H
```

**5. Osnabruck vs St Pauli — 小于 2.5 球**

```
20261213-D2-Osnabruck-StPauli-U25
```

**6. Hull vs Tottenham — 主胜 Hull**

```
20261214-E0-Hull-Tottenham-H
```

**7. Sochaux vs Montpellier — 小于 2.5 球**

```
20261214-F2-Sochaux-Montpellier-U25
```

## 怎么用

1. 在 Tipico App 里找到比赛和对应选项。
2. **只有 Tipico 赔率 ≥ 最低赔率时才下注**，否则跳过这一注。
3. 下注后在 Actions 页面跑 **record-bet**，填 ID、实际赔率、注额。

<details><summary>用终端的话</summary>

```bash
python -m src.ledger add 20261213-I1-Parma-Fiorentina-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261213-SP1-RealMadrid-Osasuna-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261213-T1-Kocaelispor-Genclerbirligi-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261213-I2-Sudtirol-Verona-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261213-D2-Osnabruck-StPauli-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261214-E0-Hull-Tottenham-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261214-F2-Sochaux-Montpellier-U25 --odds <Tipico赔率> --stake 1.00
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
| Osnabruck vs St Pauli | 平局 + 小于 2.5 球 | 4.45 | **4.58** | 6.77 |
| Osnabruck vs St Pauli | 客胜 St Pauli + 小于 2.5 球 | 5.62 | **5.79** | 4.46 |
| Osnabruck vs St Pauli | 主胜 Osnabruck + 小于 2.5 球 | 8.24 | **8.49** | 6.57 |
| Hull vs Tottenham | 平局 + 小于 2.5 球 | 4.69 | **4.83** | 7.17 |
| Hull vs Tottenham | 主胜 Hull + 大于 2.5 球 | 5.51 | **5.68** | 7.04 |
| Hull vs Tottenham | 主胜 Hull + 小于 2.5 球 | 8.35 | **8.60** | 6.28 |
| Sochaux vs Montpellier | 平局 + 小于 2.5 球 | 3.92 | **4.03** | 5.77 |
| Sochaux vs Montpellier | 客胜 Montpellier + 小于 2.5 球 | 4.66 | **4.80** | 3.51 |
| Sochaux vs Montpellier | 主胜 Sochaux + 小于 2.5 球 | 7.89 | **8.13** | 7.24 |
| Parma vs Fiorentina | 客胜 Fiorentina + 小于 2.5 球 | 4.49 | **4.62** | 3.66 |
| Parma vs Fiorentina | 平局 + 小于 2.5 球 | 5.47 | **5.63** | 8.37 |
| Parma vs Fiorentina | 主胜 Parma + 大于 2.5 球 | 8.52 | **8.78** | 9.56 |
| Parma vs Fiorentina | 主胜 Parma + 小于 2.5 球 | 11.12 | **11.45** | 9.73 |
| Sudtirol vs Verona | 平局 + 小于 2.5 球 | 4.58 | **4.71** | 6.88 |
| Sudtirol vs Verona | 主胜 Sudtirol + 大于 2.5 球 | 5.98 | **6.16** | 7.27 |
| Sudtirol vs Verona | 主胜 Sudtirol + 小于 2.5 球 | 8.49 | **8.74** | 6.78 |
| Sudtirol vs Verona | 平局 + 大于 2.5 球 | 16.03 | **16.51** | 7.37 |
| Real Madrid vs Osasuna | 主胜 Real Madrid + 小于 2.5 球 | 5.13 | **5.28** | 4.04 |
| Real Madrid vs Osasuna | 平局 + 小于 2.5 球 | 11.88 | **12.24** | 27.54 |
| Real Madrid vs Osasuna | 客胜 Osasuna + 大于 2.5 球 | 24.96 | **25.71** | 22.34 |
| Real Madrid vs Osasuna | 平局 + 大于 2.5 球 | 28.17 | **29.02** | 12.00 |
| Kocaelispor vs Genclerbirligi | 平局 + 小于 2.5 球 | 4.14 | **4.27** | 6.22 |
| Kocaelispor vs Genclerbirligi | 主胜 Kocaelispor + 小于 2.5 球 | 4.43 | **4.56** | 3.45 |
| Kocaelispor vs Genclerbirligi | 客胜 Genclerbirligi + 小于 2.5 球 | 9.47 | **9.76** | 8.19 |

---
开球时间已换算成德国时间（report.kickoff_offset_hours），仍请以 Tipico 显示为准。本报告是模型输出，不保证盈利；只用亏得起的钱。