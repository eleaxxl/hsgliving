# Antigravity 技術移交｜ART-03D 導演取景

2026-12-21｜Elea 授權。本次 Codex 只診斷與移交。S02B 的實際修正及實機驗收仍由 Antigravity 負責；後續 Antigravity 處理 Blender，Elea 親自取景，Codex 依 Elea 核准的灰模製作插畫。

## 1. S02B 已查明的原因

實際讀取 v002 Blender 檔，SHA256 `81a71cdbac0c118c4b81a6fe859ec8c1322cd1658c7eb18c10c639162f473e30`。在獨立診斷副本切換至「霧谷取景台」工作區、檢查左側 ORTHO 並操作 Blender 原生選取與變換功能，與 S01B 成功場景及 H03 既有技術比較。

- v002 的左視圖 `overlay.show_extras=False`（Empty 控制圈不顯示），且 `shading.show_xray=False`。守衛、鎮長、老倉丁根物件本身是正確的獨立 Empty，具 fvf_owned／actor，選取未鎖、平移轉向未鎖、無變換約束或驅動。場景並沒有把人物合併。
- 可選取的肢體會搶到滑鼠選取。用實際左視圖座標點守衛同一腳下位置，原設定選中「人物01｜守衛｜髮型・S02B」，根物件未選中；啟用 extras/X-ray 並將肢體設定為排位時不可選後，同位置選中「人物01｜守衛・S02B」。這是不能整人移動的可重現原因。
- V0.1.1 的原生選取與代理下拉欄位不自動同步。實際 v002 開啟時 `proxy_pick` 是已隱藏的歷史「V2｜側門｜鑰匙孔」，而非人物。原生選鎮長時下拉仍是守衛。右下必須明確選同一個可見根物件，呼叫現有 loadproxy 同步數值，否則修改的是舊目標。不可把歷史或隱藏代理當作實際人物。
- 隨身道具的較大選取圈也曾覆蓋老倉丁的腳下根控制。把 attached prop 控制圈縮小、關閉其 in-front／名稱，保留其獨立可調性，三個人物才都能點選。
- 診斷副本中實測守衛、鎮長、老倉丁：原生點選到根；要求平移 (0.25,0,0.30) m 實際 (0.25,0,0)，地面高度鎖生效；Z 軸旋轉約 15°，身體子物件跟隨、別的人不動，鎮長鑰匙跟隨。V0.1.1 下拉明確選人後，原回呼 X+0.20m、yaw+0.17rad 均實際生效。復原原矩陣、相機不變。詳見 `diagnostic-operator-tests.json`。
- **實體滑鼠／鍵盤操作由 Antigravity 在 Elea 實際工作檔再驗收。** Codex 診斷使用 Blender GUI 視窗的原生 operator 及真實回呼；不是僅直接賦值，亦不等同已由 Elea 實機驗收。實修腳本在另一份完整測試副本建立新 v003、重開驗證，控制設定持久化；真實 S02B v001/v002 未更動。

## 2. 資料與環境

本機專案根目錄：
`/Users/elealai/Documents/Codex/2026-12-14/files-mentioned-by-the-user-fog`

- 母模型 `TOWN-02/fog-valley-town-v002.blend`，SHA256 `555ac0bd80d4e065ce5d84eb3ad2819c377462a4cb48e74982300e8e62da4f81`。
- 外接既有 Blender `/Volumes/FLBR/FogValleyStudio/tools/Blender.app`；Antigravity 的已驗證副本 `/Users/elealai/Documents/Codex/Tools/Blender-4.5.17.app`。取景台源碼在 `/Volumes/FLBR/FogValleyStudio/tools/fog_valley_viewfinder/`，原啟動器 `/Volumes/FLBR/FogValleyStudio/tools/viewfinder_startup.py`。
- 固定人物圖集 `/Volumes/FLBR/FogValleyStudio/references/characters/fog-valley-character-library-v1.zip`；從 ZIP 讀取相應 `characters/<identity>/sheet.png` 及 character.json，核對設定與劇情先後。B 風格以正式核准圖及 `ILLUSTRATION_MANIFEST.json` 為準。不要將這個技術指南當作肖像或情節來源。
- 在目前 Codex shell 啟動 Blender background 曾於 Metal 偵測階段退出 139。實際 GUI 的 bpy 可執行。此為已觀察的環境差異，並非模型損壞；Antigravity 已有自己可用的 Blender GUI 流程。不要重裝 Python、Blender 或更改 Mac 安全設定。

GitHub 本資料夾及同一台 Mac 的 `ART-03D/antigravity-handoff-20261221/` 已放入以下檔案。可直接沿用，原取景台源碼未改動。

| 檔案 | 用途 |
| --- | --- |
| director_helpers.py | 選取與控制、完整人物複製、肢體姿勢、道具連動、實際相機及灰模擷取 |
| repair_s02b.py | 在真正 S02B GUI 一次建立版本化備份及修正工作檔；實修由 Antigravity 執行 |
| finalize_package.py | 核對候選、輸出標註、實際俯視鏡位圖、UI 預覽、README、核准紀錄與校驗清單 |
| inspect_actor_controls.py | 只讀診斷 JSON，不儲存 blend；可在正常可用的 Blender background 或 GUI 執行 |
| diagnostic-operator-tests.json | S02B 診斷副本的實測證據 |

已成功的完整場景 Python 範例（本機專案根目錄以下）：`work/art03d/edit_meeting_room.py`（H03 圓圈、平移轉向、人物清單）；`ART-03D/S02/prepare-s02.py`（TOWN-02、火場、完整角色、隨身鑰匙及水桶）；`ART-03D/S04/prepare-s04.py`（室內及牆頂分組、門、正式巡查圖、道具）；`ART-03D/S05/prepare-s05.py`（蹲姿、實際右手泡水）；`ART-03D/S01B/prepare-s01b.py`（時間狀態、同室內、醫師與守衛）。各檔含場景特定絕對位置，僅作範例，不能直接重跑去覆寫實際工作檔。本次共用模組把關鍵手法整理為獨立可重複呼叫函數。

## 3. 城鎮、人物及道具配置標準

1. 先核對最新 GitHub main 的工作佇列、正文、約束、母圖及本次任務。工作檔使用來源模型或最近已驗證的場景副本，先比 SHA，備份原檔，增量另存場景和檔名。保留完整城鎮、歷史場景和相機。
2. 以原 collection／物件矩陣為正式空間基準。將靜態環境放在場景獨立 wrapper collection 並 `hide_select=True`，角色與可移動道具放在同層獨立 editable collection，勿套在鎖定環境下面。原有建築及相機不得為取景而移動。室內牆、屋頂、玻璃依需求個別 collection；火前／火後以原 view layer、來源與實際模型為準。
3. 人物用已驗證代理整組複製。 `clone_tree(source, collection, name)` 複製根與整個子樹、保留 local transforms 與巢狀物件；不可只 Shift+D Empty。中文獨立根，`fvf_owned=True`、`fvf_kind="actor"`、`identity`、`pose`、`height`；肢體標記 `fvf_kind="part"`、可獨立調整。根物件一般 local -Y 為正面、Z 軸為上。頭與鼻尖、頸部、肩、膝、鞋要連接；用 `limb_between(part, start, end)` 於 parent local 座標調整。蹲坐姿勢與座具／地面接觸實測，以既有身高及固定肖像為準。
4. 隨身道具（鑰匙、手持桶等）先設獨立 root，`fvf_kind="prop"`，用 `attach_prop(prop, hand)` 保留 world matrix 或提供明確 local_matrix；手、根人物移動時才跟著移動。外在桌椅、燈、桶等通常獨立 root，依正文設定是否隨身；親子層級及工作前後 world matrices 應檢查。道具根與網格分開，移動時整組跟隨。
5. 整人排位時 `configure_controls(scene, explicit_roots,...)`：actor Empty SPHERE 選取圈，show_in_front、show_name，root hide_select=False；actor lock_location=(False,False,True)、lock_rotation=(True,True,False)、lock_scale=True；parts 預設 hide_select=True。若特別要改肢體，`pose_edit(actor, True)` 後調該 part，完成再 `pose_edit(actor, False)`。隨身道具 root 獨立且小選取圈，必要時從下拉／Outliner 精確選取。**不要把 root 或父 collection 鎖住。**
6. `configure_controls` 會檢查場景是否正確、editable roots 不是被鎖住的集合，保留實際相機及物件矩陣。用明確 scene-local collections 取得 `edit_roots`，不要把所有歷史 `fvf_owned` 靜態物件一起改。

## 4. 取景台操作與實機驗收

- 開啟指定工作檔，實際切換「霧谷取景台」workspace。右上原啟動文字按 ▶ 執行，右下「霧谷取景」N 側欄；也可使用已註冊的 project-local Viewfinder 0.1.1，不額外全域安裝。原啟動器可能切換工作區或找舊「霧谷鎮取景台」場景，執行後務必確認正在指定 S02B scene/view layer。
- 左側 ORTHO、`overlay.show_overlays=True`、`overlay.show_extras=True`、`shading.show_xray=True`，不鎖相機。中／右使用實際 scene.camera；右下側欄顯示中文操作。要放大畫面，滾輪在相機視窗調預覽框的顯示；修改實際焦距用面板的 mm 欄位。不要為預覽而覆寫鏡位。
- 左視圖按 G 或移動工具整人平移，R 再 Z 轉身；Esc 取消、Ctrl+Z 復原。面板「2｜人物與道具代理」必須先下拉選**同名可見 root**，再改代理位置 X/Y 及朝向；手動保持 Z，V0.1.1 回呼直接寫 location，不受原生鎖定限制。原生選了另一人，下拉不會自動跟著改；可呼叫 `select_proxy(scene, selected_actor)` 明確同步。
- 保存直接導航後的實際相機而非面板過期值。現有 `readcam(scene)` 從 live camera 同步數值，或面板「同步直接導航後數值」。`camera_pick` 必須選本場現存工作相機；焦距、XYZ、rotation、sensor、shift 實測。不要使用舊 S01/S03/S05 預設按鈕去覆寫導演現場、也不要「恢復場景卡」。原 V0.1.1 的 restorecard 會刪除代理重建通用人形，舊 card model 欄指 ART-01；新 TOWN-02 取景請使用完整 .blend 及下節的捕捉程式。
- **實機驗收**：守衛、鎮長及老倉丁各在原生 GUI 真正點選腳下／中文物件清單、G 平移、R Z 轉向，右即時相機同步更新；再由右側代理下拉各做 X/Y 與 yaw。觀察不是只拉走髮型或手，鎮長鑰匙跟隨、無其他人移動、足底高度不變。測完復原原矩陣與鏡位、保存為新檔、重開再核對；以 GUI 截圖、前後值與 Elea 能操作的實際驗收記錄，不以 Python 直接賦值代替。
 
## 5. S02B 現在如何修

在真正 Antigravity S02B 工作檔的**當前未存導演狀態**中執行。務必先確認是 `ART-03D/S02B/S02B-director-town-v002-v002.blend` 或同目錄更高版本、S02B 目前 scene、真正「霧谷取景台」工作區。不要開啟舊預覽覆蓋 Elea 尚未儲存的狀態。

在 Blender Text Editor 載入本機 `ART-03D/antigravity-handoff-20261221/repair_s02b.py` 執行；如從 Python Console 或 MCP 運行，使用

```python
from pathlib import Path
p = Path("/Users/elealai/Documents/Codex/2026-12-14/files-mentioned-by-the-user-fog/ART-03D/antigravity-handoff-20261221/repair_s02b.py")
exec(compile(p.read_text(), str(p), "exec"), {"__name__": "__main__"})
```

腳本先做獨立 live-state 備份、保留原檔 SHA、調整當前 scene-local 可編輯根和工作區、比對所有場景 world matrix 與相機，再另存 v003 或下一個未使用的版本及 repair JSON。此腳本已在獨立診斷副本執行、重開成功。Antigravity 接著執行 §4 真正實機操作及復原驗收，留新版 GUI 給 Elea，更新現有任務狀態。不得將診斷資料夾內的測試 v003 複製成實際導演工作檔。

## 6. 未核准灰模與正式插畫資料包

Elea 說「取好了」後以當前實際相機及當前人物狀態捕捉，禁止自行核准。利用共用函數，不用舊 ART-01 模型欄的匯出或恢復卡。範例（在對應場景 GUI 中，參數按實際任務填）：

```python
from pathlib import Path
import sys, bpy
project = Path("/Users/elealai/Documents/Codex/2026-12-14/files-mentioned-by-the-user-fog")
sys.path.insert(0, str(project / "ART-03D/antigravity-handoff-20261221"))
import director_helpers as dh
s = bpy.context.scene
# S02B only; future scene use its actual editable collections.
cols = [c for c in s.collection.children if any(t in c.name for t in
        ("主要人物", "傳水隊", "可獨立調整", "替代裂桶"))]
out = dh.next_directory(project / "ART-03D/S02B", "S02B")
dh.capture_preview(s, out, shot_id="S02B-" + out.name.split("-")[-1],
    source_model=project / "TOWN-02/fog-valley-town-v002.blend",
    source_sha256=dh.TOWN_SHA256,
    story={"node":"fire_rescue", "paragraph":"依任務專用正文及 Elea 決定"},
    collections=cols,
    references={"manifest":"gheal/fog-valley-studio/ILLUSTRATION_MANIFEST.json",
                "B_style":"實際核准風格連結", "characters":"實際固定人物圖集來源"})
```

輸出 `clean-clay.png` 1920×1080、`staging.blend`（完整可重開副本，原檔不覆寫）、`scene.json`（camera 全矩陣、focal, sensor, shift、entity/pose、set_context 真正模型雜湊）、`camera-map-base.png`（實際俯視導演位置，遠端也涵蓋）、`shot-manifest.json`（bytes/MD5/SHA256）。場景所有 world matrices、相機精確比對，專用臨時俯視相機用後移除。顯示乾淨底圖讓 Elea 確認；不要在原圖烙入編號或 UI。攝影機及人物配置若更動，再擷取遞增候選。

取得 Elea 明確核准後，由現有有 Pillow 的 Python 環境執行，填上**實際核准的灰模 SHA256 及原話**（以下僅範例，不是核准）：

```sh
python3 finalize_package.py --preview "/實際核准候選資料夾" --out "/新版本交接資料夾" \
  --approval-text "Elea 實際核准原話" --approved-preview-sha256 "實際顯示灰模的SHA256"
```

可用 `--technical-only` 測試，不建立正式核准。新版資料包保留原 clean、director-approved-preview（相同 bytes）、composition-reference、camera-map、ui-preview、scene、README、staging、director-approval、manifest 與各檔雜湊。V6 閱讀框可拖移收合，預覽遮罩是檢查資料，不能改已核准畫面。標註投影不等同遮擋或視線驗證。正式圖以實際相機和可見部分為準。

## 7. 備份、歸檔、交付

- 新版／備份維持同專案，原歷史版本保留。大型 blend 與完整包只用既有 Google Drive 資料夾及授權。完成本機校驗、上傳，再讀回每檔名、大小、MD5、SHA256、file id、url、父目錄以及 folder id/link；所有可驗證才寫 `cloud-receipt.json`（schema_version=1.0.0，shot_id、verified=true、folder_url、files[] name/bytes/md5/sha256/id/url）。`finalize_package.verify_cloud_receipt(folder)` 只是本機與收據一致性檢查，實際 Drive metadata/readback 仍須由已連線 Antigravity 完成。Drive token invalid_grant 或授權失敗，保留本機；據實 blocked，不改分享設定或憑證，不聲稱已上傳。
- Github 只提交技術文件、腳本、紀錄及授權內清冊；新舊檔名、模型 SHA、實際驗收，核對 main 最新 blob 避免互相覆寫。待 Elea 核准的正式取景資料包附 B 風格與固定人物參考、實際灰模及 camera/pose metadata，Codex 才開始描繪候選。插畫定稿、遊戲替換另待 Elea 指示。
- 目前 S02B 只修取景控制，停止於 Elea 自由取景。驗收完成後提供簡短回報：S02B 新版位置、原檔雜湊、守衛／鎮長／老倉丁原生+面板操作結果，GUI 截圖及是否復原，待 Elea 選鏡。不要自行繪圖或改 V6。

## 8. 本次技術驗證範圍

Codex 只在複本執行，實修入口已做所有 world matrices 與相機不變檢查；新版本重開時左 ORTHO extras/X-ray 均 True、守衛代理選取同步、38mm 原鏡位保持，原生／面板測試通過。共用完整複製、肢體關節控制、道具 attach 及原 hierarchy 跟隨另做小規模測試；資料包 1920×1080 灰模、實際俯視、投影標註及獨立 UI 預覽均用 S02B 診斷副本實際產出，完整本機 manifest 回讀通過。測試輸出狀態 technical_check_only，未核准。
本機完整診斷 JSON、測試用工作檔及圖在上述 handoff 目錄；不納入 GitHub 大型檔。S02B 原 v001/v002、TOWN-02 母模型及 S01B 既有檔 SHA256 結果皆未變。Antigravity 真實 GUI 操作與 Elea 驗收仍待執行。
