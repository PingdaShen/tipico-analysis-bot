# 投注建议 · 2026-12-16

覆盖 12-16 至 12-17 开赛的比赛 · 本金 €10 · 最低赔率 1.50 · 最低优势 3% · 分析了 11 场比赛

## 欧战 / 国家队

赛程和赔率来自 the-odds-api，1X2 锚定 Pinnacle。
**开球前再跑一次就能取到收盘价**，所以这些注的 CLV 是算得出来的。
不过跨联赛的实力值本身比联赛模型不确定得多，请当作次要参考。

| # | 比赛 | 赛事 | 日期 | 选项 | 公平赔率 | **Tipico 最低赔率** | 可得赔率 | 注额 |
|---|---|---|---|---|---|---|---|---|
| 1 | Twente vs FK Kairat | 欧协联 | 12-17 21:00 | 小于 2.5 球 | 2.70 | **2.78** | 3.25* | €1.00 |
| 2 | Nordsjaelland vs KuPS | 欧协联 | 12-17 21:00 | 小于 2.5 球 | 2.87 | **2.95** | 3.38* | €1.00 |
| 3 | Atalanta vs Mjallby | 欧协联 | 12-17 21:00 | 小于 2.5 球 | 2.93 | **3.02** | 3.21* | €1.00 |
| 4 | Ajax vs Getafe | 欧协联 | 12-17 21:00 | 小于 2.5 球 | 2.20 | **2.27** | 2.39* | €1.00 |
| 5 | Gent vs Brann | 欧协联 | 12-17 21:00 | 客胜 Brann | 4.24 | **4.37** | 4.56* | €1.00 |

## 投注 ID

record-bet 和 record-close 表单要填这个（点代码块右上角可直接复制）：

**1. Twente vs FK Kairat — 小于 2.5 球**

```
20261217-UECL-Twente-FKKairat-U25
```

**2. Nordsjaelland vs KuPS — 小于 2.5 球**

```
20261217-UECL-Nordsjaelland-KuPS-U25
```

**3. Atalanta vs Mjallby — 小于 2.5 球**

```
20261217-UECL-Atalanta-Mjallby-U25
```

**4. Ajax vs Getafe — 小于 2.5 球**

```
20261217-UECL-Ajax-Getafe-U25
```

**5. Gent vs Brann — 客胜 Brann**

```
20261217-UECL-Gent-Brann-A
```

## 怎么用

1. 在 Tipico App 里找到比赛和对应选项。
2. **只有 Tipico 赔率 ≥ 最低赔率时才下注**，否则跳过这一注。
3. 下注后在 Actions 页面跑 **record-bet**，填 ID、实际赔率、注额。
4. 收盘赔率不用管：`record-close-auto` 每半小时跑一次，开球前 45 分钟内会自动抓 Pinnacle 的价格；联赛的收盘价随赛果自动取。

<details><summary>用终端的话</summary>

```bash
python -m src.ledger add 20261217-UECL-Twente-FKKairat-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261217-UECL-Nordsjaelland-KuPS-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261217-UECL-Atalanta-Mjallby-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261217-UECL-Ajax-Getafe-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261217-UECL-Gent-Brann-A --odds <Tipico赔率> --stake 1.00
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
| Ajax vs Getafe | 主胜 Ajax + 小于 2.5 球 | 4.68 | **4.82** | 3.65 |
| Ajax vs Getafe | 平局 + 小于 2.5 球 | 5.85 | **6.02** | 9.73 |
| Ajax vs Getafe | 客胜 Getafe + 大于 2.5 球 | 9.90 | **10.20** | 10.78 |
| Ajax vs Getafe | 客胜 Getafe + 小于 2.5 球 | 14.55 | **14.98** | 12.99 |
| Atalanta vs Mjallby | 主胜 Atalanta + 小于 2.5 球 | 4.97 | **5.12** | 3.89 |
| Atalanta vs Mjallby | 平局 + 小于 2.5 球 | 9.37 | **9.65** | 19.01 |
| Atalanta vs Mjallby | 客胜 Mjallby + 大于 2.5 球 | 16.99 | **17.50** | 16.47 |
| Atalanta vs Mjallby | 客胜 Mjallby + 小于 2.5 球 | 30.00 | **30.89** | 31.79 |
| Twente vs FK Kairat | 主胜 Twente + 小于 2.5 球 | 4.60 | **4.74** | 3.66 |
| Twente vs FK Kairat | 平局 + 小于 2.5 球 | 8.58 | **8.84** | 16.65 |
| Twente vs FK Kairat | 客胜 FK Kairat + 大于 2.5 球 | 15.88 | **16.35** | 15.91 |
| Twente vs FK Kairat | 客胜 FK Kairat + 小于 2.5 球 | 27.09 | **27.90** | 27.00 |
| Nordsjaelland vs KuPS | 主胜 Nordsjaelland + 小于 2.5 球 | 4.63 | **4.77** | 3.79 |
| Nordsjaelland vs KuPS | 平局 + 小于 2.5 球 | 10.14 | **10.44** | 19.87 |
| Nordsjaelland vs KuPS | 客胜 KuPS + 大于 2.5 球 | 15.28 | **15.74** | 15.42 |
| Nordsjaelland vs KuPS | 平局 + 大于 2.5 球 | 21.93 | **22.58** | 10.65 |
| Gent vs Brann | 客胜 Brann + 大于 2.5 球 | 6.31 | **6.50** | 6.99 |
| Gent vs Brann | 平局 + 小于 2.5 球 | 6.54 | **6.73** | 10.96 |
| Gent vs Brann | 客胜 Brann + 小于 2.5 球 | 12.91 | **13.30** | 10.79 |

## 备注
- 从 the-odds-api 取到 18 场带赔率的赛程（1X2 锚定 Pinnacle）。
- 其中 17 场的大小球 2.5 锚定的是软庄——Pinnacle 只挂主盘，欧战常常不是 2.5。
- the-odds-api 免费额度还剩 470 次（每月 500）。
- 欧战：已合并 13 场手录赛果（数据源已经收录的重复行自动忽略）。
- Inter Club d'Escaldes vs Aarhus：球队比赛数不够（门槛 min_team_matches），跳过
- 手填赛程里的球队「FK Jablonec」模型不认识，可能是「Boulogne」，这场跳过。
- Midtjylland vs Hajduk Split：球队比赛数不够（门槛 min_team_matches），跳过
- 手填赛程里的球队「PFC CSKA Sofia」模型不认识，可能是「CSKA 1948 Sofia、Levski Sofia」，这场跳过。
- Borac Banja Luka vs Riga FC：球队比赛数不够（门槛 min_team_matches），跳过
- Kauno Žalgiris vs Freiburg：球队比赛数不够（门槛 min_team_matches），跳过
- Pafos FC vs Hearts：球队比赛数不够（门槛 min_team_matches），跳过
- 手填赛程里的球队「KF Egnatia」模型不认识，可能是「KF Tiranë、Fiorentina」，这场跳过。
- 手填赛程里的球队「Red Star Belgrade」模型不认识，可能是「Red Star」，这场跳过。

---
开球时间已换算成德国时间（report.kickoff_offset_hours），仍请以 Tipico 显示为准。本报告是模型输出，不保证盈利；只用亏得起的钱。