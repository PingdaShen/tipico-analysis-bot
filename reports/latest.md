# 投注建议 · 2026-12-11

覆盖 12-11 至 12-12 开赛的比赛 · 本金 €10 · 最低赔率 1.50 · 最低优势 3% · 分析了 120 场比赛

## 联赛

| # | 比赛 | 赛事 | 日期 | 选项 | 公平赔率 | **Tipico 最低赔率** | 可得赔率 | 注额 |
|---|---|---|---|---|---|---|---|---|
| 1 | Nantes vs Annecy | 法乙 | 12-11 20:00 | 客胜 Annecy | 4.20 | **4.32** | 5.34* | €1.00 |
| 2 | Elche vs Sevilla | 西甲 | 12-11 21:00 | 主胜 Elche | 3.39 | **3.49** | 3.85* | €1.00 |
| 3 | Hamburg vs Schalke 04 | 德甲 | 12-11 20:30 | 小于 2.5 球 | 1.87 | **1.93** | 2.08* | €1.00 |
| 4 | Corum vs Amedspor | 土超 | 12-11 18:00 | 大于 2.5 球 | 1.61 | **1.65** | 1.75* | €1.00 |
| 5 | Bolton vs Wrexham | 英冠 | 12-11 21:00 | 大于 2.5 球 | 1.98 | **2.04** | 2.13* | €1.00 |
| 6 | Dunfermline vs Stenhousemuir | 苏冠 | 12-12 16:00 | 平局 | 4.13 | **4.26** | 4.69* | €1.00 |
| 7 | Kortrijk vs Lommel SK | 比甲 | 12-12 16:00 | 客胜 Lommel SK | 2.69 | **2.77** | 3.01* | €1.00 |
| 8 | Burton vs Reading | 英甲 | 12-12 13:30 | 主胜 Burton | 4.26 | **4.39** | 4.65* | €1.00 |
| 9 | Exeter vs Rochdale | 英乙 | 12-12 16:00 | 小于 2.5 球 | 1.69 | **1.75** | 1.83* | €1.00 |
| 10 | Stranraer vs Forfar | 苏乙 | 12-12 16:00 | 小于 2.5 球 | 2.13 | **2.20** | 2.29* | €1.00 |

## 投注 ID

record-bet 表单要填这个（点代码块右上角可直接复制）：

**1. Nantes vs Annecy — 客胜 Annecy**

```
20261211-F2-Nantes-Annecy-A
```

**2. Elche vs Sevilla — 主胜 Elche**

```
20261211-SP1-Elche-Sevilla-H
```

**3. Hamburg vs Schalke 04 — 小于 2.5 球**

```
20261211-D1-Hamburg-Schalke04-U25
```

**4. Corum vs Amedspor — 大于 2.5 球**

```
20261211-T1-Corum-Amedspor-O25
```

**5. Bolton vs Wrexham — 大于 2.5 球**

```
20261211-E1-Bolton-Wrexham-O25
```

**6. Dunfermline vs Stenhousemuir — 平局**

```
20261212-SC1-Dunfermline-Stenhousemuir-D
```

**7. Kortrijk vs Lommel SK — 客胜 Lommel SK**

```
20261212-B1-Kortrijk-LommelSK-A
```

**8. Burton vs Reading — 主胜 Burton**

```
20261212-E2-Burton-Reading-H
```

**9. Exeter vs Rochdale — 小于 2.5 球**

```
20261212-E3-Exeter-Rochdale-U25
```

**10. Stranraer vs Forfar — 小于 2.5 球**

```
20261212-SC3-Stranraer-Forfar-U25
```

## 怎么用

1. 在 Tipico App 里找到比赛和对应选项。
2. **只有 Tipico 赔率 ≥ 最低赔率时才下注**，否则跳过这一注。
3. 下注后在 Actions 页面跑 **record-bet**，填 ID、实际赔率、注额。

<details><summary>用终端的话</summary>

```bash
python -m src.ledger add 20261211-F2-Nantes-Annecy-A --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261211-SP1-Elche-Sevilla-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261211-D1-Hamburg-Schalke04-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261211-T1-Corum-Amedspor-O25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261211-E1-Bolton-Wrexham-O25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261212-SC1-Dunfermline-Stenhousemuir-D --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261212-B1-Kortrijk-LommelSK-A --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261212-E2-Burton-Reading-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261212-E3-Exeter-Rochdale-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261212-SC3-Stranraer-Forfar-U25 --odds <Tipico赔率> --stake 1.00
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
| Hamburg vs Schalke 04 | 平局 + 小于 2.5 球 | 4.23 | **4.35** | 6.71 |
| Hamburg vs Schalke 04 | 主胜 Hamburg + 小于 2.5 球 | 5.71 | **5.88** | 4.02 |
| Bolton vs Wrexham | 客胜 Wrexham + 大于 2.5 球 | 4.55 | **4.68** | 5.36 |
| Bolton vs Wrexham | 主胜 Bolton + 大于 2.5 球 | 4.77 | **4.91** | 5.62 |
| Bolton vs Wrexham | 平局 + 大于 2.5 球 | 13.23 | **13.63** | 7.11 |
| Burton vs Reading | 平局 + 小于 2.5 球 | 5.78 | **5.95** | 9.22 |
| Burton vs Reading | 主胜 Burton + 大于 2.5 球 | 6.82 | **7.02** | 7.73 |
| Burton vs Reading | 主胜 Burton + 小于 2.5 球 | 11.34 | **11.68** | 9.48 |
| Exeter vs Rochdale | 平局 + 小于 2.5 球 | 3.92 | **4.03** | 5.84 |
| Exeter vs Rochdale | 主胜 Exeter + 小于 2.5 球 | 4.61 | **4.75** | 3.49 |
| Exeter vs Rochdale | 客胜 Rochdale + 小于 2.5 球 | 8.48 | **8.73** | 7.54 |
| Nantes vs Annecy | 平局 + 小于 2.5 球 | 5.83 | **6.00** | 8.79 |
| Nantes vs Annecy | 客胜 Annecy + 大于 2.5 球 | 6.91 | **7.11** | 7.98 |
| Nantes vs Annecy | 客胜 Annecy + 小于 2.5 球 | 10.71 | **11.03** | 8.87 |
| Dunfermline vs Stenhousemuir | 平局 + 小于 2.5 球 | 4.91 | **5.06** | 7.87 |
| Dunfermline vs Stenhousemuir | 客胜 Stenhousemuir + 大于 2.5 球 | 11.58 | **11.92** | 13.54 |
| Dunfermline vs Stenhousemuir | 客胜 Stenhousemuir + 小于 2.5 球 | 14.44 | **14.88** | 12.23 |
| Stranraer vs Forfar | 主胜 Stranraer + 小于 2.5 球 | 4.46 | **4.59** | 3.44 |
| Stranraer vs Forfar | 平局 + 小于 2.5 球 | 5.66 | **5.83** | 9.50 |
| Stranraer vs Forfar | 客胜 Forfar + 小于 2.5 球 | 14.81 | **15.25** | 13.77 |
| Elche vs Sevilla | 主胜 Elche + 大于 2.5 球 | 5.51 | **5.68** | 6.53 |
| Elche vs Sevilla | 主胜 Elche + 小于 2.5 球 | 8.81 | **9.07** | 7.05 |
| Elche vs Sevilla | 平局 + 大于 2.5 球 | 13.94 | **14.36** | 7.32 |
| Corum vs Amedspor | 客胜 Amedspor + 大于 2.5 球 | 3.43 | **3.53** | 4.00 |
| Corum vs Amedspor | 平局 + 大于 2.5 球 | 11.28 | **11.62** | 6.42 |

---
开球时间已换算成德国时间（report.kickoff_offset_hours），仍请以 Tipico 显示为准。本报告是模型输出，不保证盈利；只用亏得起的钱。