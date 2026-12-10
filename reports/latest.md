# 投注建议 · 2026-12-10

覆盖 12-10 至 12-11 开赛的比赛 · 本金 €10 · 最低赔率 1.50 · 最低优势 3% · 分析了 9 场比赛

## 欧战 / 国家队

赛程和赔率来自 the-odds-api，1X2 锚定 Pinnacle。
**开球前再跑一次就能取到收盘价**，所以这些注的 CLV 是算得出来的。
不过跨联赛的实力值本身比联赛模型不确定得多，请当作次要参考。

| # | 比赛 | 赛事 | 日期 | 选项 | 公平赔率 | **Tipico 最低赔率** | 可得赔率 | 注额 |
|---|---|---|---|---|---|---|---|---|
| 1 | St Truiden vs Ajax | 欧协联 | 12-10 21:00 | 平局 | 4.37 | **4.50** | 27.73* | €1.00 |
| 2 | Bournemouth vs Viktoria Plzeň | 欧联 | 12-10 21:00 | 主胜 Bournemouth | 3.75 | **3.87** | 16.84* | €1.00 |
| 3 | Hearts vs Borac Banja Luka | 欧协联 | 12-10 21:00 | 主胜 Hearts | 2.42 | **2.50** | 4.54* | €1.00 |
| 4 | Brighton vs Monaco | 欧协联 | 12-10 21:00 | 主胜 Brighton | 2.48 | **2.56** | 3.71* | €1.00 |
| 5 | Aarhus vs Twente | 欧协联 | 12-10 21:00 | 平局 | 4.07 | **4.19** | 4.95* | €1.00 |

## 投注 ID

record-bet 和 record-close 表单要填这个（点代码块右上角可直接复制）：

**1. St Truiden vs Ajax — 平局**

```
20261210-UECL-StTruiden-Ajax-D
```

**2. Bournemouth vs Viktoria Plzeň — 主胜 Bournemouth**

```
20261210-EL-Bournemouth-ViktoriaPlze-H
```

**3. Hearts vs Borac Banja Luka — 主胜 Hearts**

```
20261210-UECL-Hearts-BoracBanjaLuka-H
```

**4. Brighton vs Monaco — 主胜 Brighton**

```
20261210-UECL-Brighton-Monaco-H
```

**5. Aarhus vs Twente — 平局**

```
20261210-UECL-Aarhus-Twente-D
```

## 怎么用

1. 在 Tipico App 里找到比赛和对应选项。
2. **只有 Tipico 赔率 ≥ 最低赔率时才下注**，否则跳过这一注。
3. 下注后在 Actions 页面跑 **record-bet**，填 ID、实际赔率、注额。
4. 收盘赔率不用管：`record-close-auto` 每半小时跑一次，开球前 45 分钟内会自动抓 Pinnacle 的价格；联赛的收盘价随赛果自动取。

<details><summary>用终端的话</summary>

```bash
python -m src.ledger add 20261210-UECL-StTruiden-Ajax-D --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261210-EL-Bournemouth-ViktoriaPlze-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261210-UECL-Hearts-BoracBanjaLuka-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261210-UECL-Brighton-Monaco-H --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261210-UECL-Aarhus-Twente-D --odds <Tipico赔率> --stake 1.00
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
| St Truiden vs Ajax | 客胜 Ajax + 小于 2.5 球 | 10.05 | **10.35** | 8.39 |
| St Truiden vs Ajax | 客胜 Ajax + 大于 2.5 球 | 10.16 | **10.46** | 12.69 |
| St Truiden vs Ajax | 平局 + 大于 2.5 球 | 24.42 | **25.16** | 10.97 |

## 备注
- 从 the-odds-api 取到 17 场带赔率的赛程（1X2 锚定 Pinnacle）。
- 其中 2 场的大小球 2.5 锚定的是软庄——Pinnacle 只挂主盘，欧战常常不是 2.5。
- the-odds-api 免费额度还剩 478 次（每月 500）。
- 欧战：已合并 13 场手录赛果（数据源已经收录的重复行自动忽略）。
- Benfica vs OFI Crete：球队比赛数不够（门槛 min_team_matches），跳过
- 手填赛程里的球队「Ferencváros TC」模型不认识，可能是「Ferencvárosi TC」，这场跳过。
- 手填赛程里的球队「PFC Levski Sofia」模型不认识，可能是「Levski Sofia」，这场跳过。
- 手填赛程里的球队「Torreense」模型不认识，可能是「Moreirense、Odense、Horsens」，这场跳过。
- 手填赛程里的球队「Sparta Prague」模型不认识，可能是「AC Sparta Praha、Spartak Trnava、Slavia Prag」，这场跳过。
- Milan vs Sunderland：球队比赛数不够（门槛 min_team_matches），跳过
- Hajduk Split vs Nordsjaelland：球队比赛数不够（门槛 min_team_matches），跳过
- 手填赛程里的球队「KF Egnatia」模型不认识，可能是「KF Tiranë、Fiorentina」，这场跳过。
- Mjallby vs Pafos FC：球队比赛数不够（门槛 min_team_matches），跳过

---
开球时间已换算成德国时间（report.kickoff_offset_hours），仍请以 Tipico 显示为准。本报告是模型输出，不保证盈利；只用亏得起的钱。