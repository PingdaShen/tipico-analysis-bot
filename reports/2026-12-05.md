# 投注建议 · 2026-12-05

覆盖 12-05 至 12-06 开赛的比赛 · 本金 €10 · 最低赔率 1.50 · 最低优势 3% · 分析了 134 场比赛

## 联赛

| # | 比赛 | 赛事 | 日期 | 选项 | 公平赔率 | **Tipico 最低赔率** | 可得赔率 | 注额 |
|---|---|---|---|---|---|---|---|---|
| 1 | Bournemouth vs Hull | 英超 | 12-05 16:00 | 平局 | 4.47 | **4.60** | 4.92* | €1.00 |
| 2 | Peterboro vs Oxford | 英甲 | 12-05 16:00 | 客胜 Oxford | 2.16 | **2.23** | 2.30* | €1.00 |
| 3 | Napoli vs Lecce | 意甲 | 12-05 20:45 | 小于 2.5 球 | 2.22 | **2.29** | 2.36* | €1.00 |
| 4 | Morton vs Inverness C | 苏冠 | 12-05 16:00 | 主胜 Morton | 4.31 | **4.44** | 4.55* | €1.00 |
| 5 | Sabadell vs Eibar | 西乙 | 12-05 16:15 | 小于 2.5 球 | 1.54 | **1.58** | 1.62* | €1.00 |
| 6 | Schalke 04 vs Dortmund | 德甲 | 12-06 15:30 | 小于 2.5 球 | 2.15 | **2.21** | 2.37* | €1.00 |
| 7 | Heerenveen vs Cambuur | 荷甲 | 12-06 12:15 | 客胜 Cambuur | 4.57 | **4.70** | 4.83* | €1.00 |
| 8 | Kalamata vs Levadeiakos | 希超 | 12-06 14:00 | 大于 2.5 球 | 2.00 | **2.06** | 2.12* | €1.00 |
| 9 | Milan vs Parma | 意甲 | 12-06 20:45 | 小于 2.5 球 | 2.31 | **2.38** | 2.42* | €1.00 |
| 10 | Ath Bilbao vs Real Madrid | 西甲 | 12-06 16:15 | 小于 2.5 球 | 2.51 | **2.58** | 2.60* | €1.00 |

## 投注 ID

record-bet 表单要填这个（点代码块右上角可直接复制）：

**1. Bournemouth vs Hull — 平局**

```
20261205-E0-Bournemouth-Hull-D
```

**2. Peterboro vs Oxford — 客胜 Oxford**

```
20261205-E2-Peterboro-Oxford-A
```

**3. Napoli vs Lecce — 小于 2.5 球**

```
20261205-I1-Napoli-Lecce-U25
```

**4. Morton vs Inverness C — 主胜 Morton**

```
20261205-SC1-Morton-InvernessC-H
```

**5. Sabadell vs Eibar — 小于 2.5 球**

```
20261205-SP2-Sabadell-Eibar-U25
```

**6. Schalke 04 vs Dortmund — 小于 2.5 球**

```
20261206-D1-Schalke04-Dortmund-U25
```

**7. Heerenveen vs Cambuur — 客胜 Cambuur**

```
20261206-N1-Heerenveen-Cambuur-A
```

**8. Kalamata vs Levadeiakos — 大于 2.5 球**

```
20261206-G1-Kalamata-Levadeiakos-O25
```

**9. Milan vs Parma — 小于 2.5 球**

```
20261206-I1-Milan-Parma-U25
```

**10. Ath Bilbao vs Real Madrid — 小于 2.5 球**

```
20261206-SP1-AthBilbao-RealMadrid-U25
```

## 怎么用

1. 在 Tipico App 里找到比赛和对应选项。
2. **只有 Tipico 赔率 ≥ 最低赔率时才下注**，否则跳过这一注。
3. 下注后在 Actions 页面跑 **record-bet**，填 ID、实际赔率、注额。

<details><summary>用终端的话</summary>

```bash
python -m src.ledger add 20261205-E0-Bournemouth-Hull-D --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261205-E2-Peterboro-Oxford-A --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261205-I1-Napoli-Lecce-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261205-SC1-Morton-InvernessC-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261205-SP2-Sabadell-Eibar-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261206-D1-Schalke04-Dortmund-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261206-N1-Heerenveen-Cambuur-A --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261206-G1-Kalamata-Levadeiakos-O25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261206-I1-Milan-Parma-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261206-SP1-AthBilbao-RealMadrid-U25 --odds <Tipico赔率> --stake 1.00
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
| Schalke 04 vs Dortmund | 客胜 Dortmund + 小于 2.5 球 | 5.00 | **5.15** | 3.48 |
| Schalke 04 vs Dortmund | 平局 + 小于 2.5 球 | 5.31 | **5.47** | 9.61 |
| Bournemouth vs Hull | 平局 + 小于 2.5 球 | 5.84 | **6.02** | 9.63 |
| Bournemouth vs Hull | 客胜 Hull + 大于 2.5 球 | 9.30 | **9.58** | 10.56 |
| Bournemouth vs Hull | 客胜 Hull + 小于 2.5 球 | 14.50 | **14.94** | 12.22 |
| Bournemouth vs Hull | 平局 + 大于 2.5 球 | 18.98 | **19.54** | 8.33 |
| Peterboro vs Oxford | 客胜 Oxford + 大于 2.5 球 | 2.99 | **3.08** | 3.54 |
| Peterboro vs Oxford | 客胜 Oxford + 小于 2.5 球 | 7.77 | **8.01** | 5.56 |
| Kalamata vs Levadeiakos | 主胜 Kalamata + 大于 2.5 球 | 4.09 | **4.21** | 4.99 |
| Kalamata vs Levadeiakos | 客胜 Levadeiakos + 大于 2.5 球 | 5.26 | **5.41** | 6.31 |
| Kalamata vs Levadeiakos | 平局 + 大于 2.5 球 | 15.67 | **16.14** | 7.16 |
| Napoli vs Lecce | 主胜 Napoli + 小于 2.5 球 | 4.11 | **4.24** | 3.17 |
| Napoli vs Lecce | 平局 + 小于 2.5 球 | 6.59 | **6.79** | 11.86 |
| Napoli vs Lecce | 客胜 Lecce + 小于 2.5 球 | 18.00 | **18.54** | 19.93 |
| Milan vs Parma | 主胜 Milan + 小于 2.5 球 | 3.83 | **3.95** | 3.10 |
| Milan vs Parma | 平局 + 小于 2.5 球 | 7.75 | **7.98** | 14.05 |
| Milan vs Parma | 客胜 Parma + 大于 2.5 球 | 21.38 | **22.02** | 19.67 |
| Milan vs Parma | 客胜 Parma + 小于 2.5 球 | 23.31 | **24.01** | 25.76 |
| Heerenveen vs Cambuur | 客胜 Cambuur + 大于 2.5 球 | 5.85 | **6.02** | 6.22 |
| Heerenveen vs Cambuur | 平局 + 大于 2.5 球 | 10.19 | **10.50** | 6.71 |
| Heerenveen vs Cambuur | 客胜 Cambuur + 小于 2.5 球 | 20.87 | **21.50** | 17.19 |
| Morton vs Inverness C | 平局 + 小于 2.5 球 | 5.21 | **5.36** | 8.42 |
| Morton vs Inverness C | 主胜 Morton + 大于 2.5 球 | 6.94 | **7.14** | 8.12 |
| Morton vs Inverness C | 主胜 Morton + 小于 2.5 球 | 11.41 | **11.75** | 9.20 |
| Morton vs Inverness C | 平局 + 大于 2.5 球 | 16.34 | **16.83** | 7.43 |
| Ath Bilbao vs Real Madrid | 客胜 Real Madrid + 小于 2.5 球 | 5.60 | **5.77** | 4.26 |
| Ath Bilbao vs Real Madrid | 平局 + 小于 2.5 球 | 6.61 | **6.81** | 11.46 |
| Ath Bilbao vs Real Madrid | 主胜 Ath Bilbao + 小于 2.5 球 | 14.47 | **14.91** | 12.99 |
| Sabadell vs Eibar | 平局 + 小于 2.5 球 | 3.50 | **3.61** | 4.82 |
| Sabadell vs Eibar | 客胜 Eibar + 小于 2.5 球 | 5.39 | **5.55** | 4.37 |
| Sabadell vs Eibar | 主胜 Sabadell + 小于 2.5 球 | 5.59 | **5.76** | 4.68 |

---
开球时间已换算成德国时间（report.kickoff_offset_hours），仍请以 Tipico 显示为准。本报告是模型输出，不保证盈利；只用亏得起的钱。