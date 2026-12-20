# ART-03D｜S02 重製：糧倉失火・火光裡的鑰匙

2026-12-20｜S01 新圖已經 Elea 核准並歸檔；本輪只準備 S02 導演取景，勿進入 S03。

## 1. 來源與前置

- 讀取 eleaxxl/hsgliving main：gheal/FOG_VALLEY_HANDOFF.md、gheal/fog-valley-studio/WORK_QUEUE.json、COLLABORATION_PROTOCOL.md、ART_03D_DIRECTOR_WORKFLOW.md、ILLUSTRATION_MANIFEST.json、config/world_constraints.json、plan/v002/town_plan_v002.json、gheal/fog-valley-episode-1-v6-silent-preview.html、gheal/fog-valley-episode-1-fulltext.md。
- 原 TOWN-02 v002：`/Users/elealai/Documents/Codex/2026-12-14/files-mentioned-by-the-user-fog/TOWN-02/fog-valley-town-v002.blend`，SHA256 `555ac0bd80d4e065ce5d84eb3ad2819c377462a4cb48e74982300e8e62da4f81`。實際核對版本及雜湊，先備份，另存 `ART-03D/S02/S02-director-town-v002-v001.blend`，已有同名則遞增；不動主模型或 S01。
- S01 最新工作副本 `/Users/elealai/Documents/Codex/2026-12-14/files-mentioned-by-the-user-fog/ART-03D/S01/S01-director-town-v002-v003.blend`；S01 原圖 https://drive.google.com/file/d/1ez-fpNEm8d79HBc1XuAgX5qdkwNbEkqg/view?usp=drivesdk 僅作同城鎮與雨夜色彩連續性參考，不限制 S02 新鏡位。
- 注意 S01 工作副本已修正鐘樓歷史飾件錯位（舊中心 -12,31 至新版 -9,40），如 S02 鏡位涉及鐘樓，查閱原 `S01-preview-v002/tower-correction.json`，只在 S02 副本重用經驗證修正，不重複平移、不改主模型；不可混入 S01 火前狀態及路人站位。
- 建立獨立 S02 View Layer/場景，沿用實際火災階段資產、Blender 4.5.17 LTS 與 Viewfinder V0.1.1。若沒有正確的燃燒階段組合，先報缺項，用既有模型副本做可逆的最小準備，不把火後白天或已全塌的屋頂當成立即火場。

## 2. 劇情與敘事視覺

對應 V6 `fire`「一｜火光裡的鑰匙」，及 `fire_plain`、`fire_fight`、`fire_rescue`、`fire_silence` 共用場景。守衛從診療室趕回，雨仍下著；火從帳房側竄上屋頂、冒煙，倉前空地鎮民沿井到正門排成傳水隊。人群讓路，鎮長從焦黑木架後走出，滿臉煙灰、袍角燒掉一截，手舉缺角的側門備用鐵鑰匙，質問守衛：「告訴我，你為什麼要放火燒糧倉？」老倉丁跟在其後，認出缺角；婦人提裂底空水桶。側門開著。不是描畫縱火者、救援秘密或翌日火後場面。

- 建議核心：鎮長當面指控與守衛的反應，鑰匙為清晰敘事道具；火場及鎮民形成壓力背景。可考慮中近景、側向兩人對峙或守衛視角，不固定鏡位、焦距、站位。
- 固定人物：守衛（1.76m、尚未有後段傷勢）、鎮長（沿固定肖像服裝及 1.78m 代理）、老倉丁（沿既有身高、駝背及鑰匙串）、婦人和普通鎮民／搬運工。提供可單獨移動、轉向的根物件，主角及鎮長可獨立調姿，鎮長手持鐵鑰匙缺角清楚。鎮長袍角及煙灰後續繪畫表現；守衛不得持該鑰匙。婦人提桶或裂桶落地依導演選定瞬間，勿強制全場人物同時入鏡。
- 使用真實 v002 糧倉、倉前空地、東角井、石子路、側門及後巷；正門對空地，側門通帳房。木架、屋頂燃燒/焦黑狀態與火後場景分開；按正文已發生之事件準備，無需推算火勢秒數、路線或新設火點。不新增火災成因、油桶線索、米拉入倉或艾倫救援細節。
- 火光、濕石反光、冷雨、白煙及夜色為後續美術方向，延續 S01 夜景及近期低飽和古典水彩 B 風格，16:9；人物與鑰匙等關鍵焦點盡量避免 V6 右側約36vw 閱讀框覆蓋。灰模維持中性可見，不需要實際火焰、煙雨特效及美術材質。

## 3. 取景操作與驗收

從現有城鎮模型建立 S02 專用工作副本，備妥上述人物、地面及道具與可切換狀態；給 Elea 一個合理的中景探索起點及一個可選廣角場景起點，僅供自由取景。左側正交俯視、右側即時相機與中文取景台，人物／鑰匙／水桶可獨立操作。實際重開 Blender，確認相機移動、焦距、視角對齊、人物接地、火災階段、原模型雜湊及歷史相機保留，輸出 1920×1080 Workbench 技術灰模與檢查資料（非核准構圖）。不要把舊 S02 圖作為空間或必須重現的構圖。

**完成準備後，開啟工作檔讓 Elea 自由取景並停止。** Elea 選定後才依實際相機輸出乾淨灰模，直接展示，詢問是否調整；明確核准後按既有 ART-03D 流程鎖鏡、備份與交付，並由 Elea／Codex 後續繪圖。未獲指示不自行繪圖、進 S03 或更新 V6。保存舊 S02，直到 Elea 新版明確核准再替換。

不修改正文、凍結地圖、TOWN-02 主模型、S01 工作副本、已定稿圖、V5.1 或其他遊戲資產，不重啟建模／視線／動線研究。
