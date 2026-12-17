# -*- coding: utf-8 -*-
import json, math
import geom as G, routes as R
def area(P):
    a = sum(x1*y2-x2*y1 for (x1,y1),(x2,y2) in zip(P, P[1:]+P[:1])); return abs(a)/2
def plen(P): return sum(math.dist(p, q) for p, q in zip(P, P[1:]))
wall = G.WALL_SEGMENTS[0]
xs = [p[0] for p in wall]; ys = [p[1] for p in wall]
data = {
  "version": G.VERSION, "date": G.DATE, "status": "draft — awaiting Elea approval; NOT frozen",
  "units": "metre", "origin": "centre of 倉前空地 (grain yard)", "axes": "X+ east, Y+ north",
  "outer_ring_scale_S": G.S, "core_frozen_box": "|x|<=60 and -30<=y<=62 (core-v003 coordinates unchanged)",
  "town_extent": {"ew_m": round(max(xs)-min(xs)), "ns_m": round(max(ys)-min(ys)), "walled_area_m2": round(area(wall))},
  "wall": {"polyline": wall, "gap_at": "mill (mill west wall forms the town wall)", "thickness_m": G.WALL_THICK, "height_m": G.WALL_HEIGHT,
           "length_m": round(plen(wall))},
  "gates": G.GATES, "creek": {"centerline": G.CREEK, "width_m": G.CREEK_W},
  "roads": [dict(r, length_m=round(plen(r["pts"]), 1)) for r in G.ROADS],
  "landmarks": {k: dict(v, frozen=(k in G.CORE_KEYS), footprint_m2=round(v["w"]*v["d"])) for k, v in G.LANDMARKS.items()},
  "zones": {k: dict(v, area_m2=round(area(v["poly"]))) for k, v in G.ZONES.items()},
  "housing_spec": G.HOUSING_SPEC, "routes": R.rows,
}
json.dump(data, open("town_master_plan_v001.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---- 規格書 ----
L = []
w = L.append
w(f"# 霧谷鎮 工程總平面圖 {G.VERSION}：尺寸規格與距離表\n")
w(f"日期：{G.DATE}｜作者：Claude｜狀態：**草案，待 Elea 驗收，尚未凍結**。Codex 不得據此重排模型，直到 Elea 核准。\n")
w("圖檔：`town_master_plan_v001.svg`（向量，1 單位 = 1 m）／`town_master_plan_v001.png`（預覽）／`town_master_plan_v001.json`（機讀座標）。產生程式：`src/geom.py`、`src/draw.py`、`src/routes.py`、`src/export.py`。\n")
w("## 1. 為什麼 TOWN-01 會變成狹長矩形\n")
w("- 東西兩端各被一條距離約束往外推：守衛室→東門 300–350 m（把東門推到 x≈+330）、側門→磨坊 350–450 m（把磨坊推到 x≈−347）。")
w("- 南北向沒有同等約束，北門只到 y≈+110，因此成為約 712 × 200 m、長寬比約 3.5:1 的長條。正式地圖是長寬比約 1.4:1 的橢圓聚落。")
w("- 這兩條約束都是早期估值（備忘錄已註明「350–400 公尺等估值並未定案」），不是正文要求。正文只要求：十一分鐘夠用、艾倫送人到磨坊再回井邊、守衛回程沒看見火。\n")
w("## 2. 本版做法\n")
w("- **核心凍結**：糧倉、空地、井、屋簷、守衛室、議事廳、鐘樓、診療所、鎮長家、老倉丁家、艾倫家、木架，全部沿用 core-v003 座標，不移動（已核准的鏡位與動線依賴它們）。")
w(f"- **外圍收攏**：城牆改為貼近正式地圖的不規則橢圓；先畫成約 378 × 246 m，再以外推係數 S = {G.S} 放大核心以外的點，成為 **{data['town_extent']['ew_m']} × {data['town_extent']['ns_m']} m**（GPT 研究範圍 450–600 × 300–450 m 的下緣）。S 是一個參數，Elea 要大一點或小一點，改一個數字即可重出全部圖表。")
w("- **十一分鐘改由「藥棚在東門外約 60 m」吸收**，而不是把城拉長；東門回到城牆上。")
w("- 地形：西溪自北向南貼城西流，磨坊與水車貼溪，磨坊西牆即城牆；北門出城往北坡／北橋，南門出城往南村，東門外路通藥棚。\n")
w("## 3. 全鎮尺寸規格\n")
w("| 項目 | 本版數值 | 舊值（TOWN-01／v1.2.0） | 備註 |\n|---|---|---|---|")
w(f"| 全鎮東西 × 南北（城牆外緣） | {data['town_extent']['ew_m']} × {data['town_extent']['ns_m']} m | 約 712 × 200 m；範圍 650–850 | 長寬比約 1.5:1 |")
w(f"| 城內面積 | 約 {data['town_extent']['walled_area_m2']/10000:.1f} 公頃 | — | 243 棟住宅以每地塊 150–200 m² 計約占 3.6–4.9 公頃，其餘為公共核心、道路、院落菜圃 |")
w(f"| 城牆 | 全長約 {data['wall']['length_m']} m、厚 {G.WALL_THICK} m、高約 {G.WALL_HEIGHT} m | 未定 | 夯土或石砌矮城牆；磨坊處由磨坊西牆接續 |")
w("| 城門門洞 | 北門、東門 3.6 m；南門 3.0 m | 未定 | 3.6 m 可過單輛糧車；夜間不上閂（12/14 定案） |")
w("| 石子路（主路） | 6.0 m | 4–6 | 東西主軸，糧車走這條 |")
w("| 北門路（主路） | 5.0 m | — | 北門→議事廳西側 |")
w("| 次路 | 3.5–4.0 m | — | 南路、東巷、西巷、各區南北街 |")
w("| 巷（後巷、晾衣竿巷、診療所巷） | 3.0 m | 後巷、晾衣巷 2–3 | 晾衣竿巷取 3 m，讓扶人並行可過 |")
w("| 區內小巷 | 2.5 m | 1.8–2.5（GPT） | |")
w("| 糧倉 | 30 × 12 m | 長 24–36、寬 10–14 | 凍結 |")
w("| 倉前空地 | 28 × 16 m | 東西 24–32、南北 14–20 | 凍結 |")
w("| 沿街住宅 | 面寬 5–8、進深 7–10、簷高 3.2–4.0、屋脊 5.5–7.0 m | 面寬 5–8、進深 6–10（GPT） | 地塊含後院 6–9 × 14–22 m |")
w("| 街廓 | 邊長 35–60 m | 30–60（GPT） | 連棟沿街、背後院落 |")
w("\n### 3.1 分區面積\n\n| 區 | 名稱 | 面積 |\n|---|---|---|")
for k, z in data["zones"].items(): w(f"| {k} | {z['name']} | 約 {z['area_m2']/10000:.2f} 公頃 |")
w("\n### 3.2 地標座標（中心點，公尺）\n\n| 地標 | 中心 (x, y) | 東西 × 南北 | 入口 | 狀態 |\n|---|---|---|---|---|")
for k, v in data["landmarks"].items():
    w(f"| {v['name']} | ({v['xy'][0]:g}, {v['xy'][1]:g}) | {v['w']:g} × {v['d']:g} | {v.get('entr','—')} | {v['status']} |")
for k, g in G.GATES.items():
    w(f"| {g['name']} | ({g['xy'][0]:g}, {g['xy'][1]:g}) | 門樓 {g['w']} × {g['d']} | 門洞 {g['opening']} m | {g['status']} |")
w("\n### 3.3 道路\n\n| 編號 | 名稱 | 等級 | 寬 | 長 |\n|---|---|---|---|---|")
for r in data["roads"]: w(f"| {r['id']} | {r['name']} | {r['cls']} | {r['w']:g} m | {r['length_m']:.0f} m |")
w("\n## 4. 劇情路線距離表（沿道路中心線實算）\n")
w("步行距離以道路網最短路徑計算；倉前空地是開放廣場，可直線穿越。時間＝步行距離 ÷ 假設速度。\n")
w("| 路線 | 步行距離 | 直線距離 | 速度假設 | 時間 | 經過 |\n|---|---|---|---|---|---|")
for r in R.rows:
    w(f"| {r['route']} | {r['walk_m']} m | {r['straight_m']} m | {r['assumption']} | {r['minutes']} 分 | {'；'.join(r['legs'])} |")
g = R.rows[0]
w(f"\n**十一分鐘檢查**：守衛全程步行 {g['walk_m']} m。速度 2.5／2.0／1.6 m/s 時，加上找藥 2.5 分、交付 0.5 分，合計約 "
  f"{g['walk_m']/2.5/60+3:.1f}／{g['walk_m']/2.0/60+3:.1f}／{g['walk_m']/1.6/60+3:.1f} 分；若藥棚裡摸黑找藥拖到 3.5 分，慢速情況約 {g['walk_m']/1.6/60+4:.1f} 分。"
  "與 12/14 研究的中值（約 8 分，其餘由泥濘與找藥吸收）同一量級，十一分鐘成立。")
w("\n**艾倫時間鏈**：扶米拉從側門到磨坊 256 m（慢行約 4.3 分），獨自回井 235 m（約 2 分）。若 21:09–21:10 出發，約 21:14 到磨坊、21:16 前後回到井邊；守衛 21:12:40 抵達空地時艾倫仍在晾衣竿巷上，看不到他。與 core-v002 審查結論相同，且比舊配置更寬鬆。")
w("\n**沒有變的**：核心區所有短距離（守衛室→側門、鎮長取鑰匙、米拉取鑰匙、守衛回程經過空地前方）座標完全沒動，12/14 已核准的視線與先後順序全部維持。\n")
w("## 5. 與既有設定的衝突，以及給 Elea 的選擇\n")
w("| # | 衝突 | 選項 | Claude 建議 |\n|---|---|---|---|")
w("| C1 | world_constraints `guardroom_to_east_gate_test` 300–350 m；本版約 224 m（直線 219 m） | a. 改為「守衛室→東門→藥棚→東門→診療所全程約 550–700 m」 b. 維持 300–350 m，東門外推（城會變長） | **a**：十一分鐘本來就是全程時間，不是單段距離 |")
w("| C2 | `side_door_to_mill` 350–450 m；本版約 256 m | a. 改為 200–300 m b. 維持，磨坊移到城外溪對岸（與「緊貼鎮西」矛盾） | **a**：正文只要求艾倫放下人就走、回井早於井邊戲，256 m 已成立 |")
w("| C3 | `town_width_ew` 650–850 m；本版 461 m | a. 改為 450–600 m（GPT 範圍） b. 調大 S（例：S=1.4 → 約 530 × 340 m） | **a**，並請 Elea 決定 S |")
w("| C4 | 東門 x=+330 → +227；磨坊 x=−347 → −222；北門 y=+110 → +161；守橋人家 (−60,91) → (−58,137)；藥棚 (345,19) → (283,27) | 接受移位／個別調整 | 接受；這些都不在已核准的鏡位裡 |")
w("| C5 | 南門為 TOWN-01 新增、正文未提 | a. 保留（第二集「南路斷」可用） b. 刪除 | a，座標暫定 |")
w("| C6 | 北門往北 X1 路與北坡方向：正式地圖北路自北門出 | 維持 | 無衝突 |")
w("\n## 6. 下一步\n")
w("1. Elea 驗收本總圖：S 值、C1–C5。\n2. 核准後凍結 v001 座標（改檔名為 approved），再做 T01–T05 各區 1:200 細部（每棟占地、棟距、院落、入口）。\n3. 各區驗收後交 Codex 依凍結座標重排 TOWN-01 既有資產（不單軸縮放建築）。\n")
open("TOWN_MASTER_PLAN_v001_SPEC.md", "w", encoding="utf-8").write("\n".join(L))
print("done")
