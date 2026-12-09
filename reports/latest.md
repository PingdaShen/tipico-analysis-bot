# 投注建议 · 2026-12-09

覆盖 12-09 至 12-10 开赛的比赛 · 本金 €10 · 最低赔率 1.50 · 最低优势 3% · 分析了 45 场比赛

## 联赛

| # | 比赛 | 赛事 | 日期 | 选项 | 公平赔率 | **Tipico 最低赔率** | 可得赔率 | 注额 |
|---|---|---|---|---|---|---|---|---|
| 1 | Castellon vs Eibar | 西乙 | 12-09 21:00 | 小于 2.5 球 | 2.08 | **2.15** | 2.17* | €1.00 |
| 2 | Leicester vs Sheffield Weds | 英甲 | 12-10 21:00 | 客胜 Sheffield Weds | 3.80 | **3.92** | 4.23* | €1.00 |

## 欧战 / 国家队

赛程和赔率来自 the-odds-api，1X2 锚定 Pinnacle。
**开球前再跑一次就能取到收盘价**，所以这些注的 CLV 是算得出来的。
不过跨联赛的实力值本身比联赛模型不确定得多，请当作次要参考。

| # | 比赛 | 赛事 | 日期 | 选项 | 公平赔率 | **Tipico 最低赔率** | 可得赔率 | 注额 |
|---|---|---|---|---|---|---|---|---|
| 3 | Betis vs Como | 欧冠 | 12-09 18:45 | 主胜 Betis | 3.75 | **3.86** | 19.41* | €1.00 |
| 4 | PSV Eindhoven vs Ath Madrid | 欧冠 | 12-09 21:00 | 主胜 PSV Eindhoven | 3.58 | **3.68** | 3.76* | €1.00 |
| 5 | Arsenal vs Real Madrid | 欧冠 | 12-09 21:00 | 主胜 Arsenal | 2.14 | **2.20** | 2.24* | €1.00 |
| 6 | Thun vs Gent | 欧协联 | 12-10 21:00 | 主胜 Thun | 3.33 | **3.43** | 3.63* | €1.00 |
| 7 | Hearts vs Borac Banja Luka | 欧协联 | 12-10 21:00 | 小于 2.5 球 | 2.33 | **2.40** | 2.52* | €1.00 |
| 8 | Brann vs Sp Braga | 欧协联 | 12-10 18:45 | 主胜 Brann | 3.82 | **3.93** | 4.05* | €1.00 |
| 9 | Bournemouth vs Viktoria Plzeň | 欧联 | 12-10 21:00 | 小于 2.5 球 | 2.91 | **3.00** | 3.06* | €1.00 |

## 投注 ID

record-bet 和 record-close 表单要填这个（点代码块右上角可直接复制）：

**1. Betis vs Como — 主胜 Betis**

```
20261209-CL-Betis-Como-H
```

**2. PSV Eindhoven vs Ath Madrid — 主胜 PSV Eindhoven**

```
20261209-CL-PSVEindhoven-AthMadrid-H
```

**3. Arsenal vs Real Madrid — 主胜 Arsenal**

```
20261209-CL-Arsenal-RealMadrid-H
```

**4. Castellon vs Eibar — 小于 2.5 球**

```
20261209-SP2-Castellon-Eibar-U25
```

**5. Leicester vs Sheffield Weds — 客胜 Sheffield Weds**

```
20261210-E2-Leicester-SheffieldWeds-A
```

**6. Thun vs Gent — 主胜 Thun**

```
20261210-UECL-Thun-Gent-H
```

**7. Hearts vs Borac Banja Luka — 小于 2.5 球**

```
20261210-UECL-Hearts-BoracBanjaLuka-U25
```

**8. Brann vs Sp Braga — 主胜 Brann**

```
20261210-UECL-Brann-SpBraga-H
```

**9. Bournemouth vs Viktoria Plzeň — 小于 2.5 球**

```
20261210-EL-Bournemouth-ViktoriaPlze-U25
```

## 怎么用

1. 在 Tipico App 里找到比赛和对应选项。
2. **只有 Tipico 赔率 ≥ 最低赔率时才下注**，否则跳过这一注。
3. 下注后在 Actions 页面跑 **record-bet**，填 ID、实际赔率、注额。
4. 收盘赔率不用管：`record-close-auto` 每半小时跑一次，开球前 45 分钟内会自动抓 Pinnacle 的价格；联赛的收盘价随赛果自动取。

<details><summary>用终端的话</summary>

```bash
python -m src.ledger add 20261209-CL-Betis-Como-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261209-CL-PSVEindhoven-AthMadrid-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261209-CL-Arsenal-RealMadrid-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261209-SP2-Castellon-Eibar-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261210-E2-Leicester-SheffieldWeds-A --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261210-UECL-Thun-Gent-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261210-UECL-Hearts-BoracBanjaLuka-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261210-UECL-Brann-SpBraga-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261210-EL-Bournemouth-ViktoriaPlze-U25 --odds <Tipico赔率> --stake 1.00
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
| Leicester vs Sheffield Weds | 客胜 Sheffield Weds + 大于 2.5 球 | 5.59 | **5.76** | 6.34 |
| Leicester vs Sheffield Weds | 平局 + 小于 2.5 球 | 6.35 | **6.54** | 10.53 |
| Leicester vs Sheffield Weds | 客胜 Sheffield Weds + 小于 2.5 球 | 11.89 | **12.25** | 9.49 |
| Castellon vs Eibar | 主胜 Castellon + 小于 2.5 球 | 4.74 | **4.88** | 3.74 |
| Castellon vs Eibar | 平局 + 小于 2.5 球 | 5.52 | **5.68** | 8.72 |
| Castellon vs Eibar | 客胜 Eibar + 小于 2.5 球 | 11.45 | **11.80** | 10.25 |
| Arsenal vs Real Madrid | 主胜 Arsenal + 大于 2.5 球 | 3.20 | **3.29** | 3.83 |
| Arsenal vs Real Madrid | 平局 + 小于 2.5 球 | 5.66 | **5.83** | 9.19 |
| Arsenal vs Real Madrid | 主胜 Arsenal + 小于 2.5 球 | 6.46 | **6.65** | 4.84 |
| PSV Eindhoven vs Ath Madrid | 主胜 PSV Eindhoven + 大于 2.5 球 | 4.98 | **5.13** | 5.57 |
| PSV Eindhoven vs Ath Madrid | 平局 + 大于 2.5 球 | 10.14 | **10.44** | 6.29 |
| PSV Eindhoven vs Ath Madrid | 主胜 PSV Eindhoven + 小于 2.5 球 | 12.71 | **13.09** | 10.00 |
| Bournemouth vs Viktoria Plzeň | 主胜 Bournemouth + 小于 2.5 球 | 5.02 | **5.17** | 3.86 |
| Bournemouth vs Viktoria Plzeň | 平局 + 小于 2.5 球 | 9.22 | **9.49** | 19.12 |
| Bournemouth vs Viktoria Plzeň | 客胜 Viktoria Plzeň + 小于 2.5 球 | 28.03 | **28.87** | 31.49 |
| Brann vs Sp Braga | 主胜 Brann + 大于 2.5 球 | 5.86 | **6.04** | 6.63 |
| Brann vs Sp Braga | 主胜 Brann + 小于 2.5 球 | 10.95 | **11.28** | 9.00 |
| Brann vs Sp Braga | 平局 + 大于 2.5 球 | 12.69 | **13.07** | 7.05 |
| Thun vs Gent | 主胜 Thun + 大于 2.5 球 | 4.93 | **5.07** | 5.57 |
| Thun vs Gent | 平局 + 大于 2.5 球 | 11.94 | **12.30** | 6.97 |
| Hearts vs Borac Banja Luka | 主胜 Hearts + 小于 2.5 球 | 4.84 | **4.98** | 3.66 |
| Hearts vs Borac Banja Luka | 平局 + 小于 2.5 球 | 6.18 | **6.37** | 10.85 |
| Hearts vs Borac Banja Luka | 客胜 Borac Banja Luka + 小于 2.5 球 | 16.41 | **16.90** | 15.72 |

## 备注
- 从 the-odds-api 取到 44 场带赔率的赛程（1X2 锚定 Pinnacle）。
- 其中 39 场的大小球 2.5 锚定的是软庄——Pinnacle 只挂主盘，欧战常常不是 2.5。
- the-odds-api 免费额度还剩 484 次（每月 500）。
- 欧战：已合并 13 场手录赛果（数据源已经收录的重复行自动忽略）。
- 手填赛程里的球队「Omonoia FC」模型不认识，可能是「Monza、Concordia、FK Mornar」，这场跳过。
- Rennes vs Dinamo Zagreb：球队比赛数不够（门槛 min_team_matches），跳过
- FC Ararat-Armenia vs Nijmegen：球队比赛数不够（门槛 min_team_matches），跳过
- Hapoel Be'er Sheva vs Juventus：球队比赛数不够（门槛 min_team_matches），跳过
- 手填赛程里的球队「Ferencváros TC」模型不认识，可能是「Ferencvárosi TC」，这场跳过。
- 手填赛程里的球队「PFC Levski Sofia」模型不认识，可能是「Levski Sofia」，这场跳过。
- 手填赛程里的球队「Torreense」模型不认识，可能是「Moreirense、Odense、Horsens」，这场跳过。
- 手填赛程里的球队「Sparta Prague」模型不认识，可能是「AC Sparta Praha、Spartak Trnava、Slavia Prag」，这场跳过。
- Riga FC vs Atalanta：球队比赛数不够（门槛 min_team_matches），跳过
- 手填赛程里的球队「Red Star Belgrade」模型不认识，可能是「Red Star」，这场跳过。
- 手填赛程里的球队「FK Jablonec」模型不认识，可能是「Boulogne」，这场跳过。
- Getafe vs Inter Club d'Escaldes：球队比赛数不够（门槛 min_team_matches），跳过
- 手填赛程里的球队「PFC CSKA Sofia」模型不认识，可能是「CSKA 1948 Sofia、Levski Sofia」，这场跳过。
- Hajduk Split vs Nordsjaelland：球队比赛数不够（门槛 min_team_matches），跳过
- 手填赛程里的球队「KF Egnatia」模型不认识，可能是「KF Tiranë、Fiorentina」，这场跳过。
- Mjallby vs Pafos FC：球队比赛数不够（门槛 min_team_matches），跳过

---
开球时间已换算成德国时间（report.kickoff_offset_hours），仍请以 Tipico 显示为准。本报告是模型输出，不保证盈利；只用亏得起的钱。