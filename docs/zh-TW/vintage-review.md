# 歷史統計複查與口徑變更

[中文全文](full-text.md) · [驗證報告](verification-report.md) · [English](../en/vintage-review.md) · [下載逐筆資料](../../references/vintage-review.csv)

2026-12-16 以[修訂前版本](https://github.com/djchrisssssss/taiwan-national-strategy/tree/fe4037ff5066054d4e9a93d7325bd91c5e3a6c16/data/statistics)的季、年資料為準，選出統計期末距查核日超過 366 天的 118 筆。更新 26 筆，改口徑 31 筆，保留歷史基準 14 筆，停用 47 筆。另新增 4 筆，保留跨年比較或分列月資料。

「改口徑」表示分母、範圍或指標有變，不能與舊值直接計算成長率。「停用」保留原期與查核線索，橫線表示缺證，不能當成零。更新採用可核對的期間，未必涵蓋今年。金額未標幣別者為新臺幣。斜線分隔起訖時間。查核日不會取代資料期末。

來源代碼連到原始頁面或查核線索。頁碼、表次與證據限制見[結構化書目](../../references/bibliography.json)。同一份資料的翻譯、轉載或跨章重用只算一份證據。

本表保留當日判定，後續採否見[停用資料複核](reassessment.md)。

## 第 1 章

| 代碼與指標 | 決定 | 原期 → 採用期 | 採用值 | 口徑與限制 | 來源 |
|---|---|---|---|---|---|
| ch01-005 · 臺海通行航次 | 改口徑 | 2024 → 2025-12/2026-11 | 84,647 航次 | 2025 年 12 月至 2026 年 11 月有 84,647 次通行，按航次計，不等於獨立船舶或貨值。 | [src-354](<https://commodityorigins.com/patterns/chokepoint-traffic/>) |
| ch01-006 · 臺海占全球海運貿易貨值比重 | 改口徑 | 2024 → 2024 | 21 %（約） | 2024 年臺海通行貨值約占全球海運貿易的 21%，分母限海運。 | [src-289](<https://www.csis.org/analysis/south-china-sea-trade-chokepoints>) |
| ch01-007 · 南海占全球液化天然氣貿易比重 | 改口徑 | 2024 → 2023 | 34 % | EIA 的 34% 僅指 2023 年南海液化天然氣貿易，不能套用到臺海。 | [src-006](<https://www.eia.gov/international/analysis/regions-of-interest/South_China_Sea>) |
| ch01-008 · 艦隊總量 | 停用 | 2024 → — | — | 舊引文未交代統計基準日及納入範圍，撤回總量。 | [src-007](<https://media.defense.gov/2024/Dec/18/2003611031/-1/-1/1/2024-MILITARY-AND-SECURITY-DEVELOPMENTS-INVOLVING-THE-PEOPLES-REPUBLIC-OF-CHINA.PDF>) |
| ch01-009 · 通報進入防空識別區架次 | 更新 | 2024 → 2025 | 3,764 架次 | CSIS 彙整 2025 年為 3,764 架次，無法分辨獨立航空器。 | [src-291](<https://chinapower.csis.org/china-increased-military-activities-indo-pacific-2025/>) [src-238](<https://www.csis.org/analysis/china-escalates-cross-strait-military-activity-under-taiwan-president-william-lai>) |
| ch01-010 · 年度通行次數 | 停用 | 2024 → — | — | 查無相同地理範圍、計次規則與年度分母的原表。 | [src-009](<https://www.mod.go.jp/js/activity/>) |

## 第 2 章

| 代碼與指標 | 決定 | 原期 → 採用期 | 採用值 | 口徑與限制 | 來源 |
|---|---|---|---|---|---|
| ch02-002 · 先進邏輯製程在臺產能占比 | 歷史 | 2022 → 2022 | 69 %（全球產能） | 保留 2022 年先進邏輯製程產能基準，與第 11 章共用。 | [src-256](<https://www.semiconductors.org/wp-content/uploads/2024/05/Emerging-Resilience-in-the-Semiconductor-Supply-Chain_BCG-Briefing.pdf>) |
| ch02-004 · 台積電在臺營運廠 | 改口徑 | 2024 → 2026-12-16 | 11 座 | 台積電列臺灣營運廠 6＋4＋1，排除海外與興建中廠房。網站查閱日不等於普查日。 | [src-292](<https://www.tsmc.com/english/dedicatedFoundry/manufacturing/fab_capacity>) |
| ch02-006 · 累計裝機量 | 停用 | 2024 → — | — | ASML 年報的 48 台是 2025 年銷售量，不能核定累計裝機。 | [src-293](<https://investor.asml.com/annual-reports/2025>) |
| ch02-007 · 單一買方分配比率 | 停用 | 2024 → — | — | 年報總銷售量無法拆分單一買方配額。 | [src-293](<https://investor.asml.com/annual-reports/2025>) |
| ch02-008 · 臺灣積體電路產業產值估計 | 改口徑 | 2024 → 2025 | 65,225 億元 | 2025 年臺灣 IC 設計、製造、封裝與測試合計估 65,225 億元。 | [src-294](<https://www.tsia.org.tw/api/DownloadPage?pageID=880>) |
| ch02-009 · 半導體業占國內生產毛額比重 | 停用 | 2024 → — | — | 產業產值含中間投入，直接除以 GDP 不能得到附加價值占比。 | [src-294](<https://www.tsia.org.tw/api/DownloadPage?pageID=880>) [src-234](<https://service.moea.gov.tw/EE521/common/Common.aspx>) |
| ch02-010 · 研發人力 | 停用 | 2024 → — | — | 產業總就業不能當研發人力，未取得相同職類的統計表。 | [src-294](<https://www.tsia.org.tw/api/DownloadPage?pageID=880>) |
| ch02-012 · 全球半導體銷售額 | 歷史 | 2024 → 2024 | 630.5 十億美元 | 保留 WSTS 修訂的 2024 年基準，2025 年另見 02-014。 | [src-284](<https://www.semiconductors.org/global-annual-semiconductor-sales-increase-25-6-to-791-7-billion-in-2025/>) [src-283](<https://www.semiconductors.org/global-semiconductor-sales-increase-19-1-in-2024-double-digit-growth-projected-in-2025/>) |
| ch02-014 · 全球半導體銷售額 | 新增 | — → 2025 | 791.7 十億美元 | SIA 同一份新聞稿列 2025 年全球銷售 791.7 十億美元。 | [src-284](<https://www.semiconductors.org/global-annual-semiconductor-sales-increase-25-6-to-791-7-billion-in-2025/>) |

## 第 3 章

| 代碼與指標 | 決定 | 原期 → 採用期 | 採用值 | 口徑與限制 | 來源 |
|---|---|---|---|---|---|
| ch03-005 · 現役人數 | 停用 | 2024 → — | — | 2026 年 6 月底志願役編現比不能換算全體現役總數。 | [src-295](<https://ppg.ly.gov.tw/ppg/PublicationOfficialGazettes/download/communique1/final/pdf/115/87/LCIDC01_1158703.pdf>) |
| ch03-006 · 後備列管人數 | 歷史 | 2024-06 → 2024-06 | 1,981,822 人 | 列管人數的基準日仍為 2024 年 6 月底，無法推算可到班人數。 | [src-268](<https://www.ly.gov.tw/Pages/Detail.aspx?nodeid=55698&pid=244541>) [src-267](<https://www.mnd.gov.tw/Publication/76640>) |
| ch03-007 · 適用徵集對象役期 | 改口徑 | 2024 → 2024-01-01 | 12 個月 | 2024 年起適用於 2005 年起出生且符合徵集條件的常備役體位者。 | [src-296](<https://mildp.kcg.gov.tw/News_Content.aspx?n=684F3D4E8A90A4F7&s=87E0DFF5502FE650&sms=67DEE1CA7AB0DE07>) |
| ch03-010 · 對美採購額 | 停用 | 2024 → — | — | 通知、簽約與支付分屬不同年度，無法支持原累計額。 | [src-028](<https://crsreports.congress.gov/>) [src-263](<https://www.president.gov.tw/File/Doc/52393eb8-f803-4606-ab06-6536d4208c54>) |
| ch03-012 · 性能估計 | 停用 | 2024 → — | — | 原引資料沒有可驗證的同口徑數值，不納入政策試算。 | [src-023](<https://www.janes.com/defence-news/>) |
| ch03-013 · 數量估計 | 停用 | 2024 → — | — | 舊來源為機構發布入口，欠缺可核對範圍的原表。 | [src-158](<https://www.defense.gov/News/Releases/>) |
| ch03-014 · 性能估計 | 停用 | 2024 → — | — | 估值缺少可核對的定義及有效期間。 | [src-159](<https://missilethreat.csis.org/missile/df-17/>) |
| ch03-015 · 單項成本 | 停用 | 2024 → — | — | 總案金額無法推得獨立項目的可比單價。 | [src-160](<https://crsreports.congress.gov/>) |
| ch03-016 · 設施定性描述 | 停用 | 2024 → — | — | 原欄為定性描述，不能作年度量化觀察。 | [src-163](<https://www.janes.com/defence-news/>) |
| ch03-017 · 指定避難處所 | 更新 | 2024 → 2025 | 83,711 處 | 警政署列 2025 年全國指定處所 83,711 處，不能推論服務品質。 | [src-297](<https://www.npa.gov.tw/ch/app/data/view?id=2206&module=wg054&serno=c3958401-71c1-43de-8584-42b55ad07dba>) |
| ch03-018 · 性能估計 | 停用 | 2024 → — | — | 原估值未具可靠統計定義，停用。 | [src-023](<https://www.janes.com/defence-news/>) |

## 第 4 章

| 代碼與指標 | 決定 | 原期 → 採用期 | 採用值 | 口徑與限制 | 來源 |
|---|---|---|---|---|---|
| ch04-002 · 臺海導航干擾事件 | 停用 | 2023/2024 → — | — | 歐洲民航安全公告沒有提供臺海年度事件清單。 | [src-298](<https://www.easa.europa.eu/en/newsroom-and-events/news/easa-updates-safety-information-bulletin-gnss-interference>) |
| ch04-003 · 研究計畫數 | 停用 | 2024 → — | — | 研究、延續計畫與正式專案沒有一致的納入規則。 | [src-026](<https://www.ncsist.org.tw/eng/>) |
| ch04-004 · 銷售比率 | 停用 | 2024 → — | — | 舊比率沒有可重建的篩選準則或分母。 | [src-031](<https://crsreports.congress.gov/product/pdf/RL/RL30957>) [src-263](<https://www.president.gov.tw/File/Doc/52393eb8-f803-4606-ab06-6536d4208c54>) |
| ch04-006 · 頻譜管理統計 | 停用 | 2024 → — | — | 核配件數、頻段和執照數是三種單位，原數字無法對應。 | [src-032](<https://www.ncc.gov.tw/english/>) |
| ch04-007 · 年度清冊 | 停用 | 2024 → — | — | 未取得所稱年度的可比清冊，不沿用推估。 | [src-024](<https://www.iiss.org/publications/the-military-balance/>) |
| ch04-008 · 訂購量 | 停用 | 2024 → — | — | 訂單與交付進度不得合併成單一存量。 | [src-027](<https://www.dsca.mil/press-media/major-arms-sales>) |
| ch04-010 · 全球導航干擾事件 | 停用 | 2024 → — | — | 航空公告提醒存在干擾，沒有全球去重事件總數。 | [src-298](<https://www.easa.europa.eu/en/newsroom-and-events/news/easa-updates-safety-information-bulletin-gnss-interference>) |

## 第 5 章

| 代碼與指標 | 決定 | 原期 → 採用期 | 採用值 | 口徑與限制 | 來源 |
|---|---|---|---|---|---|
| ch05-004 · 台電儲煤規劃 | 歷史 | 2024 → 2024 | 40–45 天（按前一年平均用量） | 2024 年儲煤規劃以先前平均用量計算，不能當今日庫存。 | [src-259](<https://service.taipower.com.tw/csr/report/MjP/2024_%E5%81%A5%E5%85%A8%E4%BE%9B%E6%87%89%E5%95%86%E7%AE%A1%E7%90%86.pdf>) |
| ch05-005 · 石油安全存量法定基準 | 改口徑 | 2024 → 2026-10 | 90 天（最低） | 2026 年 10 月表列符合規定，90 天是法定合計基準，未公布實際庫存天數。 | [src-299](<https://www.moeaea.gov.tw/ECW/populace/content/wHandStatistics_File.ashx?serial_no=1&statistics_id=4419>) |
| ch05-009 · 台電系統裝置容量 | 更新 | 2024 → 2025 | 59.842 GW | 2025 年底台電系統含民營電廠 5,984.2 萬瓩，換算 59.842 GW。 | [src-300](<https://service.taipower.com.tw/csr/sustainability/intro>) [src-258](<https://service.taipower.com.tw/csr/report/poG/%25E6%25B0%25B8%25E7%25BA%258C%25E5%258F%25B0%25E9%259B%25BB.pdf>) |
| ch05-011 · 工業用電占比 | 更新 | 2023 → 2025 | 55.6 % | 2025 年工業用電占全國總用電量 55.60%。 | [src-301](<https://ea01.moeaea.gov.tw/e0408/upload/ebook/202607291625480.pdf>) |
| ch05-012 · 台積電占全臺用電比重 | 停用 | 2024 → — | — | 未取得同年度、同地理範圍的公司用電分子。 | [src-301](<https://ea01.moeaea.gov.tw/e0408/upload/ebook/202607291625480.pdf>) [src-230](<https://investor.tsmc.com/static/annualReports/2025/english/index.html>) |
| ch05-013 · 全國用電量 | 更新 | 2023 → 2025 | 283 TWh | 2025 年全國用電量 2,830 億度，取代以舊預測當現況的做法。 | [src-301](<https://ea01.moeaea.gov.tw/e0408/upload/ebook/202607291625480.pdf>) [src-260](<https://www.moea.gov.tw/Mns/populace/news/wHandNews_File.ashx?file_id=111611>) |
| ch05-015 · 國際原子能總署單機分類上限 | 改口徑 | 2024 → 2024 | 300 MW(e)（上限） | IAEA 所舉 300 MW(e) 為分類上限，無從推論平均。 | [src-302](<https://www-pub.iaea.org/MTCD/Publications/PDF/p15790-PUB9062_web.pdf>) |
| ch05-017 · 國際熱核融合實驗反應爐總成本 | 停用 | 2024 → — | — | ITER 說明實物出資與各次估價基礎不同，不能沿用單一總成本。 | [src-303](<https://www.iter.org/faqs?thematic=73>) |
| ch05-018 · 核融合協會累計報告資金 | 改口徑 | 2024 → 2021/2026-07 | 14.24 十億美元 | FIA 2026 年統計自 2021 年起累計報告籌資 14.24 十億美元，含不同來源。 | [src-304](<https://www.fusionindustryassociation.org/fusion-industry-attracts-record-annual-funding-of-4-48bn-raising-total-to-14-24bn/>) |
| ch05-020 · 核融合協會受訪企業 | 改口徑 | 2024 → 2026-07 | 56 家受訪企業 | FIA 調查有 56 家受訪，無法代表全球企業母體。 | [src-304](<https://www.fusionindustryassociation.org/fusion-industry-attracts-record-annual-funding-of-4-48bn-raising-total-to-14-24bn/>) |

## 第 6 章

| 代碼與指標 | 決定 | 原期 → 採用期 | 採用值 | 口徑與限制 | 來源 |
|---|---|---|---|---|---|
| ch06-003 · 稻米自給率 | 更新 | 2023 → 2025 | 107.3 % | 農業部 2025 年稻米自給率 107.3%，與全品項熱量自給率分列。 | [src-305](<https://agrstat.moa.gov.tw/MOASDWeb/book/Book_File.ashx?chapter_id=1446_5_2>) |
| ch06-004 · 小麥進口依賴度 | 更新 | 2023 → 2026-04 | 99 %（約） | USDA 2026 年報估小麥需求約 99% 靠進口，原文未精確至小數位。 | [src-306](<https://apps.fas.usda.gov/newgainapi/api/Report/DownloadReportByFileName?fileName=Grain+and+Feed+Annual_Taipei_Taiwan_TW2026-0012>) |
| ch06-005 · 大豆進口量 | 更新 | 2023 → 2024-10/2025-09 | 2,768 千公噸 | 大豆進口 276.8 萬噸，行銷年度 2024 年 10 月至 2025 年 9 月。 | [src-307](<https://apps.fas.usda.gov/newgainapi/api/Report/DownloadReportByFileName?fileName=Oilseeds+and+Products+Annual_Taipei_Taiwan_TW2026-0013.pdf>) |
| ch06-006 · 玉米進口量 | 更新 | 2023 → 2024-10/2025-09 | 4,348 千公噸 | 玉米進口 434.8 萬噸，行銷年度與大豆相同。 | [src-306](<https://apps.fas.usda.gov/newgainapi/api/Report/DownloadReportByFileName?fileName=Grain+and+Feed+Annual_Taipei_Taiwan_TW2026-0012>) |
| ch06-007 · 公告水庫實測有效容量 | 更新 | 2024 → 2025 | 1,986.22 百萬立方公尺 | 2025 年底公告水庫實測有效容量合計 1,986.22 百萬立方公尺。 | [src-308](<https://www.wra.gov.tw/News_Content.aspx?n=2868&s=7002>) |
| ch06-008 · 平均年雨量 | 歷史 | 1949/2024 → 1949/2024 | 2,488 毫米／年 | 保留 1949 至 2024 年歷年平均，區分 2024 單年值。 | [src-092](<https://www.wra.gov.tw/cp.aspx?n=3168>) |
| ch06-009 · 農業用水占比 | 更新 | 2023 → 2024 | 69.57 % | 2024 年農業占用水量 69.57%。 | [src-309](<https://web.wra.gov.tw/wralib/WraLib/wSite/books_97917>) |
| ch06-010 · 工業用水占比 | 更新 | 2023 → 2024 | 10.05 % | 2024 年工業占用水量 10.05%。 | [src-309](<https://web.wra.gov.tw/wralib/WraLib/wSite/books_97917>) |
| ch06-011 · 生活用水占比 | 更新 | 2023 → 2024 | 20.38 % | 2024 年生活占用水量 20.38%，三項加總 100%。 | [src-309](<https://web.wra.gov.tw/wralib/WraLib/wSite/books_97917>) |
| ch06-012 · 台積電臺灣廠自來水用量 | 改口徑 | 2023 → 2025 | 108.9 百萬立方公尺 | 2025 台積電臺灣廠自來水用量 108.9 百萬立方公尺，限定水源與年度。 | [src-310](<https://esg.tsmc.com/en-US/file/public/e-APractitionerofGreenPower_2.pdf>) |
| ch06-013 · 台積電製程用水回收率 | 更新 | 2023 → 2025 | 86.2 % | 2025 年公司報告平均製程用水回收率 86.2%，不與臺灣廠自來水量混算。 | [src-310](<https://esg.tsmc.com/en-US/file/public/e-APractitionerofGreenPower_2.pdf>) |
| ch06-014 · 全年可供水量 | 停用 | 2024 → — | — | 年用水量 155.96 億立方公尺不能視為全年可供應量。 | [src-309](<https://web.wra.gov.tw/wralib/WraLib/wSite/books_97917>) |
| ch06-015 · 食米配售安全存量基準 | 改口徑 | 2024 → 2026-07-15 | 3 個月 | 2026 年 7 月修正配售辦法第 5 條，食米安全存量規範為 3 個月，未核實物量。 | [src-311](<https://gazette.nat.gov.tw/egFront/eguploadpubWrapper?file=%2FEG_FileManager%2Feguploadpub%2Feg032128%2Fch04%2Ftype1%2Fgov31%2Fnum9%2FEg.htm&metaid=167041>) |

## 第 7 章

| 代碼與指標 | 決定 | 原期 → 採用期 | 採用值 | 口徑與限制 | 來源 |
|---|---|---|---|---|---|
| ch07-001 · 生物武器公約締約國 | 更新 | 2024 → 2026-11 | 189 國 | 聯合國 2026 年 11 月會議紀錄列 189 個締約國，另有 4 個簽署國。 | [src-312](<https://transcripts.un.org/en/asset/k18/k18fofg8lc>) |
| ch07-003 · 向世界衛生組織通報的新冠死亡數 | 更新 | 2024 → 2025-12-28 | >7000000 人（通報） | WHO 截至 2025 年 12 月 28 日收到的全球死亡通報逾 700 萬，保留下界。 | [src-313](<https://cdn.who.int/media/docs/default-source/_sage-2026/20260203_covid-19-risk-assessment_global_v.9.pdf>) |
| ch07-005 · 健保特約機構加護病床密度 | 更新 | 2023 → 2025 | 33.4 床／十萬戶籍人口 | 2025 年底健保特約機構加護病床 7,781 床除以戶籍人口 23,299,132 人，每十萬人 33.4 床。 | [src-314](<https://www.nhi.gov.tw/ch/dl-103249-16f9829c43ff4569a4dbeabf0d777b66-1.pdf>) [src-352](<https://www.moi.gov.tw/News_Content.aspx?n=2&s=335870&sms=9009>) |
| ch07-006 · 價格變化率 | 停用 | 2024 → — | — | 缺少可比價格序列、統一規格與期間，刪去固定降幅。 | [src-150](<https://nap.nationalacademies.org/catalog/24890/biodefense-in-the-age-of-synthetic-biology>) |
| ch07-009 · 臨床試驗登錄數 | 停用 | 2024 → — | — | 登錄入口不能還原當時的收案狀態、去重方式與查詢截點。 | [src-153](<https://clinicaltrials.gov/>) |
| ch07-010 · 禁止人類複製的國家數 | 停用 | 2024 → — | — | 各國法制的適用行為與法律效力不同，未取得逐國清單。 | [src-154](<https://www.unesco.org/>) |

## 第 8 章

| 代碼與指標 | 決定 | 原期 → 採用期 | 採用值 | 口徑與限制 | 來源 |
|---|---|---|---|---|---|
| ch08-002 · 國際海纜登陸站 | 改口徑 | 2024 → 2024-03 | 8 站 | 數位部 2024 年 3 月簡報列 8 個國際登陸站，仍須區分站點與設施的定義。 | [src-315](<https://www-api.moda.gov.tw/File/Get/moda/zh-tw/ZUnukVi4ftfjboD>) |
| ch08-005 · 國際海纜頻寬 | 改口徑 | 2024 → 2024-03 | 109.62 Tbps | 同份簡報列國際海纜頻寬 109.62 Tbps，無法推導現行可用餘裕。 | [src-315](<https://www-api.moda.gov.tw/File/Get/moda/zh-tw/ZUnukVi4ftfjboD>) |
| ch08-007 · 個人上網率 | 更新 | 2024 → 2026-08/2026-09 | 93.2 % | TWNIC 2026 調查個人上網率 93.20%，分母為受訪母體。 | [src-316](<https://report.twnic.tw/2026/TrendAnalysis_internetUsage.html>) |
| ch08-008 · 建置完成的5G基地臺 | 更新 | 2024 → 2025 | 48,195 臺 | 2025 年底建置完成 48,195 臺，未將補助核定臺數另加。 | [src-317](<https://www-api.moda.gov.tw/File/Get/moda/zh-tw/Zz0O1hmLg1BYEda>) |
| ch08-009 · 亞太海纜事故 | 停用 | 2023 → — | — | ICPC 估全球每年約 150 至 200 次故障，缺亞太區分表。 | [src-318](<https://www.iscpc.org///news/media-enquiries/>) |
| ch08-010 · 數位部第四期概念驗證計畫預算 | 歷史 | 2023/2024 → 2023/2024 | 550 百萬元 | 保留 2023 至 2024 年第四期計畫預算，無法抵銷地方試辦現金需求。 | [src-264](<https://moda.gov.tw/press/clarification/2790>) |

## 第 9 章

| 代碼與指標 | 決定 | 原期 → 採用期 | 採用值 | 口徑與限制 | 來源 |
|---|---|---|---|---|---|
| ch09-004 · 本國銀行全行資產 | 更新 | 2024-10 → 2025-12-31 | 77,547,627 百萬元 | 2025 年底本國銀行全行資產總計 77,547,627 百萬元。 | [src-319](<https://www.cbc.gov.tw/tw/dl-225038-9ec6dc55f04e40ab9e935362bbe019aa.html>) [src-257](<https://www.banking.gov.tw/webdowndoc?file=%2Fstat%2Fabs%2F11310.pdf>) |
| ch09-005 · 加密貨幣持有率 | 更新 | 2024 → 2026-08/2026-09 | 3.56 % | TWNIC 2026 調查加密貨幣持有率 3.56%，無法換算帳戶數。 | [src-320](<https://report.twnic.tw/2026/TrendAnalysis_globalCompetitiveness.html>) |
| ch09-007 · 金融電文系統依賴程度 | 停用 | 2024 → — | — | 央行跨行系統參加機構與 SWIFT 連線銀行的母體不同。 | [src-045](<https://www.swift.com/>) [src-322](<https://www.cbc.gov.tw/dl-225847-721ae0c20c714b1c852fd9a341ded922.html>) |
| ch09-008 · 臺灣海關進出口總額 | 歷史 | 2024 → 2024 | 869,275 百萬美元 | 保留海關 2024 年進出口基準，2025 年續列 09-013。 | [src-280](<https://service.mof.gov.tw/public/Data/statistic/trade/news/11412/11412_%E4%B8%AD%E6%96%87%E6%96%B0%E8%81%9E%E7%A8%BF%28%E6%9C%AC%E6%96%87%E5%8F%8A%E9%99%84%E8%A1%A8%29.pdf>) |
| ch09-009 · 央行同資系統日均金額 | 改口徑 | 2024 → 2025 | 2.4 兆元／日 | 2025 年央行同業資金調撥清算系統日均 2.4 兆元，只涵蓋 CIFS。 | [src-322](<https://www.cbc.gov.tw/dl-225847-721ae0c20c714b1c852fd9a341ded922.html>) |
| ch09-011 · 愛沙尼亞數位居民 | 更新 | 2024 → 2026-10-27 | 144000+ 人 | 愛沙尼亞 2026 年 10 月更新為 144,000 人以上，數位身分不等於實體居住。 | [src-323](<https://www.e-resident.gov.ee/it/dashboard/>) |
| ch09-012 · 歐洲區塊鏈夥伴關係參與國 | 改口徑 | 2024 → 2026-12-16 | 29 國 | 歐盟頁面列 27 個會員國與挪威、列支敦斯登。歐盟執委會不另計為國家。 | [src-324](<https://digital-strategy.ec.europa.eu/en/policies/european-blockchain-services-infrastructure>) |
| ch09-013 · 臺灣海關進出口總額 | 新增 | — → 2025 | 1,125,072 百萬美元 | 2025 年出口 639,962 百萬美元加進口 485,110 百萬美元。 | [src-321](<https://service.mof.gov.tw/public/Data/statistic/trade/news/11511/11511_%E4%B8%AD%E6%96%87%E6%96%B0%E8%81%9E%E7%A8%BF%28%E6%9C%AC%E6%96%87%E5%8F%8A%E9%99%84%E8%A1%A8%29.pdf>) |

## 第 10 章

| 代碼與指標 | 決定 | 原期 → 採用期 | 採用值 | 口徑與限制 | 來源 |
|---|---|---|---|---|---|
| ch10-001 · 國家太空中心支出預算案 | 改口徑 | 2024 → 2026 | 5,074,296 千元 | 太空中心 2026 年度總支出編列 5,074,296 千元，未認作實支。 | [src-325](<https://ppg.ly.gov.tw/ppg/SittingAttachment/download/2026043006/12201660506425000006.pdf>) |
| ch10-006 · 國際衛星供應鏈臺灣零組件廠 | 改口徑 | 2024 → 2025 | >55 家 | 2025 年逾 55 家零組件廠進入國際衛星供應鏈，非所有太空企業。 | [src-326](<https://ngco.nstc.gov.tw/Page/4BA2FA1408B0C9A6>) |
| ch10-007 · 衛星地面設備產值 | 改口徑 | 2023 → 2025 | 2,771 億元 | 2025 年衛星地面設備產值 2,771 億元，範圍限地面設備。 | [src-326](<https://ngco.nstc.gov.tw/Page/4BA2FA1408B0C9A6>) |
| ch10-010 · 全球太空經濟規模估計 | 更新 | 2024 → 2025 | 686 十億美元 | 太空基金會 2026 年 10 月引述年度報告，2025 年全球太空經濟估值為 6,860 億美元。不能作為地面設備市占率分母。 | [src-327](<https://www.spacefoundation.org/2026/10/04/space-foundation-names-kevin-morty-mortensen-chief-mission-officer-and-meredith-mckay-to-lead-government-relations/>) |

## 第 11 章

| 代碼與指標 | 決定 | 原期 → 採用期 | 採用值 | 口徑與限制 | 來源 |
|---|---|---|---|---|---|
| ch11-001 · 台灣杉二號歷史效能 | 改口徑 | 2024 → 2018 | 9 PFLOPS | 國網中心歷史表列 2018 年台灣杉二號 9 PFLOPS，回歸設備歷史紀錄。 | [src-328](<https://www.nchc.org.tw/UploadImage/PageEdit/639027060103710771.pdf>) |
| ch11-002 · AI新十大建設預算案 | 改口徑 | 2024 → 2027 | 406 億元 | 行政院 2026 年 8 月提出 2027 年 AI 新十大建設 406 億元，僅為預算案。 | [src-329](<https://www.ey.gov.tw/Page/4EC2394BE4EE9DD0/cedadfc2-d9bb-4607-a4ea-fde2114adf82>) |
| ch11-003 · 研究論文數 | 停用 | 2023 → — | — | 缺資料庫檢索式、論文範圍和共同作者計數法。 | [src-069](<https://www.scopus.com/>) [src-331](<https://hai.stanford.edu/ai-index/global-vibrancy-tool>) |
| ch11-004 · 處理器出貨量 | 停用 | 2024 → — | — | 地位描述沒有出貨單位、目的地或統計期間。 | [src-070](<https://www.digitimes.com/>) |
| ch11-005 · 新創數 | 停用 | 2024 → — | — | 使用 AI 的企業、以 AI 為產品的新創及單一應用分類不能相加。 | [src-330](<https://www.sme.gov.tw/article-tw-2934-14157>) |
| ch11-006 · 先進邏輯製程在臺產能占比 | 歷史 | 2022 → 2022 | 69 %（全球產能） | 與 02-002 共用同一張 2022 年產能表，不能算成獨立佐證。 | [src-256](<https://www.semiconductors.org/wp-content/uploads/2024/05/Emerging-Resilience-in-the-Semiconductor-Supply-Chain_BCG-Briefing.pdf>) |
| ch11-007 · 培訓人數 | 停用 | 2024 → — | — | 參訓人次、完訓人數和校友人數沒有去重規則。 | [src-071](<https://aiacademy.tw/en/>) |
| ch11-008 · 鴻海AI伺服器營收成長率 | 歷史 | 2024 → 2024 | >150 %（年增） | 保留鴻海 2024 年營收年增率下界，不能改填較晚的營收占比。 | [src-250](<https://image.honhai.com/upload/law_talk/Hon_Hai_4Q24_Results_Transcript_Chinese_20250315_8308.pdf>) [src-237](<https://image.honhai.com/upload/202605/law_talk/Hon_Hai_1Q26_Results_Transcript_Chinese_20260514_8066_20260526_9899.pdf>) [src-244](<https://image.honhai.com/law_talk/Hon_Hai_1Q24_Results_Transcript_English.pdf>) [src-245](<https://www.honhai.com/zh-tw/press-center/press-releases/latest-news/2153>) |
| ch11-009 · 臺灣資料中心市場估計 | 更新 | 2024 → 2025 | 1.97 十億美元 | Arizton 對 2025 年的臺灣資料中心市場估值為 1.97 十億美元。公開摘要缺完整模型，僅供比較。 | [src-355](<https://www.arizton.com/market-reports/taiwan-data-center-market>) |
| ch11-010 · 人工智慧排名 | 停用 | 2024 → — | — | Stanford 區分排名與個別指標涵蓋範圍，未查得原臺灣名次。 | [src-331](<https://hai.stanford.edu/ai-index/global-vibrancy-tool>) |
| ch11-012 · 研究計畫投資額 | 停用 | 2024 → — | — | 2019 年公告列 6 個獲選單位，不能換算投入總額。 | [src-332](<https://www.darpa.mil/news/2019/nonsurgical-brain-machine-interfaces>) |
| ch11-014 · 人機介面專利申請數 | 停用 | 2024 → — | — | 未交代專利族去重、申請年或公開年，不能重建年件數。 | [src-128](<https://www.wipo.int/>) |

## 第 12 章

| 代碼與指標 | 決定 | 原期 → 採用期 | 採用值 | 口徑與限制 | 來源 |
|---|---|---|---|---|---|
| ch12-002 · 徵案至第一批標準發布期間 | 歷史 | 2024 → 2024 | 8 年 | 2016 至 2024 年相差 8 年，指首批標準里程碑。 | [src-333](<https://csrc.nist.gov/csrc/media/presentations/2025/nist-pqc-migration-project-and-crypto-agility-proj/nist_pqc_migration_project-newhouse_2.10.pdf>) [src-060](<https://csrc.nist.gov/projects/post-quantum-cryptography>) |
| ch12-006 · 地面網路範圍 | 改口徑 | 2024 → 2021 | >2000 公里 | 2021 年期刊摘要列地面網路逾 2,000 公里，不能當單一線段世界紀錄。 | [src-334](<https://www.nature.com/articles/s41586-020-03093-8>) |
| ch12-007 · 已採國家量子策略的經合組織會員 | 改口徑 | 2024 → 2025-11 | 18 國 | 2025 年 11 月已有 18 個 OECD 國家採行策略，歐盟另計。 | [src-335](<https://www.oecd.org/en/blogs/2026/01/quantum-technologies-and-the-role-of-governments-and-policy-in-kickstarting-the-second-revolution.html>) |

## 第 13 章

| 代碼與指標 | 決定 | 原期 → 採用期 | 採用值 | 口徑與限制 | 來源 |
|---|---|---|---|---|---|
| ch13-001 · 國安局蒐獲爭訊 | 更新 | 2024 → 2025 | 231.4 萬則（超過此數） | 2025 年國安局蒐獲逾 231.4 萬則爭訊，保留「逾」的限定。 | [src-336](<https://www.nsb.gov.tw/zh/assets/documents/%E6%96%B0%E8%81%9E%E7%A8%BF/023b202c-8bc9-4b19-a8eb-c0d0b5809f99.pdf>) [src-273](<https://www.nsb.gov.tw/zh/assets/documents/%E6%96%B0%E8%81%9E%E7%A8%BF/2024%E5%B9%B4%E4%B8%AD%E5%85%B1%E7%88%AD%E8%A8%8A%E5%82%B3%E6%95%A3%E6%85%8B%E6%A8%A3%E5%88%86%E6%9E%90%28%E5%A0%B1%E5%91%8A%E5%85%A8%E6%96%87%29-%E4%B8%AD%E6%96%87.pdf>) |
| ch13-002 · 社群帳號身分相當於人口比率 | 改口徑 | 2024 → 2025-10 | 78.4 % | 2025 年 10 月社群帳號身分估計相當於人口 78.4%，不能視為不重複人數。 | [src-337](<https://datareportal.com/reports/digital-2026-taiwan>) |
| ch13-003 · LINE臺灣用戶 | 更新 | 2024 → 2026-06-23 | >22 百萬用戶 | LINE 2026 年 6 月公布臺灣用戶逾 2,200 萬，未稱月活躍用戶。 | [src-338](<https://www.linecorp.com/tw/pr/news/2026/0623>) |
| ch13-004 · 臺灣國際事實查核聯盟成員 | 改口徑 | 2024 → 2026-04 | 3 家 | 臺灣事實查核中心 2026 年 4 月列出 3 家，僅代表文章發表時點。 | [src-356](<https://tfc-taiwan.org.tw/2025-fact-checking-report-decline-and-demand/>) [src-339](<https://ifcncodeofprinciples.poynter.org/signatories>) |
| ch13-005 · 媒體識讀課程覆蓋率 | 停用 | 2024 → — | — | 教育部公布教學指引，未提供全體學校實施率。 | [src-340](<https://www.moe.gov.tw/News_Content.aspx?n=9E7AC85F1954DDA8&s=806FE1072B722C1E>) |
| ch13-007 · 合成政治內容事件 | 停用 | 2024-01 → — | — | 合成媒體案例及立案件數均不足以計算獨立事件。 | [src-246](<https://en.tfc-taiwan.org.tw/en_tfc_286/>) [src-275](<https://nhrc-ws.cy.gov.tw/Download.ashx?n=6Ie654Gj5Lq65bel5pm65oWn55qE5Lq65qyK5rK755CG5oSP6KaL5pu4LnBkZg%3D%3D&u=LzAwMS9VcGxvYWQvNDM1L3JlbGZpbGUvMTIzNjIvNzU4OS8yMmY2YTE0Ny1iOGI3LTQ5YWUtYTYwYS1jNzcyYzZkZWYwOWIucGRm>) |
| ch13-008 · 資安通報事件 | 改口徑 | 2024 → 2025 | 1,303 件 | 2025 年通報事件共 1,303 件，公務機關 1,136 件、特定非公務機關 167 件。 | [src-341](<https://lis.ly.gov.tw/lygazettec/mtcdoc?PD110606%3A110606851=>) |
| ch13-009 · 假訊息抵抗力排名 | 停用 | 2024 → — | — | 境外假訊息頻率不能當作抵抗力排名。 | [src-342](<https://www.v-dem.net/data/the-v-dem-dataset/>) |
| ch13-010 · 新聞整體信任度 | 改口徑 | 2024 → 2026 | 25 % | Reuters Institute 2026 年臺灣受訪者一般新聞信任度為 25%，涵蓋不同媒體。 | [src-343](<https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2026/taiwan>) |
| ch13-012 · 受境外假訊息影響排名 | 停用 | 2024 → — | — | 未取得可重現的年度指標、排名母體、同分及誤差處理方式。 | [src-342](<https://www.v-dem.net/data/the-v-dem-dataset/>) |
| ch13-016 · 平台累計移除網絡 | 停用 | 2024 → — | — | 平台公告只記單次移除，無法支持多年累計。 | [src-344](<https://about.fb.com/news/2019/08/removing-cib-china/>) |
| ch13-019 · 經濟脅迫事件 | 停用 | 2023 → — | — | 一項措施涉及 134 個品項，無從推回各年度措施總件數。 | [src-345](<https://ws.mac.gov.tw/001/Upload/297/relfile/8012/80254/f5813766-7bca-47ea-9fc1-4cac36c309f0.pdf>) |

## 第 14 章

| 代碼與指標 | 決定 | 原期 → 採用期 | 採用值 | 口徑與限制 | 來源 |
|---|---|---|---|---|---|
| ch14-001 · 安樂死或協助死亡法制涵蓋國家 | 停用 | 2024 → — | — | 法律比較只列部分司法管轄區，不同制度及生效時間不能合計。 | [src-346](<https://ppg.ly.gov.tw/ppg/SittingAttachment/download/2025060694/PPGB60500_4500_20969_1140623_0004.pdf>) |
| ch14-008 · 商業代孕法制涵蓋國家 | 停用 | 2024 → — | — | 單一主管機關的政策說明無法確定各國商業代孕法律狀態。 | [src-347](<https://www.hpa.gov.tw/Pages/Detail.aspx?nodeid=827&pid=4578>) [src-357](<https://www.hcch.net/en/governance/council-on-general-affairs/archive/2026-council/>) |

## 第 15 章

| 代碼與指標 | 決定 | 原期 → 採用期 | 採用值 | 口徑與限制 | 來源 |
|---|---|---|---|---|---|
| ch15-004 · 對臺核准金額 | 停用 | 2024 → — | — | 核准、發價與付款所屬年度不同，不能合併。 | [src-027](<https://www.dsca.mil/press-media/major-arms-sales>) [src-263](<https://www.president.gov.tw/File/Doc/52393eb8-f803-4606-ab06-6536d4208c54>) |
| ch15-005 · 臺灣積體電路直接出口美國比重 | 歷史 | 2024 → 2024 | 4.48 % | 2024 年直接出口地占比與 15-012 的 2025 年值並列。 | [src-281](<https://service.mof.gov.tw/public/Data/statistic/d3.js/demo/trade06/data.csv>) [src-282](<https://service.mof.gov.tw/public/Data/statistic/d3.js/demo/trade06/index.html>) |
| ch15-006 · 情報合作程度 | 停用 | 2024 → — | — | 未公開的合作程度沒有年度衡量尺度。 | [src-086](<https://www.csis.org/analysis/taiwan-intelligence-sharing-and-us-policy>) |
| ch15-007 · 投資協定簽署對象 | 改口徑 | 2024 → 2026-12-16 | 33 個對象 | 經濟部清單列 33 個簽署對象，其中有多份協定與已被替代版本，不能當成有效條約數。 | [src-353](<https://investtaiwan.nat.gov.tw/showBusinessPagechtG_Agreement01?lang=cht&search=G_Agreement01>) [src-348](<https://www.trade.gov.tw/Pages/Detail.aspx?nodeid=5153&pid=809947>) |
| ch15-009 · 臺美商品貿易額 | 歷史 | 2024 → 2024 | 158,021 百萬美元 | 保留 2024 年海關貿易比較列，2025 年另見 15-014。 | [src-280](<https://service.mof.gov.tw/public/Data/statistic/trade/news/11412/11412_%E4%B8%AD%E6%96%87%E6%96%B0%E8%81%9E%E7%A8%BF%28%E6%9C%AC%E6%96%87%E5%8F%8A%E9%99%84%E8%A1%A8%29.pdf>) |
| ch15-010 · 通行國家數 | 停用 | 2024 → — | — | 未提供各國與年度事件去重清單，無法證實參與國總數。 | [src-010](<https://amti.csis.org/>) |
| ch15-011 · 積體電路占臺灣出口比重 | 歷史 | 2024 → 2024 | 34.75 % | 保留 2024 年出口比重與 15-013 的 2025 年值對照。 | [src-280](<https://service.mof.gov.tw/public/Data/statistic/trade/news/11412/11412_%E4%B8%AD%E6%96%87%E6%96%B0%E8%81%9E%E7%A8%BF%28%E6%9C%AC%E6%96%87%E5%8F%8A%E9%99%84%E8%A1%A8%29.pdf>) [src-281](<https://service.mof.gov.tw/public/Data/statistic/d3.js/demo/trade06/data.csv>) [src-282](<https://service.mof.gov.tw/public/Data/statistic/d3.js/demo/trade06/index.html>) |
| ch15-014 · 臺美商品貿易額 | 新增 | — → 2025 | 247,276 百萬美元 | 2025 年臺灣對美出口 198,258 百萬美元，加進口 49,018 百萬美元。 | [src-321](<https://service.mof.gov.tw/public/Data/statistic/trade/news/11511/11511_%E4%B8%AD%E6%96%87%E6%96%B0%E8%81%9E%E7%A8%BF%28%E6%9C%AC%E6%96%87%E5%8F%8A%E9%99%84%E8%A1%A8%29.pdf>) |

## 第 16 章

| 代碼與指標 | 決定 | 原期 → 採用期 | 採用值 | 口徑與限制 | 來源 |
|---|---|---|---|---|---|
| ch16-001 · 臺北飛航情報區管制服務 | 歷史 | 2024 → 2024 | 1,640,000 架次（約） | 保留 2024 年全年服務架次。2026 年 11 月分項無法換算全年，另列 16-008。 | [src-170](<https://www.motc.gov.tw/ch/app/data/view?id=14&module=news&serno=99021c81-8433-457a-9fa8-40486a4595c4>) |
| ch16-002 · 民用無人機總註冊數 | 改口徑 | 2025-02 → 2026-10 | 42,582 架 | 2026 年 10 月底總註冊 42,582 架，舊欄誤標為法人限定，改採全部登記。 | [src-350](<https://www.caa.gov.tw/NewsPublish-Content.aspx?a=381&lang=1&ngid=1&nid=2612&sed=2026%2F12%2F15&ssd=2025%2F12%2F15&title=>) [src-171](<https://www.motc.gov.tw/n/2502140007>) |
| ch16-003 · 民用無人機核准活動 | 改口徑 | 2025-02 → 2026-01/2026-11 | >6000 件 | 2026 年 1 至 11 月核准逾 6,000 件，不能與歷年累計申請相減。 | [src-350](<https://www.caa.gov.tw/NewsPublish-Content.aspx?a=381&lang=1&ngid=1&nid=2612&sed=2026%2F12%2F15&ssd=2025%2F12%2F15&title=>) [src-171](<https://www.motc.gov.tw/n/2502140007>) |
| ch16-004 · 美國全域異常現象解析辦公室累計報告 | 改口徑 | 2025-05-30 → 2025-05-30 | 1,870 份 | 查閱 FY2025 報告鏡像，截點為 2025 年 5 月 30 日，1,870 份是累積通報量。 | [src-351](<https://documents2.theblackvault.com/documents/osd/AARO_FY2025_Consolidated_Annual_Report_on_UAP.pdf>) |
| ch16-008 · 臺北飛航情報區過境架次 | 新增 | — → 2026-11 | 18,091 架次 | 2026 年 11 月飛航服務總臺列過境 18,091 架次，限定月度過境。 | [src-349](<https://www.anws.gov.tw/>) |
