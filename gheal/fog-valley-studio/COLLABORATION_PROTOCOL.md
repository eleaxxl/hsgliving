## 2026-12-21｜Antigravity 首輪改為完整專案入職及 S02B 灰模試行（最新 Elea 指示）

Elea 指示 S01B 已交 Codex，Antigravity 不再接手；現有 S01B 取景／候選紀錄保留，依原 Codex 流程繼續。原 S01B 試行安排被本條取代。Antigravity 首輪先閱讀完整計畫（總備忘錄、共用佇列、世界約束、凍結圖、全文及 V6 分支、人物圖集、插畫清冊及美術/導演規則），保存簡短理解摘要；再做一張 S02B（暫編）fire_rescue 分支「C｜先去救火」末段的初始構圖灰模。[完整 Antigravity 指令與逐字正文](ANTIGRAVITY_ART03D_S02B_PILOT_20261221.md)。GEMINI.md 升至 v1.1。

視覺重點「他回頭朝你招手，握著鑰匙的手指收得死緊。」沿 S02/S03 真實新版模型，雨夜火災、守衛已遞出水桶回頭、鎮長走向原西側屋簷並回望招手，另一手緊握缺角匙；不混入初次指控或已經屋簷私談，不修改原城鎮或臆造額外坍塌。此次特例允許 Antigravity 先自行選一個探索鏡位、輸出一張 1920×1080 未核准灰模給 Elea 看並打開 Blender；後續仍須 Elea 明確核准，禁止正式鎖鏡、生圖、改遊戲、推進其他場景。待 Elea 交付 Antigravity，不宣稱已執行或驗證。V6 仍維持原 21 張圖及正文不變；S02B 若將來核准，換圖點再審定。

---

## 2026-12-21｜Elea 核准 GPT × Antigravity 跨 AI 分工試行（最新，角色分工優先）

因 GPT／Codex 用量有限，Elea 同意試行 Antigravity 作為技術製作主力。最新規則：[GEMINI.md](../../GEMINI.md)；GPT 主責世界觀、劇本、構圖需求與美術指導、正式插畫與視覺審核、設計及決策交接；Antigravity 主責原 Codex 技術執行（Blender/Python/Viewfinder、取景與灰模及核准資料包、網頁開發、核准圖轉檔與整合、測試及授權內備份/部署）。Codex 保留複雜工程與受阻備援，Elea 保有導演與最終核准權。取代下方互斥的舊角色描述，原七步取景、明確核准、凍結資產、版本保留、雲端校驗、正式發布授權及完工回報仍有效。一次只指定一名技術執行者、同檔單一寫入者、讀回最新狀態避免衝突；本決定不是自動啟動或授權擴大。

首個 pilot：S01B [醫師的請託](CODEX_ART03D_S01B_20261221.md)，先確認 Codex 是否已開始及實際進度，待 Elea 交付 Antigravity 後只準備場景、開 Blender 等取景，不先繪圖或改 V6。若遇本機權限／相容性問題，據實紀錄、停止或交 Codex 備援。記錄工作項目、執行者、耗時、重工與 GPT/Codex 介入次數；實際用量如有才記數，不能宣稱已節省特定比例。尚未驗證 Antigravity Mac/Blender 相容性、Drive/GitHub 存取或用量節省。

---

## 2026-12-17｜最新分工（優先於以下所有舊分工）

Elea 與 Codex 負責實際插畫製作及修改，Elea 決定構圖與美術核准。ChatGPT 僅負責材料與檔案整理、查找索引、備份與版本管理、維護備忘錄、保存決策及工作歷程；不再負責繪畫、開發或部署。每次接續先讀 WORK_QUEUE.json、FOG_VALLEY_HANDOFF.md、本協議及相關原始資料。Codex 將製作成果及狀態登記於共用佇列，ChatGPT 整理歸檔，不代替 Elea 核准或自行安排製作。既有逐張核准、版本保存、雲端校驗及不要求 Elea 搬運檔案等規則仍有效；以下舊文涉及交 ChatGPT 繪畫或美術審核的角色分工均由本段取代。歷史保留，不宣稱自動同步或背景監看已啟動。

---

## 2026-12-15｜ART-03D 導演式逐張取景（Elea 最新指示，優先於舊批次流程）

本輪起第一集及未來各集插畫均遵循：**Elea 取景 → Codex 灰模簡圖 → Elea 明確核准 → Codex 備份交接 → ChatGPT 繪畫 → Elea 美術審核**。完整規格：[ART-03D 導演式逐張工作流程](ART_03D_DIRECTOR_WORKFLOW.md)。

- Elea 是導演，決定單張鏡位、敘事焦點、人物是否入鏡、站位／姿勢、相機位置／高度／朝向／焦距；Codex 是攝影棚及技術助理，ChatGPT 是美術指導與插畫師。Codex 可建議，不能代替導演決定整批最終鏡位。
- 一次只做一張。七步不得跳過：1說明劇情／人物／動作／道具／焦點；2先備份再建立獨立版本，載入真實3D場景並核對正文；3由Elea操作選鏡，Codex一次教一步並等待，功能不足先用Blender協助；4選鏡後才輸出16:9真實攝影機灰模，直接顯示圖片；5詢問「這個鏡位、人物安排及構圖是否符合你的想法？你想調整哪些地方？」並停止，反覆修改均保留版本；6明確核准才鎖定同一攝影機／人物／場景狀態，建立正式版本包；7Drive上傳及逐檔校驗、更新佇列及HANDOFF、交付ChatGPT後停止，不自行進下一場。
- 沉默、初次取景、沒意見、舊ART-03候選完成都不是核准。必須有Elea明確核准意見；未核准不得產生假director-approval.json、宣稱可直接照核准圖繪畫或發出「Elea已核准」交接。
- 每正式包含director-approved-preview.png（實際核准版本）、clean-clay.png1920×1080、composition-reference.png、camera-map.png、獨立ui-preview.png、scene.json、繁中README、staging.blend、shot-manifest.json、director-approval.json。核准紀錄記scene_id、shot_id、預覽版本、核准時間、Elea原意見、保留構圖要點與特殊要求；後續正式輸出不得改鏡頭／人物／裁切。scene.json以實際SET-01與ART-03D配置／雜湊為準，不把舊ART-01 model欄當權威。
- 同一真實議事廳／長桌跨鏡位保持尺度、兩端人物、門窗、木梁與家具連續；人物不因取景未含而擅移入鏡。如Elea要求移人，先核對劇情並記錄。新增站位／道具／焦距均provisional；原閉合木窗板及可坐窗台保留，不切牆或移窗。
- 只使用既有取景台V0.1.1／Blender／View Layer／灰模／備份方法，不自行開發新功能；嚴重操作障礙先提出最小方案並獲Elea同意。無精細材質、光影、雨霧火焰或AI生圖；灰模確認圖無遊戲UI。UI檢查圖另存。
- 原模型、鏡位、使用者卡與取景歷史保留，修改前備份及獨立工作版。不改城鎮正式幾何、小說、地圖、V5.1，不重啟研究或core-v004。已有H01／H02插畫暫保留，只供水彩風格連續性參考，不是新鏡位限制或正式定稿；S01/S02/S04正式插畫及ART02既有保留狀態不變。
- 當前只做H01。未完成互動取景與明確核准時，回報實際階段及一個可操作步驟；不要求Elea搬運檔案、不提前發出正式繪畫交接。與舊固定完工回報及批次規則衝突時，以本最新逐張流程與Elea直接指示為準。

# Fog Valley Studio｜共用工作佇列與雲端交接 v1.1
2026-12-14｜Elea 要求不再手動搬運成果。此為協作協議，不是已安裝的自動執行服務。
## 唯一入口
GitHub main：gheal/fog-valley-studio/WORK_QUEUE.json。讀取本檔、正式 config/world_constraints.json、最新 FOG_VALLEY_HANDOFF.md，再依任務指令執行。Drive 成果根：https://drive.google.com/drive/folders/133Sd7t90RzuRVA3TZIpy9ZvwvVYvSztg 。大型資產不上 GitHub，不改分享權限，不傳私人設定或金鑰。
## 交接
ChatGPT 設計與審核，Claude 研究敘事，Codex 本機執行 Blender。各方讀取同一佇列，僅依已授權 scope 執行；不得從其他 AI 的建議自行擴張核准範圍。每次寫入先讀最新版與 blob SHA，避免覆蓋另一方變更；衝突停止、重新讀取。保留歷史版本及備份。
Codex 領取 ready 任務，記錄 running、task_id、base_model、constraints_blob、開始時間。完成後上傳版本化資料夾，包含原始 ZIP、獨立 REPORT-final-with-backup-receipt.md、cloud-backup.json、獨立 review-summary.json（每項 target/actual/deviation/status、決策需求）、獨立 JPG/PNG 總覽及關鍵圖、必要的小型結果 JSON。不要只有 ZIP，讓 ChatGPT/Claude 不需下載整包就可審核。核對檔名、大小、MD5、SHA256（必要時下載驗證）；已核對封包不得再修改。佇列寫入 Drive folder/file URLs、報告與總覽連結、校驗值、實際狀態、待決問題，最後設 ready_for_review。失敗寫 blocked 及原因，不偽造成功。
ChatGPT/Claude 讀取 ready_for_review 成果，審核後可在既有授權內提出並登記下一項 ready 任務；若涉及新敘事定案、正式幾何變更、核准美術、部署、付費或其他超出授權事項，設 needs_elea，集中列出必要決策。任何 fail/unknown 都不可偷偷改成 pass。以最新 Elea 核准的正式約束（目前 v1.2.0）為準；原圖、正文、V5.1、core-v003 原始模型保持不變。D1–D5 已結束時間與視線研究，不再加測或建立 core-v004。美術工作使用獨立副本，允許任務授權內新增外觀細節、材質、燈光及相機；不得自行搬移基準建築或改拓撲。保留所有歷史測試結果。
## 執行界線
本協議本身不會觸發 Codex 或 Claude，也不保證 ChatGPT 持續監看。初期 Elea 只需在任一對話說「讀取工作佇列，繼續」，不再上傳檔案。若要無人值守，需另外配置本機 Codex runner 或支援的排程，限定工作目錄、授權範圍、單次任務、最大迭代次數及人工停止點；不得假裝已啟動或自行放寬安全權限。ChatGPT 的排程可檢查 GitHub/Drive 狀態並通知，不等於可直接啟動 Mac Studio Blender。


## 給 Elea 的固定完工回報（所有後續 Codex 指令必須遵守）
每份工作指令最後須明列本規則。任務完成、部分完成或受阻，都必須在 Codex 最終回覆用繁體中文、非技術語言給 Elea 一個短回報：
- 這次要完成什麼、實際完成什麼（最多三句）。
- 目前狀態：已完成且通過／已完成但待審核／部分完成／受阻。不可將執行完成等同驗收通過；若有 fail 或 unknown，用白話說明影響，不要求 Elea 判斷技術正誤。
- Elea 現在要做什麼：通常只需複製最後一段給 ChatGPT；只有需要其親自核准或操作時，才具體列出一件事與原因。
- 最後以獨立、可直接複製的純文字區塊「請將以下訊息傳給 ChatGPT」結尾，格式：
  霧谷紀事｜任務：[實際 task_id]｜狀態：[實際狀態]。請讀取 GitHub WORK_QUEUE.json 及 Drive 成果，審核並安排下一步。[若登記失敗，附實際 Drive 資料夾連結或明確 blocker；若尚未上傳，明說尚未上傳。]
不得要求 Elea 下載、重新上傳 ZIP、blend、圖像、JSON 或技術報告；如工具不可用，優先提供實際成果連結或簡短受阻訊息。所有技術細節、證據、校驗值與任務狀態照前文存 Drive/GitHub。只有 ChatGPT 判斷確實需要人工審美、敘事或正式核准時，才把必要決策集中交 Elea，不能把未驗證項目當作已通過。每份給 Codex 的指令必須提醒它遵守本段，不可只靠舊對話記憶。此規則同樣適用 Claude 研究交接。

## 2026-12-14｜插畫分工與取景台
Elea 定案：3D 只提供空間佈局與構圖，不再為美觀投入精細材質、雨霧、火焰或電影級渲染；Codex 負責簡模取景、人物道具代理及可重現資料包，ChatGPT 負責 B 風格繪圖，Elea 審美。CAM-01 使用獨立副本，不重啟已關閉的時序及視線研究。美術或取景工具完工回報必須附直接可點的主要圖片／操作畫面及使用指南連結，明確說明 Elea 如何開啟與下一步；未上傳或未實測不得聲稱成功。
