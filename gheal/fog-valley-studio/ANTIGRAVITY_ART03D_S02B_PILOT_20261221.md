# Antigravity 首次試行｜ART-03D S02B：火場中的招手（暫編）

2026-12-21｜Elea 已將 S01B 交給 Codex，Antigravity 不得接手或修改該場景。首輪改為先理解完整專案，再獨立試作一張 S02B 灰模。停在首次未核准預覽，不製作正式插畫、不改 V6。

## 1. 先讀懂整個計畫（不是只讀本張指令）

在 hsgliving 工作區同步 latest main，保留未提交工作；用根目錄 GEMINI.md 作執行規則。先閱讀並建立專案全貌：
- `gheal/FOG_VALLEY_HANDOFF.md`：完整總體備忘錄（由最新到歷史，區分已核准／候選／被取代決策）。
- `gheal/fog-valley-studio/WORK_QUEUE.json`、`COLLABORATION_PROTOCOL.md`、`ART_03D_DIRECTOR_WORKFLOW.md`：全部工作階段、導演取景與核准制度、原始資料保護及交接。
- `gheal/fog-valley-studio/config/world_constraints.json`、`plan/v002/town_plan_v002.json`：城鎮空間、比例、地標、建築與道具約束，分辨凍結與 provisional。
- `gheal/fog-valley-episode-1-fulltext.md` 全文、`gheal/fog-valley-episode-1-v6-silent-preview.html` 完整正文與分支：理解第一集角色、事件時序、四個秘密與分支之間的關聯，現有 V6 才是遊戲映射依據。
- `gheal/fog-valley-studio/ILLUSTRATION_MANIFEST.json`、`EP01_V6_PREVIEW_INTEGRATION.json`、`ASSET_INVENTORY_20261220.md`、`ILLUSTRATION_MANAGEMENT.md`：全部場景清冊、既有核准圖與候選、美術風格、切圖位置和版本狀態。查閱人物肖像圖集 V1.0 的 ART_BIBLE／characters.json、現有核准人物與相鄰定稿圖，按備忘錄索引和本機/Drive 實際檔案定位，缺項明記。
- S02 與 S03 的専用前置：`CODEX_ART03D_S02_RETAKE_20261220.md`、`CODEX_ART03D_S03_RETAKE_20261221.md`，以及兩張正式圖和真實取景記錄。依最新授權，不執行文件中的歷史「開始」指令。

先保存一份精簡專案理解摘要（project-understanding.md）：整體故事及重要線索、固定世界/人物、3D 取景流程、V6/資產狀態、角色分工與當前任務；列出讀取版本和無法驗證的項目。若關鍵資料缺失，不猜測，不重建整個城鎮；回報阻礙。其餘讀懂後直接進入本張灰模，不必等待額外批准。

## 2. 對應正文（V6.0 fire_rescue，C｜先去救火）

「救火的人還在裡面，現在要先吵這個？」老倉丁吼了一聲。

你沒答話。

你扯過旁邊一個人的水桶，衝向側門。

一根焦黑的屋樑從高處落下，砸在離你半丈遠的泥水裡。有人罵了聲髒話，拉住你的衣領。

「別進去！搬麥子的都從後頭撤了！」

你把水桶遞給後排的搬運工，回頭時，鎮長已經往屋簷走。

他回頭朝你招手，握著鑰匙的手指收得死緊。

**視覺敘事焦點：最後一段「他回頭朝你招手，握著鑰匙的手指收得死緊。」** 這張不是 S02 鎮長舉匙當眾指控，也不是 S03 屋簷下已開始私談。畫面在兩者之間；不要把前後動作做成一張同時發生的拼貼。

## 3. 使用既有模型、透視與敘事時刻

- 本機專案根目錄依最新備忘錄為 `/Users/elealai/Documents/Codex/2026-12-14/files-mentioned-by-the-user-fog/`。確認實際路徑、Blender 4.5.17 LTS／Viewfinder V0.1.1、來源雜湊。
- TOWN-02 v002 主檔 `TOWN-02/fog-valley-town-v002.blend` SHA256 `555ac0bd80d4e065ce5d84eb3ad2819c377462a4cb48e74982300e8e62da4f81`。以 S02 實際火場工作檔 `ART-03D/S02/S02-director-town-v002-v001.blend`（記錄 SHA256 `5e3af54f3128df2cd6f81bc9496eb37f2add6e1353d743cd532dd61c6f9e6fe8`）或經核對的 `ART-03D/S02/S02-preview-v002/staging.blend` 為起點。對照 S03 原西側屋簷與工作檔 `ART-03D/S03/S03-director-town-v002-v001.blend`（記錄 SHA256 `0a2afb163fd4fec00482416c0971d5522c9234ccf861aec95eda21f7b06aef1f`）。只建立獨立 `ART-03D/S02B/S02B-director-town-v002-v001.blend`（同名遞增），不得覆寫任何來源或修改 S01B。
- S02 定稿 https://drive.google.com/file/d/1yMbCv0hzoZNGQg-1eLFGWaAt4Zaw8niL/view?usp=drivesdk；S03 定稿 https://drive.google.com/file/d/1mfy196Tby1ShqR6YD5oY1k5RllsF9EdZ/view?usp=drivesdk 。兩圖的守衛、鎮長、披風與徽章、煙灰及鑰匙連續，使用既有代理與固定角色母圖。
- 既有凍結空地中心 (0,0) 28×16m、糧倉中心 (0,-14) 30×12m、側門節點 (13,-20.5)，井 (11,6)、西側屋簷凍結中心 (-12.5,0)；實際已核驗 S03 屋簷模型區域 x=-17.5..-14、y=-5..5。以現有幾何核對可見關係，禁止搬屋、改門、改路來配鏡頭。側門與屋簷不同位置，若無法同時清楚入鏡，優先最後一段的鎮長招手，不強求全部事件入鏡。
- 當下仍是雨夜、火災進行中，剛有一根焦黑屋樑砸落泥水。只用可逆、獨立的落梁代理表示已發生事件，不改整座建築幾何、不推定額外坍塌。水桶、傳水群眾、搬運工均沿既有模型；不得畫火災起因或後文秘密。
- 守衛剛遞出水桶給後排搬運工，轉頭望向鎮長，此刻不再搶桶衝門、也沒有持缺角鑰匙。鎮長朝原西側屋簷走，身體朝屋簷方向、上身或頭回望守衛；一手招喚，另一手緊握原缺角側門鐵鑰匙，手指收緊（招手／持匙左右手若無原文固定，以既有模型及自然姿勢決定並記錄）。不要把他畫成再次對峙舉匙。老倉丁、傳水群眾在火場背景即可，不強求入鏡；不畫米拉或艾倫救援線索。
- **初始構圖提案（讓 Antigravity 自行試作，不是鎖定鏡位）：** 可用守衛背側肩後或中景，引導視線穿過濕地、人群或桶，落在正回頭招手的鎮長；鑰匙、兩個角色的關係要清楚，屋簷方向要有可讀空間線索。攝影角度、焦距和人物實際位置按模型自行提出一組；若有更佳方案可選一組並記錄理由。保留 16:9，無介面遮罩、無文字、無正式繪畫或雨火特效。

## 4. 只交一張灰模，讓 Elea 檢視

本次特例：Elea 明確要求**先試一張灰模**，因此可自行選一個初始探索鏡位並直接輸出一張 1920×1080 Workbench 灰模，不必等 Elea 先取景；這只是未核准構圖試案，後續仍遵循 Elea 導演流程。

1. 備份；實際重開場景檔，核對來源 SHA256 不變、原建築尺度／物件座標、人物接地、火場時序、兩人及道具可獨立調整、招手與持匙姿勢、相機朝向與焦距、Viewfinder 可操作。
2. 保存 `ART-03D/S02B/S02B-preview-v001/`（若已有則版本遞增）內的 `clean-clay.png`、`staging.blend`、`scene.json`（真實相機位置／矩陣／焦距／人物姿態／道具及來源）、`environment-check.json`、`project-understanding.md`、校驗清單。只一張構圖試案，不為比較批次生多張。
3. 實際展示灰模讓 Elea 直接看到；開啟 Blender／Viewfinder 供後續自由取景。若可用既有 Drive 交接位置，依既有權限備份並附實際可點預覽、檔案連結；不能上傳則明示，禁止偽造。報告只用簡短繁中，登記執行者與進度及用量觀察，等待 Elea 的構圖意見。
4. 不建立 director-approval.json、不鎖正式鏡位、不畫插畫、不歸入定稿、不改 V6、劇情、既有清冊、不進其他場景。S01B 由 Codex 獨立處理，不重做。將來若正式核准，僅建議 fire_rescue 自末段（零起算 6）切換 S02B，實際換圖點另議。

