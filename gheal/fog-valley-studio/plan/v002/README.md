# PLAN-01 v002｜霧谷鎮工程總平面圖（凍結版）

- **狀態**：2026-12-18 凍結。Elea 核准 N-D3 方向，GPT 精簡互審通過。之後任何修改都需 Elea 核准，並另出新版本。
- **幾何來源**：`plan/study_20261218_r6/master_nd3.*`，幾何完全相同。研究過程見 `research/PLAN01_ROUND6_MASTER_ND3_CLAUDE_20261218.md`。

**檔案**

| 檔案 | 內容 |
|---|---|
| `town_plan_v002.json` | 機讀資料：具名節點、道路、牆段與開口、地標、路線、容量 |
| `town_plan_v002.svg` | 總平面圖，1 單位＝1 m |
| `town_plan_v002.png` | 預覽圖 |
| `master_nd3.py`、`draw_master.py` | 產生程式 |
| `sync_world_constraints_v130.py` | 把 v002 同步進 `config/world_constraints.json` v1.3.0 的腳本 |

**主要數值**

| 項目 | 數值 |
|---|---|
| 範圍 | 東西 399 × 南北 231 m（牆中心線） |
| 城牆 | 厚 2.4 m、高 3.2 m |
| 開口 | 北門 3.6 m、東門 3.6 m、南路口 4.5 m（無門樓） |
| 十一分鐘路線 | 628 m |
| 側門 → 磨坊 | 222 m |

**同步範圍**

`config/world_constraints.json` 已升為 v1.3.0：
- 各地點新增 `v002` 欄位，舊的 provisional 欄位保留作歷史。
- 單段距離「守衛室→東門」退役，改看十一分鐘全程長度。
- 新增 `plan_v002` 區塊，記錄 Elea 12/18 的決定。

正文、V5.1、3D 模型都沒有修改。
