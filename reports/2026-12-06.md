# 投注建议 · 2026-12-06

覆盖 12-06 至 12-07 开赛的比赛 · 本金 €10 · 最低赔率 1.50 · 最低优势 3% · 分析了 56 场比赛

## 联赛

| # | 比赛 | 赛事 | 日期 | 选项 | 公平赔率 | **Tipico 最低赔率** | 可得赔率 | 注额 |
|---|---|---|---|---|---|---|---|---|
| 1 | Schalke 04 vs Dortmund | 德甲 | 12-06 15:30 | 小于 2.5 球 | 2.15 | **2.21** | 2.37* | €1.00 |
| 2 | Heerenveen vs Cambuur | 荷甲 | 12-06 12:15 | 客胜 Cambuur | 4.57 | **4.70** | 4.83* | €1.00 |
| 3 | Kalamata vs Levadeiakos | 希超 | 12-06 14:00 | 大于 2.5 球 | 2.00 | **2.06** | 2.12* | €1.00 |
| 4 | Milan vs Parma | 意甲 | 12-06 20:45 | 小于 2.5 球 | 2.31 | **2.38** | 2.42* | €1.00 |
| 5 | Ath Bilbao vs Real Madrid | 西甲 | 12-06 16:15 | 小于 2.5 球 | 2.51 | **2.58** | 2.60* | €1.00 |
| 6 | Venezia vs Sassuolo | 意甲 | 12-07 18:30 | 客胜 Sassuolo | 2.89 | **2.97** | 3.16* | €1.00 |
| 7 | Fiorentina vs Cagliari | 意甲 | 12-07 20:45 | 客胜 Cagliari | 4.56 | **4.70** | 4.85* | €1.00 |
| 8 | Cordoba vs Las Palmas | 西乙 | 12-07 18:30 | 客胜 Las Palmas | 3.71 | **3.83** | 3.93* | €1.00 |

## 投注 ID

record-bet 表单要填这个（点代码块右上角可直接复制）：

**1. Schalke 04 vs Dortmund — 小于 2.5 球**

```
20261206-D1-Schalke04-Dortmund-U25
```

**2. Heerenveen vs Cambuur — 客胜 Cambuur**

```
20261206-N1-Heerenveen-Cambuur-A
```

**3. Kalamata vs Levadeiakos — 大于 2.5 球**

```
20261206-G1-Kalamata-Levadeiakos-O25
```

**4. Milan vs Parma — 小于 2.5 球**

```
20261206-I1-Milan-Parma-U25
```

**5. Ath Bilbao vs Real Madrid — 小于 2.5 球**

```
20261206-SP1-AthBilbao-RealMadrid-U25
```

**6. Venezia vs Sassuolo — 客胜 Sassuolo**

```
20261207-I1-Venezia-Sassuolo-A
```

**7. Fiorentina vs Cagliari — 客胜 Cagliari**

```
20261207-I1-Fiorentina-Cagliari-A
```

**8. Cordoba vs Las Palmas — 客胜 Las Palmas**

```
20261207-SP2-Cordoba-LasPalmas-A
```

## 怎么用

1. 在 Tipico App 里找到比赛和对应选项。
2. **只有 Tipico 赔率 ≥ 最低赔率时才下注**，否则跳过这一注。
3. 下注后在 Actions 页面跑 **record-bet**，填 ID、实际赔率、注额。

<details><summary>用终端的话</summary>

```bash
python -m src.ledger add 20261206-D1-Schalke04-Dortmund-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261206-N1-Heerenveen-Cambuur-A --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261206-G1-Kalamata-Levadeiakos-O25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261206-I1-Milan-Parma-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261206-SP1-AthBilbao-RealMadrid-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261207-I1-Venezia-Sassuolo-A --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261207-I1-Fiorentina-Cagliari-A --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261207-SP2-Cordoba-LasPalmas-A --odds <Tipico赔率> --stake 1.00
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
| Kalamata vs Levadeiakos | 主胜 Kalamata + 大于 2.5 球 | 4.09 | **4.21** | 4.99 |
| Kalamata vs Levadeiakos | 客胜 Levadeiakos + 大于 2.5 球 | 5.26 | **5.41** | 6.31 |
| Kalamata vs Levadeiakos | 平局 + 大于 2.5 球 | 15.67 | **16.14** | 7.16 |
| Milan vs Parma | 主胜 Milan + 小于 2.5 球 | 3.83 | **3.95** | 3.10 |
| Milan vs Parma | 平局 + 小于 2.5 球 | 7.75 | **7.98** | 14.05 |
| Milan vs Parma | 客胜 Parma + 大于 2.5 球 | 21.38 | **22.02** | 19.67 |
| Milan vs Parma | 客胜 Parma + 小于 2.5 球 | 23.31 | **24.01** | 25.76 |
| Venezia vs Sassuolo | 客胜 Sassuolo + 大于 2.5 球 | 4.66 | **4.80** | 5.71 |
| Venezia vs Sassuolo | 平局 + 小于 2.5 球 | 4.94 | **5.09** | 7.45 |
| Venezia vs Sassuolo | 客胜 Sassuolo + 小于 2.5 球 | 7.58 | **7.81** | 5.84 |
| Fiorentina vs Cagliari | 主胜 Fiorentina + 小于 2.5 球 | 4.87 | **5.01** | 3.90 |
| Fiorentina vs Cagliari | 平局 + 小于 2.5 球 | 5.45 | **5.62** | 8.44 |
| Fiorentina vs Cagliari | 客胜 Cagliari + 大于 2.5 球 | 7.83 | **8.07** | 8.78 |
| Fiorentina vs Cagliari | 客胜 Cagliari + 小于 2.5 球 | 10.92 | **11.25** | 9.49 |
| Heerenveen vs Cambuur | 客胜 Cambuur + 大于 2.5 球 | 5.85 | **6.02** | 6.22 |
| Heerenveen vs Cambuur | 平局 + 大于 2.5 球 | 10.19 | **10.50** | 6.71 |
| Heerenveen vs Cambuur | 客胜 Cambuur + 小于 2.5 球 | 20.87 | **21.50** | 17.19 |
| Ath Bilbao vs Real Madrid | 客胜 Real Madrid + 小于 2.5 球 | 5.60 | **5.77** | 4.26 |
| Ath Bilbao vs Real Madrid | 平局 + 小于 2.5 球 | 6.61 | **6.80** | 11.45 |
| Ath Bilbao vs Real Madrid | 主胜 Ath Bilbao + 小于 2.5 球 | 14.47 | **14.91** | 12.99 |
| Cordoba vs Las Palmas | 客胜 Las Palmas + 大于 2.5 球 | 5.39 | **5.55** | 5.98 |
| Cordoba vs Las Palmas | 平局 + 小于 2.5 球 | 6.85 | **7.05** | 11.15 |
| Cordoba vs Las Palmas | 客胜 Las Palmas + 小于 2.5 球 | 11.96 | **12.32** | 9.79 |

---
开球时间已换算成德国时间（report.kickoff_offset_hours），仍请以 Tipico 显示为准。本报告是模型输出，不保证盈利；只用亏得起的钱。