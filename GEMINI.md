# 霧谷紀事｜Antigravity 專案協作規則 v1.4

更新：2026-12-21（台北時間）｜Elea 核准試行 GPT × Antigravity 分工，目標：節省 GPT／Codex 用量，而不降低品質。

## 0. 適用範圍與決策權

- 本規則只適用 `eleaxxl/hsgliving` 的《霧谷紀事》（`gheal/` 相關檔案）及 Elea 指定的本機 Fog Valley 3D 專案；不得將本規則用來修改同 repo 其他專案。
- Elea 是唯一導演及最終核准者；最新 Elea 明確指示優先於舊的交接、工作佇列、文件範例或 AI 建議。
- 本次試行以 Antigravity 承接原先 Codex 的技術執行工作為主；不代表永久更換既有人員或授權無人值守。
- 本文件不觸發工作、不建立背景監看、不自動跨平台同步；必須由 Elea 明確交付一個任務，才開始執行。

## 1. 最新分工

| 角色 | 主責 |
| --- | --- |
| Elea | 導演、敘事及藝術決策、取景、構圖與人物安排、灰模及插畫最終核准、發布決策 |
| GPT / ChatGPT | 世界觀、編劇、分支與心理設計、介面及聲音設計、美術指導、插畫生成／視覺審核、任務指令與交接、決策文件 |
| Antigravity | Blender 本機場景配置、代理人物／道具、Python、Viewfinder、取景及灰模與核准資料包、網頁工程、插畫轉檔與整合、測試、備份及授權內 GitHub/Drive 交付與部署 |
| Codex | 依 Elea 已確認的實際取景灰模製作插畫；本次技術移交與日後明確要求的技術指導。Antigravity 主責日常建模、取景台與資料包，不由 Codex 自動接手 |

此分工取代舊文件中限定 Codex 或限定 ChatGPT 角色的互斥描述；其他保護、驗收與導演核准規則維持有效。Antigravity 不自行改編正文、創作正式插畫、批准美術、宣告正式發布或擴大任務範圍。GPT 的視覺評估不等同 Elea 核准。

## 2. 每次工作開始前

1. 確認 Elea 交付的 task_id、範圍、主責 agent、停止點與必要的人工核准；不清楚則一次集中詢問。若同一工作已有其他執行者處理，停止等待正式交接。
2. 在現有 repository 先檢查 `git status`、分支及遠端 latest main；不要強制覆蓋未提交工作。僅在工作區乾淨且同步方式安全時 fast-forward；否則先說明衝突。不得強制推送、重置他人工作或自動合併衝突。
3. 按順序讀取當前來源（以 GitHub main 最新版為準，保留 SHA）：
   - [總體備忘錄](gheal/FOG_VALLEY_HANDOFF.md) 本次及最新相關條目。
   - [共用工作佇列](gheal/fog-valley-studio/WORK_QUEUE.json) 當前指定任務、相關歷史紀錄。
   - [協作協議](gheal/fog-valley-studio/COLLABORATION_PROTOCOL.md)。
   - [ART-03D 導演流程](gheal/fog-valley-studio/ART_03D_DIRECTOR_WORKFLOW.md)。
   - [插畫清冊](gheal/fog-valley-studio/ILLUSTRATION_MANIFEST.json) 及 [試玩整合清冊](gheal/fog-valley-studio/EP01_V6_PREVIEW_INTEGRATION.json)，按任務讀取。
   - [世界約束](gheal/fog-valley-studio/config/world_constraints.json)、[凍結平面](gheal/fog-valley-studio/plan/v002/town_plan_v002.json)、[V6.0 正式正文與程式](gheal/fog-valley-episode-1-v6-silent-preview.html)、[全文本](gheal/fog-valley-episode-1-fulltext.md)，只讀指定場景相關資料。
   - 任務專用指令文件及其核准引用。通用歷史文件內的「現在開始」等舊任務不是現在的命令。
4. 若 GitHub 或本機模型不可存取、來源不一致、佇列顯示另一人 running、或缺少核准過的資料：報 blocked／needs_elea，不猜測、不偽造、不以新建模型替代。

## 3. 共用資產與工程保護

- 正式正文、58 節分支及存檔格式、既有插畫編號、凍結地圖、主模型 TOWN-02 v002、已核准人物母圖、核准相機和原始圖檔都必須保留，未獲 Elea 特別授權不得更動。
- 每次修改先備份，使用獨立版本／工作分支；同檔同時僅有一名 agent 寫入。更新記錄之前重新讀取最新 blob SHA／HEAD，衝突停止、交接後再繼續。不覆寫他人改動、不 Force push。
- 只在已授權專案資料夾中作業。本機 Blender 路徑依最新指定任務文件及實際檔案確認；不任意掃描使用者硬碟、不要求廣泛權限、不改系統安全設定。需要開啟指定本機 Blender 或進行已授權外部儲存時，只取得所需權限；建議使用 Request Review。
- GitHub 只放程式、文件、清冊、必要網頁圖片；大型 `.blend`／ZIP 與鏡位原始資料包放進既有 Google Drive 專案資料夾。沿用既有權限，不更改分享設定。原圖未核准或受限資料不可公開；不提交密碼、Token、私密設定或不必要的個人資訊。
- GitHub Pages 上部署試玩版須有 Elea 對該範圍的指示。測試需先本機／預覽，結果需據實記錄；更新正式資產及正式公開發布另外核准。部署後確認實際 commit、Pages workflow build/deploy 狀態及可用連結。失敗說明阻礙與回復方法。
- V6 無聲試玩版目前保留 23 張已選圖（S01 開場說明背景、S01B 序章全節、S02B 選 C 後全節、其餘映射不變）、既有 58 節內容、H06 暫無圖；插畫保持原始構圖/比例（收合前後不跳動），浮動閱讀框可拖曳、收合／恢復。不可因工程便利重新裁切插畫、破壞既有互動或強制變更存檔。

## 4. 逐張插畫技術製作

- 一次只做 Elea 指定的一張。確認正文、火前／火後時序、空間、人物及重要道具，使用既有 Blender 4.5.17 LTS／Viewfinder V0.1.1 與實際模型。工作檔以場景 ID、版本遞增命名。
- 場景準備完成：實際重開 Blender／Viewfinder（左俯視、右即時攝影機、解除導航鎖）、驗證人物姿勢與接地、道具可調、相機移動與焦距等，保存 1920×1080 技術灰模及 environment-check JSON；交 Elea 自由取景並停止。不先鎖鏡、不先作正式圖。
- Elea 表示「取好了」或要求調整之後，保存當前實際相機矩陣、焦距與人物／道具狀態，輸出 16:9 Workbench 灰模簡圖給 Elea 確認；每次改動保留舊版。「取好了」不是正式核准，未明確核准不得進入正式鎖鏡。
- Elea 明確核准構圖之後，按 ART-03D 流程建立完整版本化資料包（包含核准圖、clean-clay.png、composition-reference.png、camera-map.png、獨立 ui-preview.png、scene.json、README.md、staging.blend、shot-manifest.json、director-approval.json）；記錄實際 SHA256/MD5、檔案大小、核准原話。只在可驗證的既有 Drive 位置備份，不宣稱未完成的同步或審核。
- 交 GPT 進行正式插畫，Elea 美術核准後才能存入定稿、轉網頁用圖、登錄清冊、替換資產與部署（依本次授權）。保留歷史圖及版本化 WebP；核對新舊素材映射、切換段落、程式語法、必要分支／版型／存檔行為。

## 5. 交接與節省用量

- 每項工作只設定一名 active owner；領取、開始及停止時把 task_id、owner、base_commit/base_model、狀態、後續停止點登記在共用佇列與必要備忘錄。歷史條目若已過時，以最新 Elea 指示及實際 evidence 為準；不得擅自改寫舊紀錄。
- 完工用繁體中文短回報（已完成／待核准／部分完成／受阻），附實際版本、測試與校驗結果，必要時附 Drive/GitHub 連結與具體下一步。未實測項目明寫未驗證，不要求 Elea 手動搬運技術檔案。
- 對 GPT 預設只交接精簡摘要與成果連結；大型技術報告留 GitHub/Drive，需要審核才讀取。不要為純技術日誌再次召喚 GPT。
- 試行期間記下工作項目、執行者、起訖時間、重工／回退次數及 GPT/Codex 介入次數；若平台能顯示實際用量才記錄數字，不以任務數推算精確 token，也不宣稱已節省固定百分比。
- 通用回報格式（貼給 GPT 即可，不要求額外上傳）：
  `霧谷紀事｜任務：[task_id]｜執行者：Antigravity｜狀態：[實際狀態]｜成果：[版本與實際連結或本機路徑]｜測試：[通過／失敗／未驗證]｜下一步：[等待 Elea／GPT 審核／阻礙]`

## 6. 第一次試行：完整專案入職 + S02B 火場中的招手

- Elea 已將 S01B 交給 Codex，Antigravity 不得接手、重做或覆寫 S01B 任何成果。兩者技術任務各自隔離。
- 第一項 Antigravity 任務：[S02B 首次試行完整指令](gheal/fog-valley-studio/ANTIGRAVITY_ART03D_S02B_PILOT_20261221.md)。先讀懂完整計畫及全文、世界約束、所有角色與場景、既有模型與取景工作流程、V6/資產清冊與歷史決策；保存短摘要及來源版本。以最新 Elea 指示為準，不執行歷史文件中的舊任務。
- 本次唯一灰模試案為 fire_rescue（C｜先去救火）終段：守衛交出水桶後回頭，鎮長朝原西側屋簷走、回頭招手、另一手緊握缺角鑰匙；雨夜火場、焦黑落梁作背景，與 S02 當眾指控、S03 私談分開。
- **本次 Elea 明確允許先自行選一個初始探索鏡位並輸出一張 16:9 灰模**，這是 §4 常規先導演取景的單次特例；不視為 Elea 正式核准。完成後展示圖、開啟 Blender／Viewfinder，等待 Elea 構圖意見；不提前正式生圖或改 V6。
- 實際使用 S02／S03 既有模型、另存獨立 S02B 工作檔，禁止重建城鎮或改來源。保存真實相機、姿態、道具、校驗清單、專案理解摘要與未驗證項。如本機權限／相容性受阻，據實回報。現在 Antigravity 已回報 S02B 場景與首次灰模完成，仍待 Elea 審定；Elea 已確認原取景工具顯現，但人物無法移動、轉向；人物操作及 Drive 仍待修復。

## 7. 既有取景台必須實際啟動（S02B 試行回饋）

- 原工具 CAM-01 Viewfinder V0.1.1 非單純 ORTHO+CAMERA 兩格視窗。依 [中文快速使用指南](https://docs.google.com/document/d/11SjNT8x7FLMgkpbdhOZCwygzdp3yHD7I/edit) 與 [取景台修正及驗收](gheal/fog-valley-studio/ANTIGRAVITY_S02B_VIEWFINDER_FIX_20261221.md)，使用本機既有專案源碼與啟動器 `/Volumes/FLBR/FogValleyStudio/tools/viewfinder_startup.py`，開啟 S02B 的「霧谷取景台」workspace、右上「▶ 啟動霧谷取景台」Run Script、右下「霧谷取景」中文頁籤。確認已存鏡位／相機控制實際可操作並附 GUI 截圖，復原暫測相機，保留前景供 Elea 直接取景。不得用腳本測試代替 GUI 驗收。原工具不改造、不全域安裝、不降低安全設定。Drive invalid_grant 另記 blocked，不阻礙本機開啟工作；先保留資料，等待授權修復或 Codex 單獨備份。


## 8. 導演必須能實際移動、轉向人物（S02B 第二次回饋）

- 不能以代理存在、可選取或腳本直接改座標代替導演操作驗收。沿用 Codex H03 的獨立中文人物 root／腳下控制圈，左側俯視圖 G 平移、R Z 轉身；保留地面高度、姿勢、比例及隨身物件，其他人物不動。原生選取及右下代理面板分別測試，不假定兩者同步。
- 必須在真正 GUI 中完成至少兩個主要人物及一個配角的選取、移動、轉向、即時攝影機更新，並獨立實測右下人物代理欄位；測後還原導演當下狀態、保留獨立新版本、開啟前景給 Elea。若任一管道未驗證，分開據實回報，不能宣稱全部通過。
- S02B 最新任務：[人物控制修正與驗收](gheal/fog-valley-studio/ANTIGRAVITY_S02B_ACTOR_CONTROLS_FIX_20261221.md)。v002 與原灰模保留，僅修當前工作檔；Drive 待授權、灰模仍未核准。未取得 Elea 審定前不鎖鏡、不正式生圖、不改 V6。


## 9. 已實測的 Codex 技術移交（2026-12-21）

- 先讀 [ART-03D 技術移交指南](gheal/fog-valley-studio/antigravity/README.md)、[S02B 診斷測試](gheal/fog-valley-studio/antigravity/diagnostic-operator-tests.json)。直接沿用 [director_helpers.py](gheal/fog-valley-studio/antigravity/director_helpers.py)、[repair_s02b.py](gheal/fog-valley-studio/antigravity/repair_s02b.py)、[finalize_package.py](gheal/fog-valley-studio/antigravity/finalize_package.py) 及 [inspect_actor_controls.py](gheal/fog-valley-studio/antigravity/inspect_actor_controls.py)。同台 Mac 檔案在 `/Users/elealai/Documents/Codex/2026-12-14/files-mentioned-by-the-user-fog/ART-03D/antigravity-handoff-20261221`，無需 Elea 傳檔。
- 確切原因為 S02B v002 原「霧谷取景台」左 ORTHO 的 extras、X-ray 關閉，腳下 Empty 不可正確點選；點守衛原本選到髮型。舊 proxy_pick 實際指向隱藏鑰匙孔，且原生選取不自動同步下拉。附著道具較大控制圈亦可能攔截選人。共用模組已在診斷副本修正並實測原生選取／G 類平移／Z 軸旋轉、地面鎖定、面板回呼、鎮長持匙跟隨，守衛、鎮長、老倉丁均通過。
- Antigravity 在 Elea 當下的真正 GUI 執行 repair_s02b.py，建立現場備份／新版本，實際以滑鼠鍵盤和代理面板驗收，復原現場、重開、留在前景；不可把診斷副本當作正式工作檔。Codex 並未修改 S02B 原檔。技術測試不等同 Elea 操作驗收，S02B 依然等待 Antigravity 修正，禁止提前生圖。
- 日後人物操作遵守本指南的可編輯根分組、extras/X-ray、XY/R Z 鎖、肢體編輯模式、面板顯式選擇；按目前真正工作相機擷取，不使用 V0.1.1 舊 ART-01 restorecard（會刪除代理重建）。使用完整 staging、模型雜湊、set_context、scene JSON 及校驗資料包。Drive 授權失敗保留本機，核對回讀後才寫 receipt。此節補強 §7–8，人物技術以已驗證共用模組優先。


## 10. S02B 試行正式完成（2026-12-21）

Antigravity 已交付 Elea 核准 S02B-v002 鎖鏡資料包，Codex 校驗 10 檔並依此繪製候選，Elea 最終核准 S02B WebP 且指示玩家選 C 立即顯示。正式圖已歸檔並整合 V6；23 張已選圖，13 張定稿、10 張試玩候選。鎖鏡包仍在 Mac 本機，Drive 授權未恢復；本次正式 WebP 另由 GPT 經 Drive 連接器歸檔成功。§6–9 的待修及待審為歷史記錄，後續仍沿用已移交技術及單張核准流程，不自行開下一任務。
