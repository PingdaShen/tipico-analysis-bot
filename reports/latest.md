# 投注建议 · 2026-12-19

覆盖 12-19 至 12-20 开赛的比赛 · 本金 €10 · 最低赔率 1.50 · 最低优势 3% · 分析了 158 场比赛

## 联赛

| # | 比赛 | 赛事 | 日期 | 选项 | 公平赔率 | **Tipico 最低赔率** | 可得赔率 | 注额 |
|---|---|---|---|---|---|---|---|---|
| 1 | Man City vs Hull | 英超 | 12-19 16:00 | 小于 2.5 球 | 2.50 | **2.57** | 2.88* | €1.00 |
| 2 | Stenhousemuir vs Inverness C | 苏冠 | 12-19 16:00 | 主胜 Stenhousemuir | 4.60 | **4.74** | 5.18* | €1.00 |
| 3 | Northampton vs Exeter | 英乙 | 12-19 13:30 | 平局 | 2.82 | **2.91** | 3.09* | €1.00 |
| 4 | Augsburg vs Paderborn | 德甲 | 12-19 15:30 | 小于 2.5 球 | 2.90 | **2.99** | 3.09* | €1.00 |
| 5 | St Mirren vs Falkirk | 苏超 | 12-19 16:00 | 客胜 Falkirk | 2.84 | **2.92** | 3.01* | €1.00 |
| 6 | Rangers vs Hearts | 苏超 | 12-20 15:30 | 客胜 Hearts | 4.43 | **4.56** | 4.87* | €1.00 |
| 7 | Atalanta vs Napoli | 意甲 | 12-20 20:45 | 小于 2.5 球 | 2.42 | **2.50** | 2.65* | €1.00 |
| 8 | Schalke 04 vs M'gladbach | 德甲 | 12-20 19:30 | 小于 2.5 球 | 2.11 | **2.17** | 2.30* | €1.00 |
| 9 | Olympiakos vs Panetolikos | 希超 | 12-20 16:00 | 小于 2.5 球 | 2.55 | **2.63** | 2.78* | €1.00 |
| 10 | La Coruna vs Real Madrid | 西甲 | 12-20 21:00 | 小于 2.5 球 | 2.97 | **3.06** | 3.23* | €1.00 |

## 投注 ID

record-bet 表单要填这个（点代码块右上角可直接复制）：

**1. Man City vs Hull — 小于 2.5 球**

```
20261219-E0-ManCity-Hull-U25
```

**2. Stenhousemuir vs Inverness C — 主胜 Stenhousemuir**

```
20261219-SC1-Stenhousemuir-InvernessC-H
```

**3. Northampton vs Exeter — 平局**

```
20261219-E3-Northampton-Exeter-D
```

**4. Augsburg vs Paderborn — 小于 2.5 球**

```
20261219-D1-Augsburg-Paderborn-U25
```

**5. St Mirren vs Falkirk — 客胜 Falkirk**

```
20261219-SC0-StMirren-Falkirk-A
```

**6. Rangers vs Hearts — 客胜 Hearts**

```
20261220-SC0-Rangers-Hearts-A
```

**7. Atalanta vs Napoli — 小于 2.5 球**

```
20261220-I1-Atalanta-Napoli-U25
```

**8. Schalke 04 vs M'gladbach — 小于 2.5 球**

```
20261220-D1-Schalke04-Mgladbach-U25
```

**9. Olympiakos vs Panetolikos — 小于 2.5 球**

```
20261220-G1-Olympiakos-Panetolikos-U25
```

**10. La Coruna vs Real Madrid — 小于 2.5 球**

```
20261220-SP1-LaCoruna-RealMadrid-U25
```

## 怎么用

1. 在 Tipico App 里找到比赛和对应选项。
2. **只有 Tipico 赔率 ≥ 最低赔率时才下注**，否则跳过这一注。
3. 下注后在 Actions 页面跑 **record-bet**，填 ID、实际赔率、注额。

<details><summary>用终端的话</summary>

```bash
python -m src.ledger add 20261219-E0-ManCity-Hull-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261219-SC1-Stenhousemuir-InvernessC-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261219-E3-Northampton-Exeter-D --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261219-D1-Augsburg-Paderborn-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261219-SC0-StMirren-Falkirk-A --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261220-SC0-Rangers-Hearts-A --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261220-I1-Atalanta-Napoli-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261220-D1-Schalke04-Mgladbach-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261220-G1-Olympiakos-Panetolikos-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261220-SP1-LaCoruna-RealMadrid-U25 --odds <Tipico赔率> --stake 1.00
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
| Augsburg vs Paderborn | 客胜 Paderborn + 大于 2.5 球 | 6.04 | **6.22** | 6.61 |
| Augsburg vs Paderborn | 主胜 Augsburg + 小于 2.5 球 | 7.08 | **7.30** | 5.33 |
| Augsburg vs Paderborn | 平局 + 小于 2.5 球 | 7.25 | **7.46** | 12.96 |
| Augsburg vs Paderborn | 客胜 Paderborn + 小于 2.5 球 | 15.36 | **15.82** | 12.60 |
| Schalke 04 vs M'gladbach | 平局 + 小于 2.5 球 | 4.94 | **5.09** | 7.85 |
| Schalke 04 vs M'gladbach | 主胜 Schalke 04 + 小于 2.5 球 | 6.64 | **6.84** | 5.35 |
| Schalke 04 vs M'gladbach | 客胜 M'gladbach + 小于 2.5 球 | 8.21 | **8.46** | 6.23 |
| Man City vs Hull | 主胜 Man City + 小于 2.5 球 | 4.73 | **4.87** | 3.76 |
| Man City vs Hull | 平局 + 小于 2.5 球 | 7.20 | **7.41** | 13.11 |
| Man City vs Hull | 客胜 Hull + 大于 2.5 球 | 10.61 | **10.93** | 11.59 |
| Man City vs Hull | 平局 + 大于 2.5 球 | 19.35 | **19.93** | 8.74 |
| Northampton vs Exeter | 平局 + 小于 2.5 球 | 2.98 | **3.07** | 4.06 |
| Northampton vs Exeter | 客胜 Exeter + 小于 2.5 球 | 6.49 | **6.68** | 5.03 |
| Olympiakos vs Panetolikos | 主胜 Olympiakos + 小于 2.5 球 | 3.80 | **3.91** | 3.05 |
| Olympiakos vs Panetolikos | 平局 + 小于 2.5 球 | 9.31 | **9.59** | 21.15 |
| Atalanta vs Napoli | 平局 + 小于 2.5 球 | 5.99 | **6.17** | 9.60 |
| Atalanta vs Napoli | 主胜 Atalanta + 小于 2.5 球 | 8.09 | **8.33** | 6.46 |
| Atalanta vs Napoli | 客胜 Napoli + 小于 2.5 球 | 8.19 | **8.43** | 6.51 |
| St Mirren vs Falkirk | 客胜 Falkirk + 大于 2.5 球 | 4.55 | **4.69** | 5.50 |
| St Mirren vs Falkirk | 平局 + 小于 2.5 球 | 5.12 | **5.28** | 7.72 |
| St Mirren vs Falkirk | 客胜 Falkirk + 小于 2.5 球 | 7.52 | **7.75** | 5.85 |
| Rangers vs Hearts | 客胜 Hearts + 大于 2.5 球 | 6.63 | **6.83** | 7.14 |
| Rangers vs Hearts | 平局 + 小于 2.5 球 | 7.34 | **7.56** | 11.98 |
| Rangers vs Hearts | 平局 + 大于 2.5 球 | 11.94 | **12.30** | 7.33 |
| Rangers vs Hearts | 客胜 Hearts + 小于 2.5 球 | 13.37 | **13.77** | 11.67 |
| Stenhousemuir vs Inverness C | 平局 + 小于 2.5 球 | 4.79 | **4.94** | 7.34 |
| Stenhousemuir vs Inverness C | 主胜 Stenhousemuir + 大于 2.5 球 | 8.07 | **8.31** | 9.63 |
| Stenhousemuir vs Inverness C | 主胜 Stenhousemuir + 小于 2.5 球 | 10.69 | **11.01** | 8.80 |
| Stenhousemuir vs Inverness C | 平局 + 大于 2.5 球 | 19.21 | **19.79** | 8.04 |
| La Coruna vs Real Madrid | 客胜 Real Madrid + 小于 2.5 球 | 5.27 | **5.43** | 4.06 |
| La Coruna vs Real Madrid | 平局 + 小于 2.5 球 | 9.00 | **9.27** | 18.16 |
| La Coruna vs Real Madrid | 主胜 La Coruna + 大于 2.5 球 | 14.29 | **14.72** | 14.23 |
| La Coruna vs Real Madrid | 主胜 La Coruna + 小于 2.5 球 | 27.80 | **28.63** | 28.01 |

---
开球时间已换算成德国时间（report.kickoff_offset_hours），仍请以 Tipico 显示为准。本报告是模型输出，不保证盈利；只用亏得起的钱。