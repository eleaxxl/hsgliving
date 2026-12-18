# -*- coding: utf-8 -*-
"""PLAN-01 第六輪：SC＋N-D3 完整研究總圖（Claude 2026-12-18）。
全部座標逐點寫明（不使用任何平移／外推函式）；道路以具名共享節點組成；城牆在開口處斷開。
研究用，非定案；不覆蓋 v001 與第二～五輪研究。單位公尺，原點＝倉前空地中心，X+東、Y+北。"""
import json, math, heapq
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union, substring
D = math.dist
FONT = "Noto Sans CJK TC, sans-serif"

# ======================= 1. 具名節點 =======================
N = {
 # 城門與開口
 "EG": (199.92, 12.5), "NG": (-40, 185), "SO": (-6.5, -27.2),
 # 主路 R1
 "R1_W": (-171, -17), "R1_a": (-160, -6), "R1_b": (-140, 8), "R1_R9": (-122, 12.5), "R1_R2": (-22, 12.5), "R1_GD": (9, 12.5),
 "R1_UL": (-4, 12.5), "R1_R4": (25, 12.5), "R1_R12": (115.9, 12.5),
 # R2 北門路
 "R2_R5": (-22, 58), "R2_R10": (-22, 62), "R2_R15": (-30.2, 101.5), "R2_a": (-36, 140), "R2_BK": (-38.7, 170),
 # R3/R6/R7/R8
 "R3_R7": (-22, 0), "R3_R6": (-22, -24), "R6_R8": (-8, -24), "R6_SD": (13, -24), "R6_R4": (22, -24), "R6_a": (60, -24), "R6_R12": (122, -29.5),
 "R7_R14": (-73.2, -6), "R7_R9": (-122, -12.4), "R7_a": (-140, -15), "R7_MY": (-165, -24),
 "R8_S1": (-5.9, -36.5), "R8_a": (-5.5, -68), "R8_b": (-2, -150),
 # R4/R5/L1
 "R4_R5": (25, 58), "R4_L1": (25, 41), "R4_KP": (22, -17), "R4_a": (22, -8), "R4_RK": (22, -6),
 "R5_CL": (13, 58), "R5_L1": (0, 58), "R5_R11": (60, 58), "L1_a": (0, 41),
 # R9/R10/R11/R12/R14/R15
 "R9_N": (-128, 150), "R9_R10": (-124.1, 60), "R10_W": (-165, 60),
 "R11_R12": (122, 91.5), "R11_E": (153, 100), "R12_N": (122, 140),
 "R14_S": (-75, -33), "R15_MG": (0, 101.5), "R15_E": (40, 101.5),
 # 城外
 "X1_a": (-45, 220), "X1_b": (-55, 260), "X3_a": (225, 14), "X3_b": (270, 22), "X3_SH": (288.8, 25.6), "X3_c": (300, 28),
 "S1_a": (2, -36.5),
 # 門口（出入口點）
 "D_GUARD": (9, 27.75), "D_GUARD_F": (9, 15.5), "D_CLINIC": (13, 54.5), "D_SIDE": (13, -20.5), "D_MAIN": (-5.3, -8),
 "D_MAYOR": (0, 104), "D_ALLEN": (2, -34.4), "D_KEEPER": (30.5, -17), "D_BK": (-52, 170), "D_SHED": (288.8, 28.5),
 "D_MILL": (-179, -25), "D_COUNCIL": (-9, 14.5), "WELL": (11, 6), "UNLOAD": (-4, 2), "RACK_BACK": (20, -5),
 "YARD_SE": (14, -8), "YARD_SW": (-14, -8),
}
# ======================= 2. 道路（節點序列） =======================
ROADS = [
 ("R1", "石子路", "主路", 6.0, ["R1_W", "R1_a", "R1_b", "R1_R9", "R1_R2", "R1_UL", "R1_GD", "R1_R4", "R1_R12", "EG"]),
 ("R2", "北門路", "主路", 5.0, ["R1_R2", "R2_R5", "R2_R10", "R2_R15", "R2_a", "R2_BK", "NG"]),
 ("R3", "西巷", "次路", 3.5, ["R1_R2", "R3_R7", "R3_R6"]),
 ("R4", "東巷", "次路", 4.0, ["R4_R5", "R4_L1", "R1_R4", "R4_a", "R4_RK", "R4_KP", "R6_R4"]),
 ("R5", "診療所巷", "巷", 3.0, ["R2_R5", "R5_L1", "R5_CL", "R4_R5", "R5_R11"]),
 ("R6", "後巷", "巷", 3.0, ["R3_R6", "R6_R8", "R6_SD", "R6_R4", "R6_a", "R6_R12"]),
 ("R7", "晾衣竿巷", "巷", 3.0, ["R3_R7", "R7_R14", "R7_R9", "R7_a", "R7_MY"]),
 ("R8", "南路", "次路", 4.0, ["R6_R8", "SO", "R8_S1", "R8_a", "R8_b"]),
 ("R9", "西區南北街", "次路", 3.5, ["R9_N", "R9_R10", "R1_R9", "R7_R9"]),
 ("R10", "西區東西街", "巷", 2.5, ["R10_W", "R9_R10", "R2_R10"]),
 ("R11", "東區北街", "次路", 3.5, ["R5_R11", "R11_R12", "R11_E"]),
 ("R12", "東區南北街", "次路", 3.5, ["R12_N", "R11_R12", "R1_R12", "R6_R12"]),
 ("R14", "西南巷（盡頭）", "巷", 2.5, ["R7_R14", "R14_S"]),
 ("R15", "鎮長宅前巷（東端盡頭）", "巷", 3.0, ["R2_R15", "R15_MG", "R15_E"]),
 ("L1", "守衛室—診療所間小巷（接 R5）", "巷", 2.5, ["R4_L1", "L1_a", "R5_L1"]),
 ("S1", "城外住宅帶小徑", "小徑", 1.5, ["R8_S1", "S1_a", "D_ALLEN"]),
 ("X1", "往北坡、北橋、石溪", "城外路", 4.5, ["NG", "X1_a", "X1_b"]),
 ("X2", "往南村", "城外路", 4.0, ["R8_b"]),
 ("X3", "東門外路（藥棚）", "城外路", 4.0, ["EG", "X3_a", "X3_b", "X3_SH", "X3_c"]),
]
ROADS = [r for r in ROADS if len(r[4]) > 1]
# 門口接駁（短連接，不是道路）
LINKS = [("D_GUARD", "D_GUARD_F"), ("D_GUARD_F", "R1_GD"), ("D_CLINIC", "R5_CL"), ("D_SIDE", "R6_SD"), ("D_MAYOR", "R15_MG"),
         ("D_KEEPER", "R4_KP"), ("D_BK", "R2_BK"), ("D_SHED", "X3_SH"), ("D_MILL", "R7_MY"), ("D_MILL", "R1_W"),
         ("D_COUNCIL", "R1_R2"), ("UNLOAD", "R1_UL"), ("WELL", "R1_R4"), ("WELL", "UNLOAD"), ("D_MAIN", "YARD_SW"), ("D_MAIN", "YARD_SE"),
         ("YARD_SE", "R4_a"), ("YARD_SW", "R3_R7"), ("RACK_BACK", "R4_RK"), ("UNLOAD", "D_MAIN")]

# ======================= 3. 城牆（中心線，於開口處斷開） =======================
WALL_LOOP = [N["SO"], (60, -27.2), (122, -32.5), (160, -36), (173, -30), (193, -12), N["EG"], (185, 95), (138, 150), (60, 182), N["NG"],
             (-115, 172), (-190, 125), (-199.24, 30), (-195, -19), (-195, -31), (-165, -44), (-115, -46), (-90, -40), (-40, -30), (-22, -27.2), N["SO"]]
OPENINGS = {"南路口": ("SO", 4.5, "無門樓、無門扇（Elea 定案）"), "東門": ("EG", 3.6, "門樓 8×10，夜間不上閂"), "北門": ("NG", 3.6, "門樓 10×8，夜間不上閂")}
MILL = {"center": (-187, -25), "w": 16, "d": 12}         # 磨坊西牆即城牆（-195, -31～-19）
WALL_T, WALL_H = 2.4, 3.2
loop = LineString(WALL_LOOP)
def cut_points():
    L = loop.length; marks = []
    for name, (nk, w, _) in OPENINGS.items():
        dpos = loop.project(Point(N[nk]))
        if nk == "SO": marks += [(0, 0), (L - 0, 0)]
        marks.append((dpos - w / 2, dpos + w / 2))
    return marks
segs = []
Ltot = loop.length
op = sorted([(loop.project(Point(N[nk])), w) for nk, w, _ in OPENINGS.values()])
# 南路口在環的起點與終點：起點側留半寬、終點側留半寬
cuts = [(0, op[0][1] / 2 if op[0][0] < 1 else 0)]
starts = [OPENINGS["南路口"][1] / 2]; ends = []
for p, w in op:
    if p < 1: continue
    ends.append(p - w / 2); starts.append(p + w / 2)
ends.append(Ltot - OPENINGS["南路口"][1] / 2)
mill_y0, mill_y1 = -31, -19
WALL_SEGMENTS = []
for a, b in zip(starts, ends):
    seg = substring(loop, a, b)
    pts = [tuple(round(c, 2) for c in p) for p in seg.coords]
    # 磨坊段：(-195,-19)～(-195,-31) 由磨坊西牆取代
    if any(p == (-195.0, -19.0) for p in pts):
        i = pts.index((-195.0, -19.0)); j = pts.index((-195.0, -31.0))
        WALL_SEGMENTS.append(pts[:i + 1]); WALL_SEGMENTS.append(pts[j:])
    else:
        WALL_SEGMENTS.append(pts)
WALL_POLY = Polygon(WALL_LOOP[:-1])

# ======================= 4. 地標 =======================
L = {
 "倉前空地": {"c": (0, 0), "w": 28, "d": 16, "open": 1}, "糧倉": {"c": (0, -14), "w": 30, "d": 12},
 "井": {"c": (11, 6), "r": 0.8}, "屋簷": {"c": (-12.5, 0), "w": 3, "d": 12}, "木架": {"c": (17.5, -5), "w": 3, "d": 6},
 "守衛室": {"c": (9, 30), "w": 3.5, "d": 4.5}, "議事廳": {"c": (-9, 26), "w": 14, "d": 22}, "鐘樓": {"c": (-9, 40), "w": 6, "d": 6},
 "診療所": {"c": (13, 51), "w": 9, "d": 7}, "鎮長宅": {"c": (-1, 116), "w": 22, "d": 16, "moved": "北移 45 m（原建物中心 y=71）"},
 "老倉丁家": {"c": (35, -17), "w": 9, "d": 8}, "艾倫家": {"c": (2, -31.4), "w": 7, "d": 6, "moved": "倚牆於城外（原 y=-33）"},
 "守橋人家": {"c": (-56, 170), "w": 8, "d": 7, "moved": "隨北門移位"}, "磨坊": {"c": MILL["center"], "w": 16, "d": 12, "moved": "東移 35 m（原 x=-222）"},
 "藥棚": {"c": (288.8, 31.5), "w": 10, "d": 6, "moved": "東門外沿路約 90 m"},
}
MAYOR_PROP = (-18, 18, 104, 146)          # 鎮長宅院：36 × 42 m（原研究 40 × 66 縮減）
GREEN_BELT = Polygon([(-18, 146), (18, 146), (18, 182.2), (-18, 182.6)]).intersection(WALL_POLY)   # 城牆內側自然綠帶（公共）
MILL_YARD = (-179, -165, -33, -17)
WHEEL = {"c": (-196.2, -25), "w": 1.2, "d": 5.0, "note": "下射式，直徑 5 m、寬 1.2 m，整輪在溪中；輪軸東西向入磨坊"}
REVET = [[(-195, -29), (-198.5, -29)], [(-195, -21), (-198.5, -21)]]
CREEK = [(-262, 225), (-255, 180), (-222, 130), (-206, 30), (-199, -25), (-205, -60), (-240, -130), (-295, -205)]
CREEK_W = 8
OUTER_HOUSES = [(-18, -31.4), (16, -31.4), (28, -31.4), (-31, -33.8), (-16, -49), (14, -51), (-28, -60), (24, -62), (-8, -80), (12, -80)]

# ======================= 5. 路網與路線 =======================
G = {}
def add(a, b, kind):
    w = D(N[a], N[b]); G.setdefault(a, []).append((b, w, kind)); G.setdefault(b, []).append((a, w, kind))
for rid, nm, cls, w, seq in ROADS:
    for a, b in zip(seq, seq[1:]): add(a, b, rid)
for a, b in LINKS: add(a, b, "接")
def path(src, dst, avoid=()):
    dist = {src: 0}; prev = {}; pq = [(0, src)]
    while pq:
        c, u = heapq.heappop(pq)
        if u == dst: break
        if c > dist[u]: continue
        for v, w, k in G.get(u, []):
            if k in avoid: continue
            if c + w < dist.get(v, 1e18): dist[v] = c + w; prev[v] = (u, k); heapq.heappush(pq, (c + w, v))
    seq = [dst]; ks = []
    while seq[-1] != src:
        u, k = prev[seq[-1]]; seq.append(u); ks.append(k)
    return dist[dst], seq[::-1], ks[::-1]
def via(*stops, avoid=()):
    tot, nodes, ks = 0, [stops[0]], []
    for a, b in zip(stops, stops[1:]):
        d, s, k = path(a, b, avoid); tot += d; nodes += s[1:]; ks += k
    rid = []
    for k in ks:
        if k != "接" and (not rid or rid[-1] != k): rid.append(k)
    return round(tot), nodes, rid
ROUTES = [
 ("守衛取藥送藥（十一分鐘）", ["D_GUARD", "EG", "D_SHED", "EG", "D_CLINIC"], "終點為診療所交藥（警鐘同時）；另含找藥、交付時間"),
 ("守衛：診療所→空地（警鐘後）", ["D_CLINIC", "WELL"], ""),
 ("艾倫：後巷側門→守衛室取鑰匙→側門", ["D_SIDE", "D_GUARD", "D_SIDE"], "起點為後巷（他路過時聽到拍門）"),
 ("艾倫：家→南路口→側門（參考）", ["D_ALLEN", "D_SIDE"], ""),
 ("艾倫扶米拉：側門→磨坊", ["D_SIDE", "R3_R6", "R3_R7", "D_MILL"], "必經西巷、晾衣竿巷"),
 ("艾倫：磨坊→井", ["D_MILL", "R3_R7", "WELL"], ""),
 ("鎮長 N4：宅院門→側門", ["D_MAYOR", "R2_R15", "R1_R2", "R3_R6", "D_SIDE"], "必經：北門路、西巷、後巷"),
 ("鎮長 N4：側門→木架後方", ["D_SIDE", "R6_R4", "RACK_BACK"], ""),
 ("米拉：老倉丁家→糧倉正門", ["D_KEEPER", "R4_a", "D_MAIN"], "避開 1.4 m 矮牆，經東巷"),
 ("糧車：東門→空地卸貨點", ["EG", "R1_UL", "UNLOAD"], "車行走 R1，不穿行人捷徑"),
 ("糧車：卸貨點→磨坊院", ["UNLOAD", "R1_UL", "R1_W"], "經 R1 西延"),
 ("議事廳→北門（參考距離）", ["D_COUNCIL", "NG"], ""),
 ("守橋人家→北門", ["D_BK", "NG"], ""),
]
RT = []
for name, stops, note in ROUTES:
    tot, nodes, rid = via(*stops)
    straight = sum(D(N[a], N[b]) for a, b in zip(stops, stops[1:]))
    RT.append({"route": name, "walk_m": tot, "straight_sum_m": round(straight), "via": "、".join(rid), "note": note, "nodes": nodes})
g = RT[0]
for sp in (2.0, 1.6): g[f"min_at_{sp}"] = round(g["walk_m"] / sp / 60 + 3, 1)
m_out = next(r for r in RT if r["route"].startswith("鎮長 N4：宅院")); m_back = next(r for r in RT if r["route"].startswith("鎮長 N4：側門"))
gb = next(r for r in RT if r["route"].startswith("守衛：診療所"))
MAYOR_T = [{"去程速度": v, "取鑰匙秒": k, "警鐘後秒": round(m_out["walk_m"] / v + k + m_back["walk_m"] / 1.3),
            "比守衛晚到秒": round(m_out["walk_m"] / v + k + m_back["walk_m"] / 1.3 - gb["walk_m"] / 3.0)} for v, k in ((2.0, 15), (1.6, 20))]

# ======================= 6. 住宅容量（統一口徑） =======================
DENS = {"T01": 30, "T02": 24, "T03": 48, "T04": 40, "T05": 36}
ZONE_RECT = {"T01": box(-22, 12.5, 60, 1000), "T02": box(-1000, 12.5, -22, 1000), "T03": box(60, -1000, 1000, 1000),
             "T04": box(-22, -1000, 60, 12.5), "T05": box(-1000, -1000, -22, 12.5)}
def capacity(poly, prop, green=None, mill_x=-187, roads=None):
    nr = [box(-18, 14.5, 0, 46), box(3, 15.5, 22, 39.5), box(5, 43.5, 22, 56.5), box(prop[0], prop[2], prop[1], prop[3]),
          box(-20, -22.5, 20, 9.5), box(mill_x - 8, -33, mill_x + 22, -17)]
    if green is not None: nr.append(green)
    nru = unary_union(nr).intersection(poly)
    main = unary_union([LineString([N[k] for k in seq]).buffer(w / 2, cap_style=2) for rid, nm, cls, w, seq in ROADS if cls == "主路"]).intersection(poly) if roads is None else roads
    res = poly.difference(nru).difference(main)
    z = {k: round(r.intersection(res).area / 1e4 * DENS[k]) for k, r in ZONE_RECT.items()}
    return {"walled_m2": round(poly.area), "public_m2": round(nru.area), "main_road_m2": round(main.area), "residential_m2": round(res.area),
            "zones": z, "density_houses": sum(z.values())}
CAP = capacity(WALL_POLY, MAYOR_PROP, GREEN_BELT)
CAP["mayor_house"] = 1
CAP["inside_total"] = CAP["density_houses"] + 1
CAP["outer_belt"] = len(OUTER_HOUSES) + 1   # 含艾倫家
CAP["town_total"] = CAP["inside_total"] + CAP["outer_belt"]
CAP["layout_target_inside"] = "約 215–220（GPT 建議作布局參考）；差額以公共空間、院落、菜圃吸收"
b = WALL_POLY.bounds
OUT = {"version": "PLAN-01 study r6 SC+N-D3 master", "date": "2026-12-18", "status": "研究總圖，非定案；待 Elea 與 GPT 審",
       "units": "m", "origin": "倉前空地中心", "axes": "X+東 Y+北",
       "extent": {"ew_m": round(b[2] - b[0]), "ns_m": round(b[3] - b[1]), "ratio": round((b[2] - b[0]) / (b[3] - b[1]), 2),
                  "walled_centerline_m2": round(WALL_POLY.area), "note": "面積為牆中心線所圍，非淨可建地"},
       "nodes": N, "roads": [{"id": r, "name": nm, "class": c, "width_m": w, "nodes": s, "length_m": round(LineString([N[k] for k in s]).length, 1)} for r, nm, c, w, s in ROADS],
       "links": LINKS,
       "wall": {"centerline_loop": WALL_LOOP, "segments": WALL_SEGMENTS, "thickness_m": WALL_T, "height_m": WALL_H,
                "openings": {k: {"node": v[0], "xy": N[v[0]], "clear_width_m": v[1], "note": v[2]} for k, v in OPENINGS.items()},
                "mill_as_wall": "(-195,-19)～(-195,-31) 由磨坊西牆接續"},
       "landmarks": L, "mayor_property": MAYOR_PROP, "green_belt_m2": round(GREEN_BELT.area), "mill_yard": MILL_YARD, "wheel": WHEEL,
       "revetments": REVET, "creek": {"centerline": CREEK, "width_m": CREEK_W, "note": "只調整鎮旁河段 y≈+130～-130；上游 (-262,225) 與下游 (-295,-205) 端點與第四輪相同"},
       "outer_belt_houses": OUTER_HOUSES, "routes": RT, "mayor_timing": MAYOR_T, "capacity": CAP}
json.dump(OUT, open("master_nd3.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({"extent": OUT["extent"], "capacity": CAP, "mayor": MAYOR_T, "green": OUT["green_belt_m2"]}, ensure_ascii=False, indent=1))
for r in RT: print(r["route"], r["walk_m"], r["straight_sum_m"], r["via"], r.get("min_at_2.0", ""), r.get("min_at_1.6", ""))

# ---- 共享節點檢查 ----
issues = []
used = {k for _, _, _, _, s in ROADS for k in s}
for rid, nm, cls, w, seq in ROADS:
    for end in (seq[0], seq[-1]):
        deg = len([1 for v, _, k in G.get(end, []) if k != "接"])
        if deg < 2 and not end.startswith(("X", "R8_b")): issues.append(f"[設計盡頭] {rid} 端點 {end}")
for rid, nm, cls, w, seq in ROADS:
    if cls == "城外路": continue
    ln = LineString([N[k] for k in seq])
    ln = ln.difference(unary_union([Point(N[v[0]]).buffer(7) for v in OPENINGS.values()] + [Point(N[k]).buffer(4) for k in ("R6_R4", "R6_R12", "R3_R6")]))
    if ln.is_empty: continue
    for s in WALL_SEGMENTS:
        if len(s) < 2: continue
        if ln.intersects(LineString(s)): issues.append(f"{rid} 與城牆相交（需確認僅經開口）")
    clr = min(LineString(s).distance(ln) for s in WALL_SEGMENTS if len(s) > 1) - w / 2 - WALL_T / 2
    if clr < 0.2: issues.append(f"{rid} 與城牆最小淨距 {clr:.2f} m")
OUT["checks"] = issues
json.dump(OUT, open("master_nd3.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("CHECKS"); [print(" -", i) for i in issues]

# ---- 前幾輪方案以同一口徑重算（可比較） ----
import sys, io, contextlib
sys.path.insert(0, "../study_20261218_r5")
_g = {}
with contextlib.redirect_stdout(io.StringIO()):
    _cwd = __import__("os").getcwd(); __import__("os").chdir("../study_20261218_r5")
    exec(open("round5.py", encoding="utf-8").read().split("# ---------- 圖 ----------")[0], _g)
    __import__("os").chdir(_cwd)
def cap_other(poly, prop, rs, mill_x):
    main = unary_union([LineString(r["pts"]).buffer(r["w"] / 2, cap_style=2) for r in rs if r["cls"] == "主路"]).intersection(poly)
    c = capacity(poly, prop, None, mill_x, main); c["inside_total"] = c["density_houses"] + 1; return c
COMP = {}
nc = _g["NORTH"]["N-C 整段收攏＋鎮長家後院北延"]
pc = _g["outline"](nc); mc = nc["mayor_compound"]
COMP["N-C（第四輪）"] = cap_other(pc, (mc[0], mc[1], mc[2], mc[3]), _g["roads_for"]("N-C 整段收攏＋鎮長家後院北延"), -222)
for k, v in _g["RES"].items():
    COMP[k + "（第五輪）"] = cap_other(v["poly"], v["prop"], v["rs"], -187 if v["W"] else -222)
COMP["N-D3 研究總圖（第六輪）"] = CAP
OUT["capacity_comparison_same_basis"] = {k: {"walled_m2": v["walled_m2"], "inside_total": v["inside_total"], "zones": v["zones"]} for k, v in COMP.items()}
json.dump(OUT, open("master_nd3.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in COMP.items(): print(k, v["walled_m2"], v["inside_total"], v["zones"])
