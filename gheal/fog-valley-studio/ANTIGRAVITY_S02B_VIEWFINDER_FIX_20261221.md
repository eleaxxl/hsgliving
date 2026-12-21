# ART-03D-S02B｜Antigravity 取景台啟動修正與 GUI 驗收

2026-12-21｜Elea 回報：場景已建立，但未正確打開我們既有的取景工具。這次只修正啟動與交付介面，不重做 S02B、不修改構圖、不作新圖。

## 啟動前保護

保留原 `ART-03D/S02B/S02B-director-town-v002-v001.blend`（Antigravity 回報 SHA256 `7306d3a241d938efa4160dd48974631efbead9b034442de83301f34fc3d981c7`）、`S02B-preview-v001/clean-clay.png`（回報 SHA256 `28d7a95826aab6e8db1d548dd96934bd60c37251323b6ba71ef83aa48c567372`）、scene.json 與其餘檢查材料。先實際核對並保存現有相機矩陣、焦距、場景、人物／道具狀態。如需保存工作區改動另存 v002；不覆寫 v001 或任何 Codex 場景、來源模型、歷史相機。

## 真正取景台（不是兩格 Blender 原生視窗）

依已實測的 [CAM-01 中文快速使用指南 v0.1.1](https://docs.google.com/document/d/11SjNT8x7FLMgkpbdhOZCwygzdp3yHD7I/edit) 及 [SET-01 實際介面](https://drive.google.com/file/d/15Ozhy5eaWuRb2Yo0qdpheRkjNnfIXTgY/view?usp=drivesdk)：

- 原 Mac Blender 4.5.17 LTS：`/Users/elealai/Documents/Codex/Tools/Blender-4.5.17.app`。
- 原取景台專案源碼：`/Volumes/FLBR/FogValleyStudio/tools/fog_valley_viewfinder/`。
- 原啟動器：`/Volumes/FLBR/FogValleyStudio/tools/viewfinder_startup.py`。
- 已驗證參考 blend：`/Volumes/FLBR/FogValleyStudio/models/viewfinder-episode1-sets-v001.blend`；原 demo：`/Volumes/FLBR/FogValleyStudio/models/viewfinder-demo-v001.blend`。近例另參考 S03、S05 或 S01B 的成功工作副本及啟動紀錄；只讀取，不更動 Codex 成果。
- 以真正 Blender GUI 開啟 S02B 工作檔（不要只跑 background/headless）。切換上方「霧谷取景台」工作區。在右上文字區確認實際既有的「▶ 啟動霧谷取景台」文字資料塊對應原本已核准啟動器，再按其標題列 ▶ Run Script。每次全新啟動 Blender 通常要執行一次。右下選直排「霧谷取景」頁籤，展開既有繁體中文控制面板。
- 若 S02B 未繼承上述 workspace／文字區或文字資料塊，先對照已驗證參考檔，僅在獨立 S02B 副本復用原工作區／已驗證啟動方式。不得重建仿製面板、全域安裝新外掛、改原工具 Python、放寬安全選項或修改系統。若來源、外接硬碟或 GUI 權限有缺，停止並據實報阻礙。只執行核對為既有可信專案的腳本；不得執行來歷不明的文字資料塊。
- 以 S02B 對應場景與 View Layer 為 active，確保右側工作相機是 S02B 實際相機，不誤載 S02/S03 或 demo 鏡位。右側相機導航預設解除鎖定，左側俯視，必要時左側回俯視；關閉閱讀框遮罩、非必要標籤。

## 必須實際從 GUI 驗收，並讓 Elea 可以立即使用

1. 實際截圖應同時呈現：左側正交俯視、中／右側 16:9 即時相機、右上啟動文字區或原工作區、右下「霧谷取景」繁中控制面板（能看到「已存鏡位」、相機控制、人物與道具及保存功能）。
2. 用實際控制面板操作一次：已存鏡位載入（先記住或複製原鏡位）、焦距微調、相機方向或位置同步即時預覽、確認原生視窗可選取人物道具。測完恢復 S02B 原試案相機矩陣／焦距／人物與道具狀態；不產生新核准鏡位。若面板不出現、操作無效或只能透過 bpy 執行，標記 GUI blocked，不能稱成功。
3. 確認 Blender 保持前景，S02B 場景仍開啟，Elea 能直接取景。提供實際 GUI 截圖、工作檔版本／雜湊、啟動方式與功能測試結果。等 Elea 明確審定，未核准不鎖鏡、不繪圖、不改 V6。
4. 雲端是獨立問題：目前 rclone gdrive 返回 invalid_grant。先不把此問題與取景台修正綁在一起，不重複上傳、不要求 Elea 貼 Token／憑證、不改安全設定。保留全部本機資料，回報 Drive 尚未上傳；待 Elea 後續授權重新驗證既有 Drive 連線或另由 Codex 僅接手備份，不修改場景。

更新實際 WORK_QUEUE 和 HANDOFF，狀態分別記錄「場景／灰模已完成（Antigravity 回報，待審）」「取景台 GUI 待修復／已實測」「Drive 待授權」。不要把 ORTHO+CAMERA、腳本測試或已開 Blender 誤記成原專用取景台成功。 
