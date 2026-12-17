# -*- coding: utf-8 -*-
"""PLAN-01 第四輪研究（Claude 2026-12-18）：SC 全鎮輪廓（Elea 定案南緣）＋北牆三案比較＋磨坊入溪修正＋住宅容量重算。
座標逐點寫明，不使用 S 外推。原點、軸向同 v001。不覆蓋 v001 與第二／三輪草圖。"""
import sys, io, contextlib, json, math
sys.path.insert(0, "../src"); sys.path.insert(0, "../study_20261218")
with contextlib.redirect_stdout(io.StringIO()):
    exec(open("../study_20261218/study.py", encoding="utf-8").read().split("# ---------- 圖一")[0])
from shapely.geometry import Polygon, LineString
from shapely.ops import unary_union
D = math.dist

# ---------- 固定部分（Elea 定案） ----------
WALL_Y = -27.2; OPEN_W = 4.5; OX = -6.5
E_GATE = (226.92, 12.5)
MILL_NW, MILL_SW = (-230, -19), (-230, -31)
SOUTH_E = [(OX + OPEN_W/2 + 1.2, WALL_Y), (60, WALL_Y), (122, -32.5), (160, -36), (200, -30), (220, -12), E_GATE]
SOUTH_W = [MILL_SW, (-200, -44), (-150, -46), (-90, -40), (-40, -30), (-22, WALL_Y), (OX - OPEN_W/2 - 1.2, WALL_Y)]
WEST_N = [(-234.24, 30), MILL_NW]
CREEK = [(-262, 225), (-250, 150), (-244, 100), (-241, 30), (-234, -25), (-240, -60), (-262, -130), (-295, -205)]

# ---------- 北牆三案（東門→北→西，止於 (-234.24,30)） ----------
NORTH = {
 "v001": {"gate": (-40, 161.04), "pts": [E_GATE, (207.4, 87.84), (143.96, 136.64), (40, 158.6), (-40, 161.04), (-146.4, 153.72), (-225.7, 115.9), (-234.24, 30)],
          "mayor_compound": (-16, 14, 62, 86)},
 "N-A 局部內凹": {"gate": (-40, 125), "pts": [E_GATE, (207.4, 87.84), (143.96, 136.64), (90, 140), (50, 118), (20, 101), (-20, 101), (-40, 125), (-80, 150), (-146.4, 153.72), (-225.7, 115.9), (-234.24, 30)],
          "mayor_compound": (-16, 14, 62, 86)},
 "N-B 整段收攏": {"gate": (-40, 125), "pts": [E_GATE, (205, 75), (175, 102), (110, 120), (40, 125), (-40, 125), (-90, 128), (-170, 122), (-226, 95), (-234.24, 30)],
          "mayor_compound": (-16, 14, 62, 86)},
 "N-C 整段收攏＋鎮長家後院北延": {"gate": (-40, 125), "pts": [E_GATE, (205, 75), (175, 102), (110, 120), (40, 125), (-40, 125), (-90, 128), (-170, 122), (-226, 95), (-234.24, 30)],
          "mayor_compound": (-20, 20, 62, 112.5)},
}
def outline(north):
    return Polygon(SOUTH_E + north["pts"][1:] + WEST_N[1:] + SOUTH_W[:]).buffer(0)

# ---------- 道路（SC：截斷穿牆舊路、共享節點） ----------
def R(id, name, cls, w, pts): return {"id": id, "name": name, "cls": cls, "w": w, "pts": pts}
def roads_for(v):
    g = NORTH[v]["gate"]
    rs = [
     R("R1", "石子路（西延至磨坊院）", "主路", 6.0, [(-206, -17), (-203, -6), (-185, 8), (-146.4, 12.5), (-122, 12.5), (-22, 12.5), (25, 12.5), (115.9, 12.5), E_GATE]),
     R("R2", "北門路", "主路", 5.0, [(-22, 12.5), (-22, 62), (-30, 100), g] if g[1] < 140 else [(-22, 12.5), (-22, 62), (-32, 122), g]),
     R("R3", "西巷", "次路", 3.5, [(-22, 12.5), (-22, 0), (-22, -24)]),
     R("R4", "東巷", "次路", 4.0, [(25, 58), (25, 12.5), (22, -8), (22, -24)]),
     R("R5", "診療所巷", "巷", 3.0, [(-22, 58), (25, 58), (60, 58)]),
     R("R6", "後巷", "巷", 3.0, [(-22, -24), (-8, -24), (13, -24), (22, -24), (60, -24), (122, -29.5)]),
     R("R7", "晾衣竿巷", "巷", 3.0, [(-22, 0), (-73.2, -6), (-122, -12.4), (-134.2, -14), (-183, -20), (-206, -24)]),
     R("R8", "南路（穿南路口）", "次路", 4.0, [(-8, -24), (OX, WALL_Y), (-5.5, -68), (-2, -150)]),
     R("R9", "西區南北街", "次路", 3.5, [(-122, 12.5), (-122, -12.4)] + ([(-134.2, 143.96)] if v == "v001" else [])),
     R("R10", "西區東西街", "巷", 2.5, [(-200, 60), (-122, 60), (-22, 62)]),
     R("R11", "東區北街", "次路", 3.5, [(60, 58), (122, 91.5), (183, 97.6)] if v in ("v001", "N-A 局部內凹") else [(60, 58), (122, 91.5), (170, 95)]),
     R("R12", "東區南北街", "次路", 3.5, [(122, 115 if v != "v001" else 131.76), (122, 91.5), (115.9, 12.5), (122, -29.5)]),
     R("R14", "西南巷（截至牆內）", "巷", 2.5, [(-73.2, -6), (-75, -36)]),
     R("X1", "往北坡、北橋、石溪", "城外路", 4.5, [g, (g[0] - 5, g[1] + 35), (g[0] - 15, g[1] + 75)]),
     R("X3", "東門外路（藥棚）", "城外路", 4.0, [E_GATE, (250, 14), (283, 21), (323, 28)]),
     R("S1", "城外住宅帶小徑", "巷", 1.5, [(-5.9, -36.5), (2, -36.5), (2, -34.6)]),
    ]
    if v == "v001": rs[8]["pts"] = [(-134.2, 143.96), (-122, 12.5), (-122, -12.4)]
    else: rs[8]["pts"] = [(-128, 118), (-122, 12.5), (-122, -12.4)]
    return rs

# ---------- 非住宅用地（逐項） ----------
def nonres(v):
    x0, x1, y0, y1 = NORTH[v]["mayor_compound"]
    items = {
     "議事廳＋鐘樓地": Polygon([(-18, 14.5), (0, 14.5), (0, 46), (-18, 46)]),
     "守衛室前庭＋診療所地": Polygon([(3, 15.5), (22, 15.5), (22, 56.5), (3, 56.5)]),
     "鎮長家宅院": Polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]),
     "糧倉＋倉前空地＋木架": Polygon([(-20, -22.5), (20, -22.5), (20, 9.5), (-20, 9.5)]),
     "磨坊＋磨坊院": Polygon([(-230, -33), (-200, -33), (-200, -17), (-230, -17)]),
    }
    return items
DENS = {"T01": 30, "T02": 24, "T03": 48, "T04": 40, "T05": 36}   # 毛密度（含區內支巷，戶/ha），依第三輪更正後樣本
def capacity(v):
    poly = outline(NORTH[v])
    nr = unary_union(list(nonres(v).values())).intersection(poly)
    main = unary_union([LineString(r["pts"]).buffer(r["w"]/2, cap_style=2) for r in roads_for(v) if r["cls"] == "主路"]).intersection(poly)
    res_land = poly.difference(nr).difference(main)
    zones = {}
    for k, z in G.ZONES.items():
        a = Polygon(z["poly"]).buffer(0).intersection(res_land).area
        zones[k] = {"res_m2": round(a), "houses": round(a/10000*DENS[k])}
    total = sum(z["houses"] for z in zones.values())
    gate = NORTH[v]["gate"]
    r2 = roads_for(v)[1]["pts"]
    north_route = D((-9, 14.5), (-22, 12.5)) + sum(D(p, q) for p, q in zip(r2, r2[1:]))
    x0, x1, y0, y1 = NORTH[v]["mayor_compound"]
    wall_line = LineString(NORTH[v]["pts"])
    gap = wall_line.distance(Polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])) - 1.2
    b = poly.bounds
    return {"walled_m2": round(poly.area), "ew_m": round(b[2]-b[0]), "ns_m": round(b[3]-b[1]), "ratio": round((b[2]-b[0])/(b[3]-b[1]), 2),
            "nonres_m2": round(nr.area), "main_road_m2": round(main.area), "residential_m2": round(res_land.area),
            "zones": zones, "houses_inside": total, "north_gate": gate,
            "bridgekeeper_house": (gate[0] - 15, gate[1] - 13), "council_to_north_gate_m": round(north_route),
            "mayor_compound_to_wall_clear_m": round(gap, 1)}
OUT = {v: capacity(v) for v in NORTH}
OUT["outer_belt"] = {"houses": "10–15（沿牆第一排 6–8，外側零散 4–7）"}
OUT["density_basis"] = "毛密度：街廓含四周各半條路（B1 66×50 → 48.5、B2 66×56 → 24.4、B3 56×46 → 42.7 戶/ha）。只另扣主路（R1、R2）路面與逐項列出的公共用地，不再另扣 12% 道路。"
json.dump(OUT, open("round4_numbers.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for v in NORTH: print(v, {k: OUT[v][k] for k in ("walled_m2", "ew_m", "ns_m", "ratio", "residential_m2", "houses_inside", "council_to_north_gate_m", "mayor_compound_to_wall_clear_m")})

# ---------- 圖一：北牆三案比較（SC 南緣） ----------
STY = {"v001": ("#b5ab98", "5 3", 1.0), "N-A 局部內凹": ("#d62828", "3 2", 1.4), "N-B 整段收攏": ("#2a6f97", "1.5 1.5", 1.4), "N-C 整段收攏＋鎮長家後院北延": ("#4a4036", None, 2.4)}
s = Svg(-305, 345, -150, 230, 2000, "")
s.grid(10, 50)
s.line(CREEK, "#9cc3d9", 8)
for r in roads_for("N-C 整段收攏＋鎮長家後院北延"):
    s.line(r["pts"], "#9a8d72", r["w"] + 0.4); s.line(r["pts"], "#d6cbb3" if r["cls"] != "主路" else "#c2b59b", r["w"])
s.line(SOUTH_E, "#4a4036", 2.4); s.line(SOUTH_W, "#4a4036", 2.4); s.line(WEST_N, "#4a4036", 2.4)
for v, (c, dash, w) in STY.items():
    s.line(NORTH[v]["pts"], c, w, dash=dash)
core(s, label=False)
s.rect(-222, -25, 16, 12, "#c7a27c")
x0, x1, y0, y1 = NORTH["N-C 整段收攏＋鎮長家後院北延"]["mayor_compound"]
s.raw(f'<rect x="{x0}" y="{-y1}" width="{x1-x0}" height="{y1-y0}" fill="#e9c46a" fill-opacity="0.35" stroke="#8a6a1e" stroke-width="0.5" stroke-dasharray="2 1"/>')
s.text(0, 104, "N-C 鎮長家後院", 3.2, fill="#8a6a1e", weight="bold")
for v in ("N-A 局部內凹", "N-B 整段收攏"):
    g = NORTH[v]["gate"]; s.raw(f'<rect x="{g[0]-5}" y="{-g[1]-4}" width="10" height="8" fill="#6b5d4f"/>')
g = NORTH["v001"]["gate"]; s.raw(f'<rect x="{g[0]-5}" y="{-g[1]-4}" width="10" height="8" fill="none" stroke="#b5ab98" stroke-width="0.8"/>')
s.text(-40, 115, "新北門", 3.2, weight="bold", anchor="end")
s.text(-46, 167, "v001 北門", 3, fill="#8a7f6a", anchor="end")
bk = OUT["N-B 整段收攏"]["bridgekeeper_house"]; s.rect(bk[0], bk[1], 8, 7, "#c7a27c"); s.text(bk[0] - 6, bk[1] - 1, "守橋人家", 3, anchor="end", weight="bold")
lx = 120
for i, (v, (c, dash, w)) in enumerate(STY.items()):
    y = 215 - i * 8
    s.line([(lx, y), (lx + 14, y)], c, w if w > 1 else 1, dash=dash)
    o = OUT[v]
    nm = "N-0 SC 南緣＋v001 北牆（對照）" if v == "v001" else v
    note = "（與 N-C 同輪廓）" if v.startswith("N-B") else ""
    s.text(lx + 17, y - 1.2, f"{nm}{note}：城內 {o['walled_m2']/1e4:.1f} ha、南北 {o['ns_m']} m、比例 {o['ratio']}:1、城內約 {o['houses_inside']} 戶", 3.1, anchor="start")
s.text(-300, 222, "第四輪研究圖一：北牆三案比較（南緣、西溪、磨坊均依 Elea 定案）", 5.5, weight="bold", anchor="start")
s.text(-300, 214, "實線為建議 N-C；南牆沿後巷、南路口 4.5 m 無門樓；舊 R13/R14 等穿南牆道路已截斷。研究用，非定案。", 3.4, anchor="start")
s.text(0, -60, "城外住宅帶（約 10–15 戶）", 3.4, fill="#8a6a1e", weight="bold")
s.scalebar(200, -140, 100, 20, 2.2)
s.save("r4_north_compare.svg")

# ---------- 圖二：磨坊入溪修正 1:500 ----------
s = Svg(-262, -190, -55, 15, 500, "")
s.grid(5, 10)
s.line(CREEK, "#9cc3d9", 8, cap="butt"); s.line(CREEK, "#5f97b8", 0.25, dash="2 1.5")
s.line(WEST_N, "#4a4036", 2.4); s.line(SOUTH_W[:3], "#4a4036", 2.4)
s.poly([(-214, -33), (-200, -33), (-200, -17), (-214, -17)], "#efe6d2", "#8a7a5c", 0.25, dash="1 0.6")
r1 = roads_for("N-C 整段收攏＋鎮長家後院北延")[0]["pts"][:4]; s.line(r1, "#9a8d72", 6.4); s.line(r1, "#c2b59b", 6)
r7 = [(-183, -20), (-206, -24)]; s.line(r7, "#9a8d72", 3.4); s.line(r7, "#e4dccb", 3)
s.rect(-222, -25, 16, 12, "#c7a27c")
s.line([(-230, -30), (-230, -20)], "#6b5d4f", 0.9)                       # 石基護岸（磨坊西牆腳）
s.rect(-231.2, -25, 1.2, 5.0, "#6b5d4f", "#2e2620", 0.2)                 # 水車：在溪中
s.line([(-231.2, -25), (-226, -25)], "#2e2620", 0.3)
for y in (-29, -21):                                                      # 局部護岸短牆，把水導向輪下
    s.line([(-230, y), (-233.5, y)], "#6b5d4f", 0.5)
s.text(-222, -25.6, "磨坊 16 × 12 m", 1.9, weight="bold")
s.text(-218, -46, "水車直接在溪中：輪中心 x −231.2，輪下部入水", 1.4, anchor="start")
s.text(-218, -48.5, "溪東岸＝磨坊西牆石基（x −230）；兩道短護岸導水", 1.4, anchor="start")
s.text(-229, -12.5, "城牆北段接磨坊西北角 (−230, −19)", 1.4, anchor="start")
s.text(-224, -40.5, "城牆南段接磨坊西南角 (−230, −31)", 1.4, anchor="start")
s.text(-207, -36, "磨坊院（卸貨／迴轉研究）", 1.5)
s.text(-226, 11, "第四輪研究圖二：磨坊、水車入溪修正（1:500）", 2.6, weight="bold")
s.scalebar(-212, -52, 20, 5, 0.8)
s.save("r4_mill_in_creek.svg")
