# -*- coding: utf-8 -*-
"""PLAN-01 第五輪研究（Claude 2026-12-18）：方案 N-D「鎮長家北移、城更圓」。
依 Elea 意見：鎮長家往北挪，讓城鎮更接近圓；鎮長家與北牆之間可有小庭院、樹木；
守衛室、診療所、鎮長家三棟之間至少隔一條小巷。研究用，非定案；不覆蓋前幾輪。"""
import sys, io, contextlib, json, math
sys.path.insert(0, "../study_20261218_r4"); sys.path.insert(0, "../src"); sys.path.insert(0, "../study_20261218")
with contextlib.redirect_stdout(io.StringIO()):
    exec(open("../study_20261218_r4/round4.py", encoding="utf-8").read().split("OUT = {v: capacity(v)")[0])
from shapely.geometry import Polygon, LineString, box
from shapely.ops import unary_union
D = math.dist

def shift_pts(pts, west=0, east=0):
    out = []
    for x, y in pts:
        if x < -140: x += west
        elif x > 150: x += east
        out.append((round(x, 2), y))
    return out

VAR = {
 "N-D1 北牆原位、鎮長家北移 35 m": {"north": NORTH["v001"]["pts"], "gate": (-40, 161.04), "dy": 35, "prop_top": 147, "west": 0, "east": 0},
 "N-D2 北牆外推、鎮長家北移 45 m": {"north": [E_GATE, (212, 95), (165, 150), (60, 182), (-40, 185), (-150, 172), (-225, 125), (-234.24, 30)],
                               "gate": (-40, 185), "dy": 45, "prop_top": 170, "west": 0, "east": 0},
 "N-D3 ＝D2＋東西各內收（概念）": {"north": [E_GATE, (212, 95), (165, 150), (60, 182), (-40, 185), (-150, 172), (-225, 125), (-234.24, 30)],
                               "gate": (-40, 185), "dy": 45, "prop_top": 170, "west": 35, "east": -27},
}
GUARD = (9, 30, 3.5, 4.5); CLINIC = (13, 51, 9, 7)
L1 = [(25, 41), (0, 41)]                        # 守衛室與診療所之間新增小巷（2.5 m）

def build(name):
    v = VAR[name]; W, E = v["west"], v["east"]
    eg = (E_GATE[0] + E, E_GATE[1])
    north = [eg] + shift_pts(v["north"][1:], W, E)
    south_e = shift_pts(SOUTH_E[:-1], W, E) + [eg]
    mnw, msw = (MILL_NW[0] + W, MILL_NW[1]), (MILL_SW[0] + W, MILL_SW[1])
    west_n = [shift_pts([WEST_N[0]], W, E)[0], mnw]
    south_w = [msw] + shift_pts(SOUTH_W[1:], W, E)
    poly = Polygon(south_e + north[1:] + west_n[1:] + south_w).buffer(0)
    my = 71 + v["dy"]
    house = (-1, my, 22, 16)                                    # 鎮長宅建物（示意）
    prop = (-20, 20, my - 12, v["prop_top"])                     # 宅院含前院、後院庭樹
    g = v["gate"]
    rs = []
    for r in roads_for("N-B 整段收攏"):
        r = dict(r); r["pts"] = shift_pts(r["pts"], W, E)
        if r["id"] == "R1": r["pts"][-1] = eg
        if r["id"] == "R2": r["pts"] = [(-22, 12.5), (-22, 62), (-30, 100), (-36, 140), g] if g[1] > 170 else [(-22, 12.5), (-22, 62), (-32, 122), g]
        if r["id"] == "X1": r["pts"] = [g, (g[0] - 5, g[1] + 35), (g[0] - 15, g[1] + 75)]
        if r["id"] == "X3": r["pts"] = [eg, (eg[0] + 25, 14), (eg[0] + 70, 22), (eg[0] + 100, 28)]
        if r["id"] == "R12": r["pts"][0] = (122, 140)
        if r["id"] == "R11": r["pts"] = [(60, 58), (122, 91.5), (180 + E, 100)]
        if r["id"] == "R9": r["pts"] = [(-128, 150), (-122, 12.5), (-122, -12.4)]
        rs.append(r)
    rs.append(R("L1", "守衛室—診療所間小巷", "巷", 2.5, L1))
    rs.append(R("R15", "鎮長宅前巷（宅院南側）", "巷", 3.0, [(-22, my - 14.5), (40, my - 14.5)]))
    nonres = [box(-18, 14.5, 0, 46), box(3, 15.5, 22, 39.5), box(5, 43.5, 22, 56.5), box(prop[0], prop[2], prop[1], prop[3]),
              box(-20, -22.5, 20, 9.5), box(-230 + W, -33, -200 + W, -17)]
    nr = unary_union(nonres).intersection(poly)
    main = unary_union([LineString(r["pts"]).buffer(r["w"] / 2, cap_style=2) for r in rs if r["cls"] == "主路"]).intersection(poly)
    res = poly.difference(nr).difference(main)
    BIG = 1000
    zones = {"T01": box(-22, 12.5, 60, BIG), "T02": box(-BIG, 12.5, -22, BIG), "T03": box(60, -BIG, BIG, BIG),
             "T04": box(-22, -BIG, 60, 12.5), "T05": box(-BIG, -BIG, -22, 12.5)}
    zh = {k: round(z.intersection(res).area / 1e4 * DENS[k]) for k, z in zones.items()}
    b = poly.bounds
    # 鎮長 N4：院門（宅院西側）→R2→西巷→後巷→側門；回程至木架後方 33 m
    gate_m = (-20, my)
    out_m = D(gate_m, (-22, my)) + (my - 12.5 if my <= 62 else D((-22, my), (-22, 62)) + 49.5) + 36.5 + 35 + 3.5
    cases = []
    for vm, ks in ((2.0, 15), (1.6, 20)):
        t = out_m / vm + ks + 33 / 1.3
        cases.append({"speed": vm, "after_alarm_s": round(t), "after_guard_s": round(t - 25)})
    wall = LineString(north)
    gap = wall.distance(box(prop[0], prop[2], prop[1], prop[3])) - 1.2
    sd_mill = 256 - W                              # 側門→磨坊（近似：晾衣竿巷西段縮短）
    guard_route = 608 + 2 * E + 2 * 30 if E else 608   # 東門內收 |E| 省兩趟，藥棚外移 30 m 加兩趟
    return dict(poly=poly, north=north, south_e=south_e, south_w=south_w, west_n=west_n, rs=rs, house=house, prop=prop, my=my, eg=eg, W=W,
                nums={"walled_m2": round(poly.area), "ew_m": round(b[2] - b[0]), "ns_m": round(b[3] - b[1]), "ratio": round((b[2] - b[0]) / (b[3] - b[1]), 2),
                      "houses_inside": sum(zh.values()), "zones": zh, "north_gate": g, "mayor_house_center": (-1, my),
                      "mayor_property": prop, "property_to_wall_clear_m": round(gap, 1), "mayor_outbound_m": round(out_m), "mayor_cases": cases,
                      "guard_to_clinic_clear_m": round(47.5 - 32.25, 2), "clinic_to_property_clear_m": round(prop[2] - 54.5, 1),
                      "side_door_to_mill_m_approx": sd_mill, "guard_11min_route_m_approx": guard_route})
RES = {k: build(k) for k in VAR}
json.dump({k: v["nums"] for k, v in RES.items()}, open("round5_numbers.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in RES.items(): print(k, v["nums"])

# ---------- 圖 ----------
def draw(name, fn, title):
    b = RES[name]
    s = Svg(-305, 345, -110, 270, 2000, "")
    s.grid(10, 50)
    s.line([(x + (b["W"] if y > -100 else 0) * 0, y) for x, y in CREEK], "#9cc3d9", 8) if b["W"] == 0 else s.line(shift_pts(CREEK, b["W"], 0) if False else [(x + b["W"], y) for x, y in CREEK], "#9cc3d9", 8)
    for r in b["rs"]:
        s.line(r["pts"], "#9a8d72", r["w"] + 0.4); s.line(r["pts"], "#c2b59b" if r["cls"] == "主路" else "#d6cbb3", r["w"])
    for seg in (b["south_e"], b["south_w"], b["west_n"], b["north"]): s.line(seg, "#4a4036", 2.4)
    s.line(NORTH["v001"]["pts"], "#b5ab98", 0.8, dash="4 3")
    x0, x1, y0, y1 = b["prop"]
    s.raw(f'<rect x="{x0}" y="{-y1}" width="{x1-x0}" height="{y1-y0}" fill="#cfe0b4" fill-opacity="0.6" stroke="#6b8f4e" stroke-width="0.5"/>')
    for i in range(7):
        for j in range(2):
            s.raw(f'<circle cx="{x0 + 4 + i * 5.3}" cy="{-(y1 - 4 - j * 6)}" r="2.2" fill="#8ab17d" fill-opacity="0.8"/>')
    hx, hy, hw, hd = b["house"]; s.rect(hx, hy, hw, hd, "#c7a27c")
    for k in G.CORE_KEYS - {"mayor_house"}:
        L = G.LANDMARKS[k]; x, y = L["xy"]
        if L.get("kind") == "open": s.rect(x, y, L["w"], L["d"], "#efe6d2", "#8a7a5c", 0.3)
        elif L.get("kind") != "round": s.rect(x, y, L["w"], L["d"], "#a9927a")
    s.rect(2, -31.4, 7, 6, "#a9927a")
    s.rect(-187 if b["W"] else -222, -25, 16, 12, "#c7a27c")
    g = b["nums"]["north_gate"]; s.raw(f'<rect x="{g[0]-5}" y="{-g[1]-4}" width="10" height="8" fill="#6b5d4f"/>')
    eg = b["eg"]; s.raw(f'<rect x="{eg[0]-4}" y="{-eg[1]-5}" width="8" height="10" fill="#6b5d4f"/>')
    s.text(-1, hy - 1, "鎮長宅", 3, weight="bold"); s.text(-1, y1 - 16, "後院庭樹", 2.6, fill="#4a6b35")
    s.text(-48, g[1] + 2, "北門", 3, weight="bold", anchor="end")
    s.text(28, 43.5, "L1 小巷", 2.2, anchor="start", fill="#5a4e36")
    s.text(34, 35, "守衛室", 2.4, anchor="start"); s.text(34, 51, "診療所", 2.4, anchor="start")
    s.text(42, b["my"] - 17.5, "R15 宅前巷", 2.2, anchor="start", fill="#5a4e36")
    n = b["nums"]
    s.text(-300, 262, title, 5.5, weight="bold", anchor="start")
    s.text(-300, 254, f"城內 {n['walled_m2']/1e4:.1f} ha｜東西 {n['ew_m']} m × 南北 {n['ns_m']} m（{n['ratio']}:1）｜城內約 {n['houses_inside']} 戶＋城外 10–15 戶｜鎮長宅北移 {VAR[name]['dy']} m，宅院離城牆約 {n['property_to_wall_clear_m']} m", 3.3, anchor="start")
    s.text(-300, 247, "灰虛線為 v001 北牆。南緣、南路口、西溪、水車入溪依 Elea 定案。研究用，非定案。", 3.1, anchor="start", fill="#8a7f6a")
    s.scalebar(200, -100, 100, 20, 2.2)
    s.save(fn)
draw("N-D1 北牆原位、鎮長家北移 35 m", "r5_ND1.svg", "第五輪研究：N-D1 北牆原位、鎮長家北移 35 m")
draw("N-D2 北牆外推、鎮長家北移 45 m", "r5_ND2.svg", "第五輪研究：N-D2 北牆外推、鎮長家北移 45 m")
draw("N-D3 ＝D2＋東西各內收（概念）", "r5_ND3.svg", "第五輪研究：N-D3 ＝ D2 ＋ 東西各內收（磨坊東移 35 m、東門西移 27 m，概念）")
