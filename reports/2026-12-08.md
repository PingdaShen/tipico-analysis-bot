# 投注建议 · 2026-12-08

覆盖 12-08 至 12-09 开赛的比赛 · 本金 €10 · 最低赔率 1.50 · 最低优势 3% · 分析了 53 场比赛

## 联赛

| # | 比赛 | 赛事 | 日期 | 选项 | 公平赔率 | **Tipico 最低赔率** | 可得赔率 | 注额 |
|---|---|---|---|---|---|---|---|---|
| 1 | Solihull vs Worthing | 英格兰国家联赛 | 12-08 20:45 | 客胜 Worthing | 2.55 | **2.62** | 2.64* | €1.00 |
| 2 | Castellon vs Eibar | 西乙 | 12-09 21:00 | 小于 2.5 球 | 2.08 | **2.15** | 2.17* | €1.00 |

## 欧战 / 国家队

赛程和赔率来自 the-odds-api，1X2 锚定 Pinnacle。
**开球前再跑一次就能取到收盘价**，所以这些注的 CLV 是算得出来的。
不过跨联赛的实力值本身比联赛模型不确定得多，请当作次要参考。

| # | 比赛 | 赛事 | 日期 | 选项 | 公平赔率 | **Tipico 最低赔率** | 可得赔率 | 注额 |
|---|---|---|---|---|---|---|---|---|
| 3 | Roma vs Sp Lisbon | 欧冠 | 12-08 21:00 | 客胜 Sp Lisbon | 4.56 | **4.69** | 5.46* | €1.00 |
| 4 | Napoli vs Club Brugge | 欧冠 | 12-08 21:00 | 小于 2.5 球 | 3.06 | **3.15** | 3.42* | €1.00 |
| 5 | Man United vs RB Leipzig | 欧冠 | 12-08 21:00 | 小于 2.5 球 | 3.48 | **3.58** | 3.71* | €1.00 |
| 6 | Barcelona vs Man City | 欧冠 | 12-08 21:00 | 客胜 Man City | 3.03 | **3.12** | 3.19* | €1.00 |
| 7 | Betis vs Como | 欧冠 | 12-09 18:45 | 主胜 Betis | 2.42 | **2.49** | 2.57* | €1.00 |
| 8 | Liverpool vs Porto | 欧冠 | 12-09 21:00 | 小于 2.5 球 | 2.53 | **2.61** | 2.65* | €1.00 |
| 9 | Stuttgart vs Lille | 欧冠 | 12-09 21:00 | 客胜 Lille | 3.53 | **3.64** | 3.67* | €1.00 |

## 投注 ID

record-bet 和 record-close 表单要填这个（点代码块右上角可直接复制）：

**1. Roma vs Sp Lisbon — 客胜 Sp Lisbon**

```
20261208-CL-Roma-SpLisbon-A
```

**2. Napoli vs Club Brugge — 小于 2.5 球**

```
20261208-CL-Napoli-ClubBrugge-U25
```

**3. Man United vs RB Leipzig — 小于 2.5 球**

```
20261208-CL-ManUnited-RBLeipzig-U25
```

**4. Barcelona vs Man City — 客胜 Man City**

```
20261208-CL-Barcelona-ManCity-A
```

**5. Solihull vs Worthing — 客胜 Worthing**

```
20261208-EC-Solihull-Worthing-A
```

**6. Betis vs Como — 主胜 Betis**

```
20261209-CL-Betis-Como-H
```

**7. Liverpool vs Porto — 小于 2.5 球**

```
20261209-CL-Liverpool-Porto-U25
```

**8. Castellon vs Eibar — 小于 2.5 球**

```
20261209-SP2-Castellon-Eibar-U25
```

**9. Stuttgart vs Lille — 客胜 Lille**

```
20261209-CL-Stuttgart-Lille-A
```

## 怎么用

1. 在 Tipico App 里找到比赛和对应选项。
2. **只有 Tipico 赔率 ≥ 最低赔率时才下注**，否则跳过这一注。
3. 下注后在 Actions 页面跑 **record-bet**，填 ID、实际赔率、注额。
4. 收盘赔率不用管：`record-close-auto` 每半小时跑一次，开球前 45 分钟内会自动抓 Pinnacle 的价格；联赛的收盘价随赛果自动取。

<details><summary>用终端的话</summary>

```bash
python -m src.ledger add 20261208-CL-Roma-SpLisbon-A --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261208-CL-Napoli-ClubBrugge-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261208-CL-ManUnited-RBLeipzig-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261208-CL-Barcelona-ManCity-A --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261208-EC-Solihull-Worthing-A --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261209-CL-Betis-Como-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261209-CL-Liverpool-Porto-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261209-SP2-Castellon-Eibar-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261209-CL-Stuttgart-Lille-A --odds <Tipico赔率> --stake 1.00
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
| Solihull vs Worthing | 客胜 Worthing + 大于 2.5 球 | 3.43 | **3.53** | 3.88 |
| Solihull vs Worthing | 平局 + 大于 2.5 球 | 9.84 | **10.13** | 6.43 |
| Solihull vs Worthing | 客胜 Worthing + 小于 2.5 球 | 9.90 | **10.20** | 7.41 |
| Castellon vs Eibar | 主胜 Castellon + 小于 2.5 球 | 4.74 | **4.88** | 3.74 |
| Castellon vs Eibar | 平局 + 小于 2.5 球 | 5.52 | **5.68** | 8.72 |
| Castellon vs Eibar | 客胜 Eibar + 小于 2.5 球 | 11.45 | **11.80** | 10.25 |
| Roma vs Sp Lisbon | 客胜 Sp Lisbon + 大于 2.5 球 | 6.42 | **6.62** | 7.10 |
| Roma vs Sp Lisbon | 主胜 Roma + 小于 2.5 球 | 6.45 | **6.64** | 5.00 |
| Roma vs Sp Lisbon | 平局 + 小于 2.5 球 | 7.20 | **7.41** | 12.59 |
| Roma vs Sp Lisbon | 客胜 Sp Lisbon + 小于 2.5 球 | 15.69 | **16.16** | 12.74 |
| Barcelona vs Man City | 客胜 Man City + 大于 2.5 球 | 3.88 | **4.00** | 4.27 |
| Barcelona vs Man City | 平局 + 小于 2.5 球 | 8.36 | **8.61** | 15.13 |
| Barcelona vs Man City | 客胜 Man City + 小于 2.5 球 | 13.85 | **14.27** | 10.47 |
| Napoli vs Club Brugge | 平局 + 小于 2.5 球 | 7.23 | **7.44** | 13.07 |
| Napoli vs Club Brugge | 主胜 Napoli + 小于 2.5 球 | 8.40 | **8.65** | 6.01 |
| Napoli vs Club Brugge | 客胜 Club Brugge + 小于 2.5 球 | 14.44 | **14.87** | 11.94 |
| Man United vs RB Leipzig | 平局 + 小于 2.5 球 | 8.16 | **8.40** | 14.99 |
| Man United vs RB Leipzig | 主胜 Man United + 小于 2.5 球 | 10.16 | **10.47** | 7.29 |
| Man United vs RB Leipzig | 客胜 RB Leipzig + 小于 2.5 球 | 15.03 | **15.48** | 11.96 |
| Betis vs Como | 主胜 Betis + 大于 2.5 球 | 3.48 | **3.59** | 4.11 |
| Betis vs Como | 平局 + 小于 2.5 球 | 5.90 | **6.08** | 9.74 |
| Betis vs Como | 主胜 Betis + 小于 2.5 球 | 7.96 | **8.20** | 5.90 |
| Stuttgart vs Lille | 客胜 Lille + 大于 2.5 球 | 5.19 | **5.35** | 5.87 |
| Stuttgart vs Lille | 平局 + 小于 2.5 球 | 6.16 | **6.34** | 10.23 |
| Stuttgart vs Lille | 主胜 Stuttgart + 小于 2.5 球 | 6.87 | **7.08** | 5.32 |
| Stuttgart vs Lille | 客胜 Lille + 小于 2.5 球 | 11.06 | **11.39** | 8.87 |
| Liverpool vs Porto | 主胜 Liverpool + 小于 2.5 球 | 5.33 | **5.49** | 4.06 |
| Liverpool vs Porto | 平局 + 小于 2.5 球 | 6.82 | **7.03** | 12.04 |
| Liverpool vs Porto | 客胜 Porto + 大于 2.5 球 | 9.51 | **9.80** | 9.98 |
| Liverpool vs Porto | 客胜 Porto + 小于 2.5 球 | 16.57 | **17.07** | 15.32 |

## 备注
- 从 the-odds-api 取到 18 场带赔率的赛程（1X2 锚定 Pinnacle）。
- 其中 18 场的大小球 2.5 锚定的是软庄——Pinnacle 只挂主盘，欧战常常不是 2.5。
- the-odds-api 免费额度还剩 490 次（每月 500）。
- 欧战：已合并 13 场手录赛果（数据源已经收录的重复行自动忽略）。
- Bayern Munich vs Slavia Praha：球队比赛数不够（门槛 min_team_matches），跳过
- ŠK Slovan Bratislava vs Shakhtar Donetsk：球队比赛数不够（门槛 min_team_matches），跳过

---
开球时间已换算成德国时间（report.kickoff_offset_hours），仍请以 Tipico 显示为准。本报告是模型输出，不保证盈利；只用亏得起的钱。