# -*- coding: utf-8 -*-
"""TOWN-02 定案前局部修正（依 GPT 統一審核第 2、3 節）＋建模交接資料 v003｜Claude 2026-12-18。不改 v002 主圖幾何、不改五區配置。"""
import pickle, json, math
from shapely.affinity import translate
from town02lib import *
d = pickle.load(open("_detail.pkl", "rb"))
H, T5H, LANES, FAC, FAC_NOTE, cnt, t5 = d["H"], d["T5H"], d["LANES"], d["FAC"], d["FAC_NOTE"], d["cnt"], d["t5"]
FIX = []
# 1. 井口移出道路交叉點（井場位置不變）
WELLS = {"F-WELL-0 原井（倉前空地）": (11, 6), "F-WELL-E 東街井": (126, 97.5), "F-WELL-W 西區井": (-120.2, 63.8)}
FIX.append("東街井口由交叉點 (122,91.5) 移到井場東北側 (126,97.5)，離 R11、R12 路緣各約 2.3–2.8 m；西區井口移到 (-120.2,63.8)，離 R9、R10 路緣約 2.3–2.6 m。井場範圍不變，兩路保持連通。")
# 2. 守橋人家東門通路
bk = [h for h in H if h["tag"] == "北門路" and abs(h["poly"].centroid.x + 45.6) < 0.6 and abs(h["poly"].centroid.y - 167.3) < 0.6][0]
for k in ("poly", "yard"): bk[k] = translate(bk[k], 0, -5)
bk["door"] = (bk["door"][0], bk["door"][1] - 5); bk["back_door"] = (bk["back_door"][0], bk["back_door"][1] - 5)
bk["front"] = tuple((a, b - 5) for a, b in bk["front"])
PATH_BK = [(-52, 170), (-38.7, 170)]
FIX.append("守橋人家東門到北門路：原擋在通路上的 T02 住宅與院落往南移 5 m，留出 2.4 m 專用通路（守橋人家不動）。")
# 3. 北門木石作坊宅（指定既有宅，不加戶）＋卸料院車道
ws = [h for h in H if h["tag"] == "北門路" and abs(h["poly"].centroid.x + 43.4) < 0.6 and abs(h["poly"].centroid.y - 135.7) < 0.6][0]
ws["type"] = "H-E"; ws["use"] = "石匠／木工（北門）：前門朝北門路，後門開向木石卸料院"
DRIVE_N = [(-36.4, 144), (-54, 144)]
FIX.append("北門木石作坊：指定北門路既有住宅（約 (-43,136)）改為 H-E 作坊宅，不增戶；新增 3.5 m 卸料車道，從北門路 (−36.4,144) 進入卸料院北側。")
# 4. LC 車匠宅（指定既有宅，不加戶）
wr = [h for h in H if h["tag"] == "R1 市街" and abs(h["poly"].centroid.x - 166.0) < 0.8 and abs(h["poly"].centroid.y - 3.0) < 0.8][0]
wr["type"] = "H-E"; wr["use"] = "車匠：前門朝 R1，後院接東南車棚與 LC 迴車院"
FIX.append("LC 車匠：指定 R1 南側既有宅（約 (166,3)）改為 H-E 車匠宅，後院接東南車棚與迴車院；鐵匠維持 LC 西側既有 H-E。")
# 5. 圍欄門、飲水欄道、草料棚門
GATES = {"圍欄西門": {"at": (134, 140), "width": 2.5, "to": "P1 小徑"}, "圍欄南門": {"at": (150, 125), "width": 2.5, "to": "飲水欄道"}}
DRINK_LANE = box(148.75, 120.8, 151.25, 125)
TROUGH = box(148.5, 121.0, 151.5, 121.8)
SHED_DOORS = {"草料車棚 H-G": {"door": (155, 104), "faces": "west → LB 北端", "apron": [[153, 101], [155, 104]]},
              "東南車棚 H-G": {"door": (166, -15), "faces": "west → LC 迴車院"},
              "北門作坊棚 H-G": {"door": (-69, 146), "faces": "south → 木石卸料院"}}
FIX.append("牲口圍欄：西門 (134,140) 接 P1 小徑；南門 (150,125) 經 2.5 m 飲水欄道到水塘北岸飲水槽 (150,121.4)，其他岸邊不開放。草料車棚門朝西接 LB 北端；東南車棚門朝西接迴車院；北門作坊棚門朝南接卸料院。")
# 6. T05 後門與院落
T5 = []
houses_all = unary_union([h["poly"] for h in H + T5H])
roads_u = road_buf(0.0)
for h in T5H:
    c = h["poly"].centroid; dx, dy = h["door"]
    vx, vy = c.x - dx, c.y - dy; L = math.hypot(vx, vy) or 1; ux, uy = vx / L, vy / L
    back = (dx + 2 * vx, dy + 2 * vy)
    h["back_door"] = back
    depth = 6 if h["type"] != "H-D" else 3
    # 院落：房屋背面往外 depth m 的帶，扣除其他房屋、道路
    coords = list(h["poly"].exterior.coords)[:4]
    far = sorted(coords, key=lambda p: (p[0] - dx) * ux + (p[1] - dy) * uy)[2:]
    a, b = far
    yd = Polygon([a, b, (b[0] + ux * depth, b[1] + uy * depth), (a[0] + ux * depth, a[1] + uy * depth)])
    h["yard"] = yd.intersection(INNER).difference(houses_all).difference(roads_u).buffer(0)
FIX.append("T05 28 棟補後門（前門對側）與院落（背面 6 m，小鋪 3 m，扣除鄰宅與道路）；四間石子路小鋪後門朝晾衣竿巷。")
pickle.dump({"H": H, "T5H": T5H, "LANES": LANES, "FAC": FAC, "FAC_NOTE": FAC_NOTE, "cnt": cnt, "t5": t5,
             "WELLS": WELLS, "PATH_BK": PATH_BK, "DRIVE_N": DRIVE_N, "GATES": GATES, "DRINK_LANE": DRINK_LANE, "TROUGH": TROUGH, "SHED_DOORS": SHED_DOORS, "FIX": FIX},
            open("_final.pkl", "wb"))
# 碰撞自檢
allp = [h["poly"] for h in H + T5H]
ov = sum(1 for i in range(len(allp)) for j in range(i + 1, len(allp)) if allp[i].buffer(-0.05).intersects(allp[j]))
rb = road_buf(0.0, more=[(p, w) for p, w, _ in LANES.values()] + [(PATH_BK, 2.4), (DRIVE_N, 3.5)])
onroad = sum(1 for p in allp if p.buffer(-0.05).intersects(rb))
wells_ok = {k: round(min(LineString(rpts(r)).distance(Point(v)) - ROADS[r]["width_m"] / 2 for r in ROADS if ROADS[r]["class"] != "城外路"), 2) for k, v in WELLS.items()}
print("overlaps", ov, "houses on roads", onroad, "well clearances", wells_ok)
for f in FIX: print("-", f)
