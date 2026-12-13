> **2026-12-14｜P0 地圖原圖來源補登**：兩個交接指定檔名的 PNG 已從 ChatGPT 工作檔案取出、開圖核對主要方位，原樣上傳 [05｜地圖圖集](https://drive.google.com/drive/folders/1fC0i_qkqhUeeNG_zJo0UNvDZ8jyaAd9w)。城鎮圖 [霧谷鎮_城鎮地圖.png](https://drive.google.com/file/d/1kJq32ZYKEmQswYRpv3VCJUXn3X0YDk99/view) 1448×1086，4007517 bytes，SHA256 d6b168f4b5aa61ee5c2a6d59b6809257ecfea356c951309f94e47337b2d57c56；[復古糧倉平面圖與正門標示.png](https://drive.google.com/file/d/18Udh39d9N6wyY_ZwsC0K8QSO9roalnj5/view) 1916×821，2707620 bytes，SHA256 a00b8c7a380eecef0a14dcefa91720a479740d951c738f3f48a06917dd3ef732。SHA256 為上傳前本機原檔值；生成 ID 未能從 PNG 獨立驗證。城鎮圖與 Elea 12/13 提供的「城鎮地圖：霧谷鎮（詳圖）」截圖不是逐像素相同版本，應由 Elea 確認哪張為最終幾何基準，勿自行混用；平面圖非實際比例，正文門閂損壞不等同門板破壞。下載到 FogValleyStudio/references/maps/ 並核對 hash；未確認城鎮版本前不得鎖定幾何。Mac 本機尚未下載或建模。

# Fog Valley Studio｜3D 美術工作站 V1.0
日期：2026-12-14
狀態：規劃完成，尚未在 Mac Studio 安裝或執行。由 Elea 核准後開工。
## 目標與範圍
3D 是空間與鏡位權威，2D 是最終畫風；不改現行 V5.1 HTML、58 節點、11 決策、44 選項及存檔。暫停其餘插畫直接生成。三張已核准暗色母圖保留：https://drive.google.com/drive/folders/1tJMtf1NBwxNZ_BtGB8mZA2Ir4GiCuzTy 。人物圖集與地圖依 FOG_VALLEY_HANDOFF.md 最新定稿，不使用舊錯圖。
## Mac Studio 開工前
先唯讀檢查 macOS、晶片、RAM、可用空間、Blender 版本及執行檔、Codex CLI/app、uv、外接磁碟掛載點。不得假設磁碟名稱，不得格式化、刪除或改動其他專案。與 Elea 確認實際工作根目錄，建議 /Volumes/<已確認磁碟>/FogValleyStudio；大型 blend、材質、渲染均放外接磁碟，Git 工作樹可另設。若 Blender 未安裝，從 https://www.blender.org/download/ 選與硬體相容的穩定版本，確認再安裝。先使用 bpy 和背景命令，不依賴 MCP。參考 https://docs.blender.org/api/main/info_tips_and_tricks.html 。典型命令：blender --background --python scripts/build_core.py --python-exit-code 1 （實際執行時將 --python-exit-code 1 放在 --python 前，使用偵測到的 Blender 路徑）。MCP 選用 https://github.com/ahujasid/mcp-for-blender ，查閱當前 README、核對 package 與 addon 版本、先由使用者批准，僅本機連線，不對網路開放 socket、不啟用付費生成服務或外部資產下載。Codex MCP 設定參考 https://learn.chatgpt.com/docs/extend/mcp?surface=cli 。保留原 config.toml，僅新增該服務；若失敗使用 bpy，不阻塞建模。
## 目錄
```
FogValleyStudio/
  README.md
  AGENTS.md
  references/maps/       # 核准原圖、禁止重畫取代
  references/style/      # 三張母圖
  references/characters/
  config/world.json
  config/cameras.json
  config/states.json
  scripts/build_core.py
  scripts/validate_world.py
  scripts/render_cameras.py
  scripts/export_camera_maps.py
  models/core-v001.blend
  renders/EP01-S01/
  renders/EP01-S02/
  renders/EP01-S04/
  review/                # 俯視圖、對照、驗收結果
  archive/
```
所有建模參數由 JSON 管理、腳本可重跑、穩定物件 ID、不得覆寫已核准 blend；版本化輸出。米制，X+ 東、Y+ 北、Z+ 上，原點暫定倉前空地中心。插畫地圖非測量圖；所有尺寸、地勢高度和焦距先標 provisional，提供可視化由 Elea 審核，不宣稱已定案。
## P0：取得權威素材
先打開原城鎮圖、糧倉平面圖、三張核准母圖、角色圖集、V5 劇本 N JSON。若原圖缺失，向 Elea 取得確切原圖，不重繪地圖或僅從文字推測。保留檔案 hash、來源與版本。
## P1：核心灰模
先建 grain_yard、granary、well、stone_road、guardroom、council_hall、bell_tower、clinic、mayor_house、west_eaves、rear_alley、yard_fence。屋頂與門窗可辨識；無需精緻材質。議事廳與鐘樓同一建築組；鎮長家在其北後方。井在倉前空地東角；糧倉南側，北長邊正門朝北，西麥袋區、東帳房、南北隔牆與防火門，門閂在帳房側且釘腳損壞；帳房東南小門朝南通後巷，南側無大門。守衛室位於石子路北側，南窗可見井，診療所在其北後方且臨路、看不到火場。屋簷在空地西側。保留西往磨坊、東往東門、南後巷等延伸接口。後續再建完整城鎮與室內，不用本階段做人物精模。守衛室內部先參照核准母圖，五鉤由左至右：1 正門備用、2 側門備用、3 鐘樓、4 水閘、5 原空。火後 2、5 空。窗、門、桌、鉤的實際方位待俯視圖驗證，勿把舊候選平面圖當定案。議事廳室內長桌與門窗待審。
## P2：攝影機庫與狀態
每個鏡位 ID、scene_id、position_xyz、target_xyz、lens_mm、sensor_width_mm、resolution、shot_type、visible_ids、occluded_ids、actor_marks、state_id、reference、approval；相機從真正 3D 世界輸出視錐、俯視圖，原城鎮圖對照疊加圖需標明投影近似。相機不透牆，人物與視覺焦點偏左，右側 36% V5.1 UI 安全區（另輸出覆蓋預覽，不烙進母圖）。1920×1080 輸出；草稿可 960×540。S01 火前雨夜，石子路東段向西、按核准圖調整至欄杆附近，井不能遮正門；S02 火場中近景，鎮長與年輕守衛、缺角鑰匙，從北緣看南側糧倉；S04 火警後守衛室，空鉤 2、5，窗外視角需驗證；先做這三組，鏡位不是最終定案。S03 屋簷下、S05 井邊、S11 議事廳待 P1 驗收後再推進。狀態：pre_fire、active_fire、post_fire、dawn；材質、火損、道具、人物傷勢按劇情切換，不提前顯露線索。火災由帳房東側起，3D 模型及視覺不提前揭示原因。
## P3：驗收與輸出
輸出 core-v001.blend、world.json、cameras.json、三張相機灰模、同鏡位俯視視錐圖、原地圖對照圖、UI 覆蓋預覽、驗收 Markdown。檢查東西南北、門窗、遮擋（用 ray cast 多點檢查守衛窗到井可視、診療交藥點到火場不可視）、路徑可通行、無物件穿牆、糧倉兩區動線、鏡頭不穿牆、比例一致。未通過列明原因，不能宣稱定稿。人工核准後才做簡化材質、燈光及深度/物件遮罩/線稿參考。AI 風格化仍可能改變幾何，對照 3D 渲染驗收，必要時以渲染合成及局部修圖替代整圖重繪。
## 版本與備份
程式、JSON、規格放 GitHub eleaxxl/hsgliving 的 gheal/fog-valley-studio/（新目錄，不改遊戲）；大型 blend、原圖、渲染及歷史版本統一存 Google Drive／靈性工作／霧谷紀事，建議新增 10｜3D場景模型，需實際建立與確認。根目錄 https://drive.google.com/drive/folders/114LTPswdVqQ6BbyGrwXSLDnNIBNZkgtO 。正式交接 FOG_VALLEY_HANDOFF.md。每次改版先備份；上傳後核對檔名、大小或 hash；未連線不冒稱已備份。禁止公開原始私人素材或 API 金鑰。
## 給 Codex 的首輪指令
閱讀本規格及最新 FOG_VALLEY_HANDOFF.md，先盤點本機環境、外接磁碟與權威參考圖，不改現有遊戲。確認路徑後建立可重複 bpy 腳本及 JSON，輸出核心區域灰模與三個相機測試。只進行 P0–P2，並提交 P3 驗收報告及所有實際輸出路徑，讓 Elea 核准再進精細美術。任何未知尺寸列暫定；不得自行改動定稿地圖。MCP 可選，先用 bpy 打通流程。
