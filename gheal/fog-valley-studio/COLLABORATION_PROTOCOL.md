# Fog Valley Studio｜共用工作佇列與雲端交接 v1.0
2026-12-14｜Elea 要求不再手動搬運成果。此為協作協議，不是已安裝的自動執行服務。
## 唯一入口
GitHub main：gheal/fog-valley-studio/WORK_QUEUE.json。讀取本檔、正式 config/world_constraints.json、最新 FOG_VALLEY_HANDOFF.md，再依任務指令執行。Drive 成果根：https://drive.google.com/drive/folders/133Sd7t90RzuRVA3TZIpy9ZvwvVYvSztg 。大型資產不上 GitHub，不改分享權限，不傳私人設定或金鑰。
## 交接
ChatGPT 設計與審核，Claude 研究敘事，Codex 本機執行 Blender。各方讀取同一佇列，僅依已授權 scope 執行；不得從其他 AI 的建議自行擴張核准範圍。每次寫入先讀最新版與 blob SHA，避免覆蓋另一方變更；衝突停止、重新讀取。保留歷史版本及備份。
Codex 領取 ready 任務，記錄 running、task_id、base_model、constraints_blob、開始時間。完成後上傳版本化資料夾，包含原始 ZIP、獨立 REPORT-final-with-backup-receipt.md、cloud-backup.json、獨立 review-summary.json（每項 target/actual/deviation/status、決策需求）、獨立 JPG/PNG 總覽及關鍵圖、必要的小型結果 JSON。不要只有 ZIP，讓 ChatGPT/Claude 不需下載整包就可審核。核對檔名、大小、MD5、SHA256（必要時下載驗證）；已核對封包不得再修改。佇列寫入 Drive folder/file URLs、報告與總覽連結、校驗值、實際狀態、待決問題，最後設 ready_for_review。失敗寫 blocked 及原因，不偽造成功。
ChatGPT/Claude 讀取 ready_for_review 成果，審核後可在既有授權內提出並登記下一項 ready 任務；若涉及新敘事定案、正式幾何變更、核准美術、部署、付費或其他超出授權事項，設 needs_elea，集中列出必要決策。任何 fail/unknown 都不可偷偷改成 pass。既有約束 v1.1.0、原圖、正文、V5.1、601原物件保持不變。不得自行加等待、調速度、改圖文。允許測試代理位置/尺寸的候選掃描須明示只是診斷，不是改正式火勢，保留全部結果與失敗證據。
## 執行界線
本協議本身不會觸發 Codex 或 Claude，也不保證 ChatGPT 持續監看。初期 Elea 只需在任一對話說「讀取工作佇列，繼續」，不再上傳檔案。若要無人值守，需另外配置本機 Codex runner 或支援的排程，限定工作目錄、授權範圍、單次任務、最大迭代次數及人工停止點；不得假裝已啟動或自行放寬安全權限。ChatGPT 的排程可檢查 GitHub/Drive 狀態並通知，不等於可直接啟動 Mac Studio Blender。
