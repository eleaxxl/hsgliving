# 第一集插畫管理規範
2026-12-19｜GPT 建立，依 Elea 授權管理檔案。
唯一正式索引：ILLUSTRATION_MANIFEST.json。Drive 保存原圖，GitHub 保存索引及決策；不得以檔名或資料夾猜測核准。
## 狀態
- draft：製作中；candidate：待審；archived_final_candidate：已選定歸檔但尚無正式核准；approved_final：正式定案；retired：歷史停用；reshoot_pending：重拍；unverified：待查。
- 灰模核准與插畫核准分開；只有 Elea 明確核准或授權 GPT 審核通過才可升級。舊定稿資料夾 S01/S02/S04 沿用既有分類，原始批准紀錄待補。
## 歸檔
定稿圖 folder 1tJMtf1NBwxNZ_BtGB8mZA2Ir4GiCuzTy；候選暫存 1RAY5GipSMTkP1vnFHZq1-4ORUajeSxWn；既有上層候選原位保留，索引明確區分。新檔命名 EP01-{ID}-{status}-vNNN-YYYYMMDD.ext；不覆寫、不刪歷史。升級時保留 Drive ID，移入定稿圖（若工具不支援則記錄位置，不宣稱已移動）。
## 每次交付
GPT 核對劇情、人物、場景、版本及揭露時點；Codex 提供模型、相機、灰模、人物配置、實際檔案及雜湊；Claude 核對正文節點。每次新增或核准後更新 manifest（ID、檔名、Drive ID、狀態、核准依據、模型、相機、SHA256、節點、遊戲整合狀態；未知填 null），同步 WORK_QUEUE 與 FOG_VALLEY_HANDOFF，讀回驗證。每 ID 只能有一個正式啟用版本，舊版保留歷史。S08A/B 為兩個 ID 的切換組，兩張均正式核准才可發布，切換時點待定。
## 遊戲製作門檻
Codex/Claude/GPT 每次製作前讀最新 manifest；只使用 approved_final 且 release_allowed=true 的原圖；節點對應須核對正文與腳本，不可按編號猜測。下載後核對雜湊（缺值先補）；建立遊戲衍生檔，保留原圖。整合後記錄 repo 路徑、commit、測試結果，未部署不得標為已部署。發現缺圖、重複 ID、失效連結或狀態矛盾即停該圖並回報。禁止擅自改小說、凍結地圖、模型或 V5.1。
## 初次清點
14 張已確認 Drive 檔案存在：4 張定稿分類、10 張歸檔候選。S03/S05 尚未確認；S10 舊構圖停用；H06 選用未定。未移動或改名既有檔案，未重新審圖、未驗證全部雜湊與遊戲節點。
