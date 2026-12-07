# 投注建议 · 2026-12-07

覆盖 12-07 至 12-08 开赛的比赛 · 本金 €10 · 最低赔率 1.50 · 最低优势 3% · 分析了 18 场比赛

## 联赛

| # | 比赛 | 赛事 | 日期 | 选项 | 公平赔率 | **Tipico 最低赔率** | 可得赔率 | 注额 |
|---|---|---|---|---|---|---|---|---|
| 1 | Venezia vs Sassuolo | 意甲 | 12-07 18:30 | 客胜 Sassuolo | 2.89 | **2.97** | 3.16* | €1.00 |
| 2 | Fiorentina vs Cagliari | 意甲 | 12-07 20:45 | 客胜 Cagliari | 4.56 | **4.70** | 4.85* | €1.00 |
| 3 | Cordoba vs Las Palmas | 西乙 | 12-07 18:30 | 客胜 Las Palmas | 3.71 | **3.83** | 3.93* | €1.00 |

## 欧战 / 国家队

赛程和赔率来自 the-odds-api，1X2 锚定 Pinnacle。
**开球前再跑一次就能取到收盘价**，所以这些注的 CLV 是算得出来的。
不过跨联赛的实力值本身比联赛模型不确定得多，请当作次要参考。

| # | 比赛 | 赛事 | 日期 | 选项 | 公平赔率 | **Tipico 最低赔率** | 可得赔率 | 注额 |
|---|---|---|---|---|---|---|---|---|
| 4 | Roma vs Sp Lisbon | 欧冠 | 12-08 21:00 | 小于 2.5 球 | 2.68 | **2.76** | 2.83* | €1.00 |
| 5 | Aston Villa vs Paris SG | 欧冠 | 12-08 21:00 | 主胜 Aston Villa | 3.42 | **3.53** | 3.59* | €1.00 |
| 6 | Napoli vs Club Brugge | 欧冠 | 12-08 21:00 | 小于 2.5 球 | 2.77 | **2.86** | 2.90* | €1.00 |
| 7 | Man United vs RB Leipzig | 欧冠 | 12-08 21:00 | 小于 2.5 球 | 3.30 | **3.40** | 3.46* | €1.00 |
| 8 | Barcelona vs Man City | 欧冠 | 12-08 21:00 | 客胜 Man City | 3.07 | **3.17** | 3.20* | €1.00 |

## 投注 ID

record-bet 和 record-close 表单要填这个（点代码块右上角可直接复制）：

**1. Venezia vs Sassuolo — 客胜 Sassuolo**

```
20261207-I1-Venezia-Sassuolo-A
```

**2. Fiorentina vs Cagliari — 客胜 Cagliari**

```
20261207-I1-Fiorentina-Cagliari-A
```

**3. Cordoba vs Las Palmas — 客胜 Las Palmas**

```
20261207-SP2-Cordoba-LasPalmas-A
```

**4. Roma vs Sp Lisbon — 小于 2.5 球**

```
20261208-CL-Roma-SpLisbon-U25
```

**5. Aston Villa vs Paris SG — 主胜 Aston Villa**

```
20261208-CL-AstonVilla-ParisSG-H
```

**6. Napoli vs Club Brugge — 小于 2.5 球**

```
20261208-CL-Napoli-ClubBrugge-U25
```

**7. Man United vs RB Leipzig — 小于 2.5 球**

```
20261208-CL-ManUnited-RBLeipzig-U25
```

**8. Barcelona vs Man City — 客胜 Man City**

```
20261208-CL-Barcelona-ManCity-A
```

## 怎么用

1. 在 Tipico App 里找到比赛和对应选项。
2. **只有 Tipico 赔率 ≥ 最低赔率时才下注**，否则跳过这一注。
3. 下注后在 Actions 页面跑 **record-bet**，填 ID、实际赔率、注额。
4. 收盘赔率不用管：`record-close-auto` 每半小时跑一次，开球前 45 分钟内会自动抓 Pinnacle 的价格；联赛的收盘价随赛果自动取。

<details><summary>用终端的话</summary>

```bash
python -m src.ledger add 20261207-I1-Venezia-Sassuolo-A --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261207-I1-Fiorentina-Cagliari-A --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261207-SP2-Cordoba-LasPalmas-A --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261208-CL-Roma-SpLisbon-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261208-CL-AstonVilla-ParisSG-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261208-CL-Napoli-ClubBrugge-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261208-CL-ManUnited-RBLeipzig-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261208-CL-Barcelona-ManCity-A --odds <Tipico赔率> --stake 1.00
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
| Venezia vs Sassuolo | 客胜 Sassuolo + 大于 2.5 球 | 4.66 | **4.80** | 5.71 |
| Venezia vs Sassuolo | 平局 + 小于 2.5 球 | 4.94 | **5.09** | 7.45 |
| Venezia vs Sassuolo | 客胜 Sassuolo + 小于 2.5 球 | 7.58 | **7.81** | 5.84 |
| Fiorentina vs Cagliari | 主胜 Fiorentina + 小于 2.5 球 | 4.87 | **5.01** | 3.90 |
| Fiorentina vs Cagliari | 平局 + 小于 2.5 球 | 5.45 | **5.62** | 8.44 |
| Fiorentina vs Cagliari | 客胜 Cagliari + 大于 2.5 球 | 7.83 | **8.07** | 8.78 |
| Fiorentina vs Cagliari | 客胜 Cagliari + 小于 2.5 球 | 10.92 | **11.25** | 9.49 |
| Cordoba vs Las Palmas | 客胜 Las Palmas + 大于 2.5 球 | 5.39 | **5.55** | 5.98 |
| Cordoba vs Las Palmas | 平局 + 小于 2.5 球 | 6.85 | **7.05** | 11.15 |
| Cordoba vs Las Palmas | 客胜 Las Palmas + 小于 2.5 球 | 11.96 | **12.32** | 9.79 |
| Roma vs Sp Lisbon | 客胜 Sp Lisbon + 大于 2.5 球 | 7.06 | **7.27** | 7.79 |
| Roma vs Sp Lisbon | 平局 + 小于 2.5 球 | 7.26 | **7.48** | 12.56 |
| Roma vs Sp Lisbon | 客胜 Sp Lisbon + 小于 2.5 球 | 15.78 | **16.26** | 13.06 |
| Aston Villa vs Paris SG | 主胜 Aston Villa + 大于 2.5 球 | 4.81 | **4.95** | 5.36 |
| Aston Villa vs Paris SG | 平局 + 小于 2.5 球 | 6.76 | **6.96** | 11.49 |
| Aston Villa vs Paris SG | 客胜 Paris SG + 小于 2.5 球 | 7.72 | **7.95** | 5.92 |
| Aston Villa vs Paris SG | 主胜 Aston Villa + 小于 2.5 球 | 11.91 | **12.27** | 9.47 |
| Barcelona vs Man City | 客胜 Man City + 大于 2.5 球 | 3.86 | **3.97** | 4.21 |
| Barcelona vs Man City | 平局 + 小于 2.5 球 | 9.02 | **9.29** | 16.69 |
| Barcelona vs Man City | 客胜 Man City + 小于 2.5 球 | 15.12 | **15.57** | 11.37 |
| Napoli vs Club Brugge | 平局 + 小于 2.5 球 | 6.87 | **7.08** | 12.06 |
| Napoli vs Club Brugge | 主胜 Napoli + 小于 2.5 球 | 7.12 | **7.33** | 5.26 |
| Napoli vs Club Brugge | 客胜 Club Brugge + 小于 2.5 球 | 13.40 | **13.80** | 11.41 |
| Man United vs RB Leipzig | 平局 + 小于 2.5 球 | 7.96 | **8.20** | 14.45 |
| Man United vs RB Leipzig | 主胜 Man United + 小于 2.5 球 | 9.22 | **9.49** | 6.75 |
| Man United vs RB Leipzig | 客胜 RB Leipzig + 小于 2.5 球 | 14.50 | **14.94** | 11.67 |

## 备注
- 从 the-odds-api 取到 9 场带赔率的赛程（1X2 锚定 Pinnacle）。
- 其中 9 场的大小球 2.5 锚定的是软庄——Pinnacle 只挂主盘，欧战常常不是 2.5。
- the-odds-api 免费额度还剩 496 次（每月 500）。
- 欧战：已合并 13 场手录赛果（数据源已经收录的重复行自动忽略）。
- Bayern Munich vs Slavia Praha：球队比赛数不够（门槛 min_team_matches），跳过

---
开球时间已换算成德国时间（report.kickoff_offset_hours），仍请以 Tipico 显示为准。本报告是模型输出，不保证盈利；只用亏得起的钱。