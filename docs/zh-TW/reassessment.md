# 55 筆停用統計與舊書目複核

[全文](full-text.md) · [查證報告](verification-report.md) · [English](../en/reassessment.md) · [下載逐筆紀錄](../../references/reassessment.csv)

2026-12-17 以[前版統計](https://github.com/djchrisssssss/taiwan-national-strategy/tree/41ca058e8c764b944fe05ae20e5e05c9d9de9981/data/statistics)全部 55 筆未核數值為固定母體，包括[歷史複查](vintage-review.md)停用的 47 筆和其餘 8 筆。左欄保留原指標的問題與期間，不能視為本文結論。

- **限縮採用 3 筆**。沿用代碼，正文僅採可核對的銀行參加家數、校方自報下界及專家評分的樣本內排序。原來更廣的解釋仍不成立。
- **另用指標 12 筆**。原值停用。右列代碼指向 14 筆不同口徑的觀察值，其中 9 筆新增，5 筆沿用。分母、對象或期間不同，不可跨欄計算增減。
- **撤回 25 筆**。原算法或證據不適合支撐主張。**待補證據 15 筆**。缺可比資料，保留研究問題。兩類均不計入政策估算。

「—」表示不採用，不代表零。來源包含支持資料與排除理由所涉的舊線索。部分僅能讀到索引段落、摘要或書目，詳見[書目定位與限制](../../references/bibliography.json)。未重現舊說法不等於證明事件未發生。

## 第 1 章

| 原代碼、問題及期間 | 判定 | 採用代碼與期間 | 理由與限制 | 來源與線索 |
|---|---|---|---|---|
| ch01-008 · 艦隊總量 (2024) | 待補證據 | — | 原出處不能固定統計日及納入範圍。跨年比較先要求同一定義的公開年度總表。 | [src-007](<https://media.defense.gov/2024/Dec/18/2003611031/-1/-1/1/2024-MILITARY-AND-SECURITY-DEVELOPMENTS-INVOLVING-THE-PEOPLES-REPUBLIC-OF-CHINA.PDF>) |
| ch01-010 · 年度通行次數 (2024) | 待補證據 | — | 各案報導無法還原全年母體，同一趟行程可能重複記錄。 | [src-009](<https://www.mod.go.jp/js/activity/>) |

## 第 2 章

| 原代碼、問題及期間 | 判定 | 採用代碼與期間 | 理由與限制 | 來源與線索 |
|---|---|---|---|---|
| ch02-006 · 累計裝機量 (2024) | 另用指標 | [ch02-015](../../data/statistics/ch02-semiconductor-stats.json) (2024) | 2024 年認列 44 台，屬當年流量。要計存量仍缺期初及除役數。 | [src-363](<https://ourbrand.asml.com/m/3035813cf1b8ea4f/original/2024-Annual-Report-based-on-IFRS-FINAL.pdf#page=54>) [src-293](<https://investor.asml.com/annual-reports/2025>) |
| ch02-007 · 單一買方分配比率 (2024) | 待補證據 | — | 年報按機型認列，無同期間單一買方分配表。 | [src-363](<https://ourbrand.asml.com/m/3035813cf1b8ea4f/original/2024-Annual-Report-based-on-IFRS-FINAL.pdf#page=54>) [src-293](<https://investor.asml.com/annual-reports/2025>) |
| ch02-009 · 半導體業占國內生產毛額比重 (2024) | 撤回 | — | 產值含中間投入。需以國民帳同部門附加價值除以同版 GDP，撤回原算法。 | [src-364](<https://www.moea.gov.tw/MNS/dos/content/wHandMenuFile.ashx?file_id=38920&menu_id=45010#page=15>) [src-294](<https://www.tsia.org.tw/api/DownloadPage?pageID=880>) [src-234](<https://service.moea.gov.tw/EE521/common/Common.aspx>) |
| ch02-010 · 研發人力 (2024) | 另用指標 | [ch02-016](../../data/statistics/ch02-semiconductor-stats.json) (2024) | 電子零組件業工廠研發支出占調查總額 60.8%。範圍較廣，單位是錢，不能估半導體研發人數。 | [src-364](<https://www.moea.gov.tw/MNS/dos/content/wHandMenuFile.ashx?file_id=38920&menu_id=45010#page=15>) [src-294](<https://www.tsia.org.tw/api/DownloadPage?pageID=880>) |

## 第 3 章

| 原代碼、問題及期間 | 判定 | 採用代碼與期間 | 理由與限制 | 來源與線索 |
|---|---|---|---|---|
| ch03-005 · 現役人數 (2024) | 待補證據 | — | 志願役編現比缺其他身分類別與同日分母，不能推出全體現役總數。 | [src-295](<https://ppg.ly.gov.tw/ppg/PublicationOfficialGazettes/download/communique1/final/pdf/115/87/LCIDC01_1158703.pdf>) |
| ch03-010 · 對美採購額 (2024) | 撤回 | — | 舊欄把年度採購與跨年合計混用。另行區分通知、簽約及實支年度。 | [src-028](<https://crsreports.congress.gov/>) [src-263](<https://www.president.gov.tw/File/Doc/52393eb8-f803-4606-ab06-6536d4208c54>) |
| ch03-012 · 性能估計 (2024) | 撤回 | — | 缺統計定義，排除於年度指標及政策效益估算。 | [src-023](<https://www.janes.com/defence-news/>) |
| ch03-013 · 數量估計 (2024) | 撤回 | — | 機構首頁未列可核對的原表，撤回估計。 | [src-158](<https://www.defense.gov/News/Releases/>) |
| ch03-014 · 性能估計 (2024) | 撤回 | — | 缺可比觀察期，不能納入時間序列。 | [src-159](<https://missilethreat.csis.org/missile/df-17/>) |
| ch03-015 · 單項成本 (2024) | 撤回 | — | 總案含多項服務，撤回由整包價反推單價的算法。 | [src-160](<https://crsreports.congress.gov/>) |
| ch03-016 · 設施定性描述 (2024) | 撤回 | — | 定性描述無法做年度加總。 | [src-163](<https://www.janes.com/defence-news/>) |
| ch03-018 · 性能估計 (2024) | 撤回 | — | 原估值缺可重現的計量依據，排除於成本模型。 | [src-023](<https://www.janes.com/defence-news/>) |

## 第 4 章

| 原代碼、問題及期間 | 判定 | 採用代碼與期間 | 理由與限制 | 來源與線索 |
|---|---|---|---|---|
| ch04-002 · 臺海導航干擾事件 (2023/2024) | 待補證據 | — | 民航安全公告不含相同地區及時段的事件表。 | [src-298](<https://www.easa.europa.eu/en/newsroom-and-events/news/easa-updates-safety-information-bulletin-gnss-interference>) |
| ch04-003 · 研究計畫數 (2024) | 撤回 | — | 立案、延續及研究階段重疊，舊計畫數缺唯一識別規則。 | [src-026](<https://www.ncsist.org.tw/eng/>) |
| ch04-004 · 銷售比率 (2024) | 撤回 | — | 混合不同核算範圍，沒有同期間、同母體的比率分母。 | [src-031](<https://crsreports.congress.gov/product/pdf/RL/RL30957>) [src-263](<https://www.president.gov.tw/File/Doc/52393eb8-f803-4606-ab06-6536d4208c54>) |
| ch04-005 · 年度活動分項 (2024) | 待補證據 | — | 年度總量不含該子項，不能以總量填補。 | [src-238](<https://www.csis.org/analysis/china-escalates-cross-strait-military-activity-under-taiwan-president-william-lai>) |
| ch04-006 · 頻譜管理統計 (2024) | 撤回 | — | 撤回未指明單位的總數，許可、頻段與核配決定不能相加。 | [src-032](<https://www.ncc.gov.tw/english/>) |
| ch04-007 · 年度清冊 (2024) | 撤回 | — | 舊連結缺同日觀察，不能充作年度存量。 | [src-024](<https://www.iiss.org/publications/the-military-balance/>) |
| ch04-008 · 訂購量 (2024) | 撤回 | — | 訂購與交付是不同事件，撤回混合存量。 | [src-027](<https://www.dsca.mil/press-media/major-arms-sales>) |
| ch04-009 · 組織規模比較 (2024) | 撤回 | — | 組織改制打斷可比性。沿用改制前的欄位會造成錯誤趨勢。 | [src-269](<https://www.mod.gov.cn/gfbw/qwfb/16400039.html>) |
| ch04-010 · 全球導航干擾事件 (2024) | 待補證據 | — | 民航通告說明風險，缺全球統一通報及去重母體。 | [src-298](<https://www.easa.europa.eu/en/newsroom-and-events/news/easa-updates-safety-information-bulletin-gnss-interference>) |

## 第 5 章

| 原代碼、問題及期間 | 判定 | 採用代碼與期間 | 理由與限制 | 來源與線索 |
|---|---|---|---|---|
| ch05-012 · 台積電占全臺用電比重 (2024) | 另用指標 | [ch05-024](../../data/statistics/ch05-energy-stats.json) (2024) | 臺灣廠區再生能源用電 1,450 GWh。立院質詢談發電量，與全國用電量分母有別。 | [src-365](<https://esg.tsmc.com/en-US/file/public/2024-TSMC-Sustainability-Report-e.pdf#page=117>) [src-388](<https://ppg.ly.gov.tw/ppg/PublicationBulletinDetail/download/communique1/final/pdf/114/30/LCIDC01_1143002.pdf#page=212>) [src-301](<https://ea01.moeaea.gov.tw/e0408/upload/ebook/202607291625480.pdf>) [src-230](<https://investor.tsmc.com/static/annualReports/2025/english/index.html>) |
| ch05-016 · 通用週期 (2024) | 撤回 | — | 原目錄第 55、121 頁條件不同，撤回跨設計單一週期。 | [src-165](<https://aris.iaea.org/publications/SMR_catalogue_2024.pdf>) |
| ch05-017 · 國際熱核融合實驗反應爐總成本 (2024) | 撤回 | — | ITER 官網說明實物出資及估價基年不同。撤回以單一匯率轉成美元的總額。 | [src-303](<https://www.iter.org/faqs?thematic=73>) |

## 第 6 章

| 原代碼、問題及期間 | 判定 | 採用代碼與期間 | 理由與限制 | 來源與線索 |
|---|---|---|---|---|
| ch06-014 · 全年可供水量 (2024) | 另用指標 | [ch06-016](../../data/statistics/ch06-food-water-stats.json) (2015/2024) | 2015–2024 年均可利用逕流 662.68 億噸。水利署另列平均用水量，兩者均不能當保證供給。 | [src-366](<https://www.wra.gov.tw/cl.aspx?n=6230>) [src-309](<https://web.wra.gov.tw/wralib/WraLib/wSite/books_97917>) |

## 第 7 章

| 原代碼、問題及期間 | 判定 | 採用代碼與期間 | 理由與限制 | 來源與線索 |
|---|---|---|---|---|
| ch07-002 · 同時點營運總數 (2024) | 待補證據 | — | 原研究區分不同狀態，無法建立相同時點的營運總數。 | [src-270](<https://link.springer.com/article/10.1007/s10389-025-02492-3>) |
| ch07-006 · 價格變化率 (2024) | 撤回 | — | 缺同規格與基期，撤回固定價格降幅。 | [src-150](<https://nap.nationalacademies.org/catalog/24890/biodefense-in-the-age-of-synthetic-biology>) |
| ch07-009 · 臨床試驗登錄數 (2024) | 待補證據 | — | 登錄網站首頁不能重建歷史截點的收案狀態與重複紀錄。 | [src-153](<https://clinicaltrials.gov/>) |
| ch07-010 · 禁止人類複製的國家數 (2024) | 撤回 | — | 禁止的行為和法源層級不同。暫停以國數比較法律強度。 | [src-154](<https://www.unesco.org/>) |

## 第 8 章

| 原代碼、問題及期間 | 判定 | 採用代碼與期間 | 理由與限制 | 來源與線索 |
|---|---|---|---|---|
| ch08-009 · 亞太海纜事故 (2023) | 待補證據 | — | ITU 轉引 ICPC 的全球估計，並非第二個獨立樣本。亞太分區仍無可核對年度表。 | [src-371](<https://www.itu.int/en/mediacentre/Pages/PR-2024-11-29-advisory-body-submarine-cable-resilience.aspx>) [src-318](<https://www.iscpc.org///news/media-enquiries/>) |

## 第 9 章

| 原代碼、問題及期間 | 判定 | 採用代碼與期間 | 理由與限制 | 來源與線索 |
|---|---|---|---|---|
| ch09-007 · 金融電文系統依賴程度 (2024) | 限縮採用 | [ch09-007](../../data/statistics/ch09-financial-statistics.json) (2024-12-19) | 央行第 105 頁註 28 明列 38 家本國銀行。金管會表二核對母體，未把外銀、郵政或分支機構加進去。 | [src-358](<https://knowledge.cbc.gov.tw/uploads/20241219/f062c93d-f513-4b55-934b-42c2c9aafdb8.pdf#page=13>) [src-359](<https://www.banking.gov.tw/webdowndoc?file=%2Fstat%2Fbas%2F11312.pdf#page=6>) [src-045](<https://www.swift.com/>) [src-322](<https://www.cbc.gov.tw/dl-225847-721ae0c20c714b1c852fd9a341ded922.html>) |

## 第 11 章

| 原代碼、問題及期間 | 判定 | 採用代碼與期間 | 理由與限制 | 來源與線索 |
|---|---|---|---|---|
| ch11-003 · 研究論文數 (2023) | 另用指標 | [ch11-015](../../data/statistics/ch11-ai-statistics.json) (2019/2021) | 改列表 4-1 的 2019–2021 年指定會議 215 篇。來源為 Web of Science，無法換算 2023 年 Scopus 全年值。 | [src-367](<https://digi.nstc.gov.tw/File/EF7772C7B6116E10/6bce6d0f-11b5-48eb-959d-fc02786b0e5f?A=C#page=38>) [src-069](<https://www.scopus.com/>) [src-331](<https://hai.stanford.edu/ai-index/global-vibrancy-tool>) |
| ch11-004 · 處理器出貨量 (2024) | 撤回 | — | 定性市場定位缺數量與最終目的地，不能當出貨統計。 | [src-070](<https://www.digitimes.com/>) |
| ch11-005 · 新創數 (2024) | 另用指標 | [ch11-016](../../data/statistics/ch11-ai-statistics.json) (2015-01/2025-06) | 2015 年初至 2025 年第 2 季有 601 件投資交易。同一公司可能多次獲投，不能換算現存家數。 | [src-368](<https://www.kljs.klcg.gov.tw/wSite/public/Attachment/00103/f1767324078931.pdf#page=29>) [src-330](<https://www.sme.gov.tw/article-tw-2934-14157>) |
| ch11-007 · 培訓人數 (2024) | 限縮採用 | [ch11-007](../../data/statistics/ch11-ai-statistics.json) (2024-05-18) | 台灣人工智慧學校明載累計結業突破 11,000 人。限校方截至 2024 年 5 月的自報下界，缺跨班去重方法。 | [src-360](<https://aiacademy.tw/cwlearning2024/>) [src-071](<https://aiacademy.tw/en/>) |
| ch11-010 · 人工智慧排名 (2024) | 待補證據 | — | Stanford 將 36 國綜合比較與個別指標分開，並可調權重。未能重現原臺灣綜合排名。 | [src-331](<https://hai.stanford.edu/ai-index/global-vibrancy-tool>) |
| ch11-012 · 研究計畫投資額 (2024) | 撤回 | — | 獲選名單沒有歷年支付額，撤回由名單推算經費的主張。 | [src-332](<https://www.darpa.mil/news/2019/nonsurgical-brain-machine-interfaces>) |
| ch11-014 · 人機介面專利申請數 (2024) | 待補證據 | — | 專利族、申請與公開年度未拆分，缺可重現檢索式。 | [src-128](<https://www.wipo.int/>) |

## 第 13 章

| 原代碼、問題及期間 | 判定 | 採用代碼與期間 | 理由與限制 | 來源與線索 |
|---|---|---|---|---|
| ch13-005 · 媒體識讀課程覆蓋率 (2024) | 另用指標 | [ch13-027](../../data/statistics/ch13-cognitive-statistics.json) (2025/2026) | 114 學年度 41 所國中小獲基地學校補助。不能外推全國課程實施率。 | [src-369](<https://www.moe.gov.tw/News_Content.aspx?n=9E7AC85F1954DDA8&s=122831B533599EFA>) [src-340](<https://www.moe.gov.tw/News_Content.aspx?n=9E7AC85F1954DDA8&s=806FE1072B722C1E>) |
| ch13-006 · 內容農場每月原創篇數 (2024) | 待補證據 | — | IORG 觀察連結分享，國安局觀察訊息，均未提供按月、原創、去重文章數。 | [src-274](<https://iorg.tw/da/59>) [src-080](<https://iorg.tw/_ua/a/survey-2024>) [src-273](<https://www.nsb.gov.tw/zh/assets/documents/%E6%96%B0%E8%81%9E%E7%A8%BF/2024%E5%B9%B4%E4%B8%AD%E5%85%B1%E7%88%AD%E8%A8%8A%E5%82%B3%E6%95%A3%E6%85%8B%E6%A8%A3%E5%88%86%E6%9E%90%28%E5%A0%B1%E5%91%8A%E5%85%A8%E6%96%87%29-%E4%B8%AD%E6%96%87.pdf>) |
| ch13-007 · 合成政治內容事件 (2024-01) | 另用指標 | [ch13-024](../../data/statistics/ch13-cognitive-statistics.json) (2024)<br>[ch13-025](../../data/statistics/ch13-cognitive-statistics.json) (2024) | 沿用調查局分項立案件數，不能跨類加總為合成政治內容事件。 | [src-246](<https://en.tfc-taiwan.org.tw/en_tfc_286/>) [src-275](<https://nhrc-ws.cy.gov.tw/Download.ashx?n=6Ie654Gj5Lq65bel5pm65oWn55qE5Lq65qyK5rK755CG5oSP6KaL5pu4LnBkZg%3D%3D&u=LzAwMS9VcGxvYWQvNDM1L3JlbGZpbGUvMTIzNjIvNzU4OS8yMmY2YTE0Ny1iOGI3LTQ5YWUtYTYwYS1jNzcyYzZkZWYwOWIucGRm>) |
| ch13-009 · 假訊息抵抗力排名 (2024) | 撤回 | — | 原欄混合境外訊息出現頻率與社會抵抗力。撤回抵抗力排名，另見 ch13-012。 | [src-361](<https://digitalsocietyproject.org/data/>) [src-362](<https://digitalsocietyproject.org/wp-content/uploads/2026/03/DSP-Codebook-v8.pdf>) [src-342](<https://www.v-dem.net/data/the-v-dem-dataset/>) |
| ch13-012 · 受境外假訊息影響排名 (2024) | 限縮採用 | [ch13-012](../../data/statistics/ch13-cognitive-statistics.json) (2025) | 第 8 版逐年重算，2017–2025 年臺灣的頻率點估計均排第 1。限合格樣本，不宣稱真實排序、行為者或成效。 | [src-386](<https://digitalsocietyproject.org/wp-content/uploads/2026/03/DigitalSocietyProject-v8-CSV.zip>) [src-362](<https://digitalsocietyproject.org/wp-content/uploads/2026/03/DSP-Codebook-v8.pdf>) [src-361](<https://digitalsocietyproject.org/data/>) [src-342](<https://www.v-dem.net/data/the-v-dem-dataset/>) |
| ch13-014 · 選舉深偽素材數 (2024) | 待補證據 | — | 跨平台原件與轉傳缺共同編號。保留案件資料，停用獨立素材數。 | [src-275](<https://nhrc-ws.cy.gov.tw/Download.ashx?n=6Ie654Gj5Lq65bel5pm65oWn55qE5Lq65qyK5rK755CG5oSP6KaL5pu4LnBkZg%3D%3D&u=LzAwMS9VcGxvYWQvNDM1L3JlbGZpbGUvMTIzNjIvNzU4OS8yMmY2YTE0Ny1iOGI3LTQ5YWUtYTYwYS1jNzcyYzZkZWYwOWIucGRm>) [src-118](<https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/final/en-us/microsoft-brand/documents/MTAC-East-Asia-Report.pdf>) [src-246](<https://en.tfc-taiwan.org.tw/en_tfc_286/>) |
| ch13-016 · 平台累計移除網絡 (2024) | 另用指標 | [ch13-028](../../data/statistics/ch13-cognitive-statistics.json) (2017/2024-12-03) | Meta 揭露自 2017 年起至 2024 年 12 月公告，來源地為中國的網絡 11 個。未限定對臺，來源地亦不能證明指揮關係。 | [src-370](<https://about.fb.com/news/2024/12/2024-global-elections-meta-platforms/>) [src-344](<https://about.fb.com/news/2019/08/removing-cib-china/>) |
| ch13-018 · 唯一個人或組織數 (2025) | 另用指標 | [ch13-026](../../data/statistics/ch13-cognitive-statistics.json) (2026-01) | 沿用報告圖 8 的帳號欄，文字下界另列。帳號與唯一自然人或組織沒有一對一關係。 | [src-276](<https://dset.tw/wp-content/uploads/2026/01/The-Authoritarian-Gaze.pdf>) [src-239](<https://medium.com/doublethinklab/the-rise-of-ai-in-prc-influence-operations-nine-takeaways-from-the-golaxy-documents-2d6617a753e5>) [src-122](<https://www.vanderbilt.edu/national-security/2025/09/09/1500/>) |
| ch13-019 · 經濟脅迫事件 (2023) | 另用指標 | [ch13-029](../../data/statistics/ch13-cognitive-statistics.json) (2024-05-31) | 陸委會 2024 年 5 月聲明涉及 134 個品項，僅能描述一次措施的涵蓋範圍。 | [src-345](<https://ws.mac.gov.tw/001/Upload/297/relfile/8012/80254/f5813766-7bca-47ea-9fc1-4cac36c309f0.pdf>) |

## 第 14 章

| 原代碼、問題及期間 | 判定 | 採用代碼與期間 | 理由與限制 | 來源與線索 |
|---|---|---|---|---|
| ch14-001 · 安樂死或協助死亡法制涵蓋國家 (2024) | 撤回 | — | 比較表同列國家與州。未分法域、法律類型及生效日就合計，會重複計算。 | [src-346](<https://ppg.ly.gov.tw/ppg/SittingAttachment/download/2025060694/PPGB60500_4500_20969_1140623_0004.pdf>) |
| ch14-008 · 商業代孕法制涵蓋國家 (2024) | 撤回 | — | 國健署說明臺灣適用情形。海牙會議研究跨境親子關係，不提供全球商業代孕法律統計。 | [src-347](<https://www.hpa.gov.tw/Pages/Detail.aspx?nodeid=827&pid=4578>) [src-357](<https://www.hcch.net/en/governance/council-on-general-affairs/archive/2026-council/>) |

## 第 15 章

| 原代碼、問題及期間 | 判定 | 採用代碼與期間 | 理由與限制 | 來源與線索 |
|---|---|---|---|---|
| ch15-001 · 臺灣出口占全球半導體銷售比重 (2024) | 另用指標 | [ch15-011](../../data/statistics/ch15-international-statistics.json) (2024)<br>[ch15-013](../../data/statistics/ch15-international-statistics.json) (2025) | 採既有積體電路占臺灣出口比重。海關貨值不能除以全球全產品銷售額估市占率。 | [src-280](<https://service.mof.gov.tw/public/Data/statistic/trade/news/11412/11412_%E4%B8%AD%E6%96%87%E6%96%B0%E8%81%9E%E7%A8%BF%28%E6%9C%AC%E6%96%87%E5%8F%8A%E9%99%84%E8%A1%A8%29.pdf>) [src-281](<https://service.mof.gov.tw/public/Data/statistic/d3.js/demo/trade06/data.csv>) [src-283](<https://www.semiconductors.org/global-semiconductor-sales-increase-19-1-in-2024-double-digit-growth-projected-in-2025/>) [src-284](<https://www.semiconductors.org/global-annual-semiconductor-sales-increase-25-6-to-791-7-billion-in-2025/>) |
| ch15-004 · 對臺核准金額 (2024) | 撤回 | — | 核准、發價、履約與實支年份不同，撤回混合合計。 | [src-027](<https://www.dsca.mil/press-media/major-arms-sales>) [src-263](<https://www.president.gov.tw/File/Doc/52393eb8-f803-4606-ab06-6536d4208c54>) |
| ch15-006 · 情報合作程度 (2024) | 撤回 | — | 舊欄為定性推測，無可重算的年度指標。 | [src-086](<https://www.csis.org/analysis/taiwan-intelligence-sharing-and-us-policy>) |
| ch15-010 · 通行國家數 (2024) | 待補證據 | — | 未取得一致、可去重的跨國年度紀錄，保留缺值。 | [src-010](<https://amti.csis.org/>) |

## 四筆舊署名

編號沿用[舊英文底稿](../../references/legacy-en-review.json)，四筆均未恢復。

- [42](<https://project2049.net/wp-content/uploads/2018/06/chinese_anti_ship_ballistic_missile_asbm.pdf>) · 相關的 2009 年 Stokes 著作題名不同，僅作書目比對。
- 49 · 未找到出版者可同時確認 Bronk、舊題名與年份的紀錄。保留待查。
- [82](<https://carnegieendowment.org/research/2022/12/russias-wartime-cyber-operations-in-ukraine-military-impacts-influences-and-implications>) · Carnegie 的 2022-12-16 文章署名 Jon Bateman，Steven Feldstein 列於致謝，不能據此重建舊書目。
- [149](<https://www.cfr.org/task-force-reports/us-taiwan-relations-in-a-new-era>) · CFR 第 81 號報告（2023 年 6 月）列 Gordon 與 Mullen 為共同主席，Sacks 為計畫主任。未證實舊版的 Swaine 與 Carnegie 署名。
