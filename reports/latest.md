# 投注建议 · 2026-12-12

覆盖 12-12 至 12-13 开赛的比赛 · 本金 €10 · 最低赔率 1.50 · 最低优势 3% · 分析了 157 场比赛

## 联赛

| # | 比赛 | 赛事 | 日期 | 选项 | 公平赔率 | **Tipico 最低赔率** | 可得赔率 | 注额 |
|---|---|---|---|---|---|---|---|---|
| 1 | Dunfermline vs Stenhousemuir | 苏冠 | 12-12 16:00 | 平局 | 4.13 | **4.26** | 4.69* | €1.00 |
| 2 | Kortrijk vs Lommel SK | 比甲 | 12-12 16:00 | 客胜 Lommel SK | 2.69 | **2.77** | 3.01* | €1.00 |
| 3 | Burton vs Reading | 英甲 | 12-12 13:30 | 主胜 Burton | 4.26 | **4.39** | 4.65* | €1.00 |
| 4 | Exeter vs Rochdale | 英乙 | 12-12 16:00 | 小于 2.5 球 | 1.69 | **1.75** | 1.83* | €1.00 |
| 5 | Stranraer vs Forfar | 苏乙 | 12-12 16:00 | 小于 2.5 球 | 2.13 | **2.20** | 2.29* | €1.00 |
| 6 | Parma vs Fiorentina | 意甲 | 12-13 18:00 | 主胜 Parma | 4.82 | **4.97** | 5.45* | €1.00 |
| 7 | Real Madrid vs Osasuna | 西甲 | 12-13 21:00 | 小于 2.5 球 | 3.30 | **3.39** | 3.54* | €1.00 |
| 8 | Kocaelispor vs Genclerbirligi | 土超 | 12-13 11:30 | 小于 2.5 球 | 1.75 | **1.80** | 1.85* | €1.00 |
| 9 | Sudtirol vs Verona | 意乙 | 12-13 15:00 | 主胜 Sudtirol | 3.51 | **3.61** | 3.68* | €1.00 |
| 10 | Osnabruck vs St Pauli | 德乙 | 12-13 13:30 | 小于 2.5 球 | 1.91 | **1.97** | 2.00* | €1.00 |

## 投注 ID

record-bet 表单要填这个（点代码块右上角可直接复制）：

**1. Dunfermline vs Stenhousemuir — 平局**

```
20261212-SC1-Dunfermline-Stenhousemuir-D
```

**2. Kortrijk vs Lommel SK — 客胜 Lommel SK**

```
20261212-B1-Kortrijk-LommelSK-A
```

**3. Burton vs Reading — 主胜 Burton**

```
20261212-E2-Burton-Reading-H
```

**4. Exeter vs Rochdale — 小于 2.5 球**

```
20261212-E3-Exeter-Rochdale-U25
```

**5. Stranraer vs Forfar — 小于 2.5 球**

```
20261212-SC3-Stranraer-Forfar-U25
```

**6. Parma vs Fiorentina — 主胜 Parma**

```
20261213-I1-Parma-Fiorentina-H
```

**7. Real Madrid vs Osasuna — 小于 2.5 球**

```
20261213-SP1-RealMadrid-Osasuna-U25
```

**8. Kocaelispor vs Genclerbirligi — 小于 2.5 球**

```
20261213-T1-Kocaelispor-Genclerbirligi-U25
```

**9. Sudtirol vs Verona — 主胜 Sudtirol**

```
20261213-I2-Sudtirol-Verona-H
```

**10. Osnabruck vs St Pauli — 小于 2.5 球**

```
20261213-D2-Osnabruck-StPauli-U25
```

## 怎么用

1. 在 Tipico App 里找到比赛和对应选项。
2. **只有 Tipico 赔率 ≥ 最低赔率时才下注**，否则跳过这一注。
3. 下注后在 Actions 页面跑 **record-bet**，填 ID、实际赔率、注额。

<details><summary>用终端的话</summary>

```bash
python -m src.ledger add 20261212-SC1-Dunfermline-Stenhousemuir-D --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261212-B1-Kortrijk-LommelSK-A --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261212-E2-Burton-Reading-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261212-E3-Exeter-Rochdale-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261212-SC3-Stranraer-Forfar-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261213-I1-Parma-Fiorentina-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261213-SP1-RealMadrid-Osasuna-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261213-T1-Kocaelispor-Genclerbirligi-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261213-I2-Sudtirol-Verona-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261213-D2-Osnabruck-StPauli-U25 --odds <Tipico赔率> --stake 1.00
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
| Kortrijk vs Lommel SK | 客胜 Lommel SK + 大于 2.5 球 | 4.10 | **4.22** | 5.12 |
| Kortrijk vs Lommel SK | 平局 + 小于 2.5 球 | 5.05 | **5.20** | 8.00 |
| Kortrijk vs Lommel SK | 客胜 Lommel SK + 小于 2.5 球 | 7.81 | **8.04** | 5.66 |
| Osnabruck vs St Pauli | 平局 + 小于 2.5 球 | 4.45 | **4.58** | 6.77 |
| Osnabruck vs St Pauli | 客胜 St Pauli + 小于 2.5 球 | 5.62 | **5.79** | 4.46 |
| Osnabruck vs St Pauli | 主胜 Osnabruck + 小于 2.5 球 | 8.24 | **8.49** | 6.57 |
| Burton vs Reading | 平局 + 小于 2.5 球 | 5.78 | **5.95** | 9.22 |
| Burton vs Reading | 主胜 Burton + 大于 2.5 球 | 6.82 | **7.02** | 7.73 |
| Burton vs Reading | 主胜 Burton + 小于 2.5 球 | 11.34 | **11.68** | 9.48 |
| Exeter vs Rochdale | 平局 + 小于 2.5 球 | 3.92 | **4.03** | 5.84 |
| Exeter vs Rochdale | 主胜 Exeter + 小于 2.5 球 | 4.61 | **4.75** | 3.49 |
| Exeter vs Rochdale | 客胜 Rochdale + 小于 2.5 球 | 8.48 | **8.73** | 7.54 |
| Parma vs Fiorentina | 客胜 Fiorentina + 小于 2.5 球 | 4.49 | **4.62** | 3.66 |
| Parma vs Fiorentina | 平局 + 小于 2.5 球 | 5.47 | **5.63** | 8.37 |
| Parma vs Fiorentina | 主胜 Parma + 大于 2.5 球 | 8.52 | **8.78** | 9.56 |
| Parma vs Fiorentina | 主胜 Parma + 小于 2.5 球 | 11.12 | **11.45** | 9.73 |
| Sudtirol vs Verona | 平局 + 小于 2.5 球 | 4.58 | **4.71** | 6.88 |
| Sudtirol vs Verona | 主胜 Sudtirol + 大于 2.5 球 | 5.98 | **6.16** | 7.27 |
| Sudtirol vs Verona | 主胜 Sudtirol + 小于 2.5 球 | 8.49 | **8.74** | 6.78 |
| Sudtirol vs Verona | 平局 + 大于 2.5 球 | 16.03 | **16.51** | 7.37 |
| Dunfermline vs Stenhousemuir | 平局 + 小于 2.5 球 | 4.91 | **5.06** | 7.87 |
| Dunfermline vs Stenhousemuir | 客胜 Stenhousemuir + 大于 2.5 球 | 11.58 | **11.92** | 13.54 |
| Dunfermline vs Stenhousemuir | 客胜 Stenhousemuir + 小于 2.5 球 | 14.44 | **14.88** | 12.23 |
| Stranraer vs Forfar | 主胜 Stranraer + 小于 2.5 球 | 4.46 | **4.59** | 3.44 |
| Stranraer vs Forfar | 平局 + 小于 2.5 球 | 5.66 | **5.83** | 9.50 |
| Stranraer vs Forfar | 客胜 Forfar + 小于 2.5 球 | 14.81 | **15.25** | 13.77 |
| Real Madrid vs Osasuna | 主胜 Real Madrid + 小于 2.5 球 | 5.13 | **5.28** | 4.04 |
| Real Madrid vs Osasuna | 平局 + 小于 2.5 球 | 11.88 | **12.24** | 27.54 |
| Real Madrid vs Osasuna | 客胜 Osasuna + 大于 2.5 球 | 24.96 | **25.71** | 22.34 |
| Real Madrid vs Osasuna | 平局 + 大于 2.5 球 | 28.17 | **29.02** | 12.00 |
| Kocaelispor vs Genclerbirligi | 平局 + 小于 2.5 球 | 4.14 | **4.27** | 6.22 |
| Kocaelispor vs Genclerbirligi | 主胜 Kocaelispor + 小于 2.5 球 | 4.43 | **4.56** | 3.45 |
| Kocaelispor vs Genclerbirligi | 客胜 Genclerbirligi + 小于 2.5 球 | 9.47 | **9.76** | 8.19 |

---
开球时间已换算成德国时间（report.kickoff_offset_hours），仍请以 Tipico 显示为准。本报告是模型输出，不保证盈利；只用亏得起的钱。