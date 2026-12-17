# 投注建议 · 2026-12-17

覆盖 12-17 至 12-18 开赛的比赛 · 本金 €10 · 最低赔率 1.50 · 最低优势 3% · 分析了 10 场比赛

## 欧战 / 国家队

赛程和赔率来自 the-odds-api，1X2 锚定 Pinnacle。
**开球前再跑一次就能取到收盘价**，所以这些注的 CLV 是算得出来的。
不过跨联赛的实力值本身比联赛模型不确定得多，请当作次要参考。

| # | 比赛 | 赛事 | 日期 | 选项 | 公平赔率 | **Tipico 最低赔率** | 可得赔率 | 注额 |
|---|---|---|---|---|---|---|---|---|
| 1 | Twente vs FK Kairat | 欧协联 | 12-17 21:00 | 小于 2.5 球 | 2.73 | **2.81** | 3.33* | €1.00 |
| 2 | Nordsjaelland vs KuPS | 欧协联 | 12-17 21:00 | 小于 2.5 球 | 2.95 | **3.04** | 3.56* | €1.00 |
| 3 | Ajax vs Getafe | 欧协联 | 12-17 21:00 | 小于 2.5 球 | 2.33 | **2.40** | 2.62* | €1.00 |
| 4 | Atalanta vs Mjallby | 欧协联 | 12-17 21:00 | 小于 2.5 球 | 2.98 | **3.07** | 3.33* | €1.00 |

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

**3. Ajax vs Getafe — 小于 2.5 球**

```
20261217-UECL-Ajax-Getafe-U25
```

**4. Atalanta vs Mjallby — 小于 2.5 球**

```
20261217-UECL-Atalanta-Mjallby-U25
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
python -m src.ledger add 20261217-UECL-Ajax-Getafe-U25 --odds <Tipico赔率> --stake 1.00
python -m src.ledger add 20261217-UECL-Atalanta-Mjallby-U25 --odds <Tipico赔率> --stake 1.00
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
| Ajax vs Getafe | 主胜 Ajax + 小于 2.5 球 | 4.79 | **4.93** | 3.74 |
| Ajax vs Getafe | 平局 + 小于 2.5 球 | 6.39 | **6.58** | 11.01 |
| Ajax vs Getafe | 客胜 Getafe + 大于 2.5 球 | 9.87 | **10.17** | 10.63 |
| Ajax vs Getafe | 客胜 Getafe + 小于 2.5 球 | 15.78 | **16.25** | 14.16 |
| Atalanta vs Mjallby | 主胜 Atalanta + 小于 2.5 球 | 4.73 | **4.87** | 3.80 |
| Atalanta vs Mjallby | 平局 + 小于 2.5 球 | 10.46 | **10.77** | 21.69 |
| Atalanta vs Mjallby | 客胜 Mjallby + 大于 2.5 球 | 20.31 | **20.92** | 19.42 |
| Atalanta vs Mjallby | 平局 + 大于 2.5 球 | 23.84 | **24.55** | 10.93 |
| Twente vs FK Kairat | 主胜 Twente + 小于 2.5 球 | 4.43 | **4.56** | 3.59 |
| Twente vs FK Kairat | 平局 + 小于 2.5 球 | 9.38 | **9.66** | 18.47 |
| Twente vs FK Kairat | 客胜 FK Kairat + 大于 2.5 球 | 17.43 | **17.95** | 17.27 |
| Twente vs FK Kairat | 平局 + 大于 2.5 球 | 24.29 | **25.01** | 10.68 |
| Nordsjaelland vs KuPS | 主胜 Nordsjaelland + 小于 2.5 球 | 4.59 | **4.73** | 3.80 |
| Nordsjaelland vs KuPS | 平局 + 小于 2.5 球 | 11.02 | **11.35** | 22.06 |
| Nordsjaelland vs KuPS | 客胜 KuPS + 大于 2.5 球 | 16.90 | **17.41** | 16.94 |
| Nordsjaelland vs KuPS | 平局 + 大于 2.5 球 | 23.20 | **23.90** | 11.30 |

## 备注
- 从 the-odds-api 取到 18 场带赔率的赛程（1X2 锚定 Pinnacle）。
- 其中 17 场的大小球 2.5 锚定的是软庄——Pinnacle 只挂主盘，欧战常常不是 2.5。
- the-odds-api 免费额度还剩 466 次（每月 500）。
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