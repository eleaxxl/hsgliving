# -*- coding: utf-8 -*-
"""PLAN-01 v001 第二輪比較研究草圖（Claude，2026-12-18）。不覆蓋 v001；座標皆為公尺，原點與 v001 相同。"""
import sys, json, math
sys.path.insert(0, "../src")
import geom as G
from shapely.geometry import Polygon, LineString, Point
FONT = "Noto Sans CJK TC, sans-serif"

# ---------- 方案 SB：南緣沿後巷、局部內凹；西牆貼溪 ----------
W_HEAD = (-26, -28); E_HEAD = (26, -28)          # 兩個牆頭（角樓），中間為南路口＋外城帶
MILL_SW = (-229, -31); MILL_NW = (-229, -19)
WALL_SB = [E_HEAD, (40, -34), (60, -38), (134, -42), (190, -45), (218, -30), (226.92, 12.5),
           (207.4, 87.84), (143.96, 136.64), (40, 158.6), (-40, 161.04), (-146.4, 153.72),
           (-225.7, 115.9), (-234.24, 30), MILL_NW]
WALL_SB_W = [MILL_SW, (-215, -52), (-150, -60), (-90, -55), (-40, -36), W_HEAD]
CREEK_SB = [(-262, 225), (-246, 150), (-240, 100), (-244, 30), (-237, -25), (-243, -70), (-262, -130), (-295, -205)]
OUTER_BELT = [W_HEAD, E_HEAD, (40, -45), (36, -70), (14, -84), (-28, -84), (-48, -66), (-44, -44)]
MILL = (-222, -25, 16, 12)                          # 中心 x, y, 東西, 南北
MILL_YARD = [(-214, -33), (-200, -33), (-200, -17), (-214, -17)]
R1_EXT = [(-146.4, 12.5), (-185, 8), (-203, -6), (-206, -17)]
GATE_OPENINGS = {"北門": ((-40, 161.04), 3.6), "東門": ((226.92, 12.5), 3.6), "南路口（無門樓）": (((W_HEAD[0]+E_HEAD[0])/2, -28), 52)}

encl = WALL_SB + [MILL_SW] + WALL_SB_W[1:]
poly_sb = Polygon(encl)
poly_v1 = Polygon(G.WALL_SEGMENTS[0])
belt = Polygon(OUTER_BELT)

def zarea(poly):
    out = {}
    for k, z in G.ZONES.items():
        out[k] = round(Polygon(z["poly"]).buffer(0).intersection(poly).area)
    return out
nums = {
  "v001": {"walled_m2": round(poly_v1.area), "ew_m": round(poly_v1.bounds[2]-poly_v1.bounds[0]), "ns_m": round(poly_v1.bounds[3]-poly_v1.bounds[1]), "zones_clipped_m2": zarea(poly_v1)},
  "SB": {"walled_m2": round(poly_sb.area), "outer_belt_m2": round(belt.area), "ew_m": round(poly_sb.bounds[2]-poly_sb.bounds[0]),
         "ns_wall_m": round(poly_sb.bounds[3]-poly_sb.bounds[1]), "ns_with_belt_m": round(161.04+84), "zones_clipped_m2": zarea(poly_sb)},
}
# 分區交疊/缺口檢查（v001）
zs = {k: Polygon(z["poly"]).buffer(0) for k, z in G.ZONES.items()}
ov = {}
ks = list(zs)
for i in range(len(ks)):
    for j in range(i+1, len(ks)):
        a = zs[ks[i]].intersection(zs[ks[j]]).area
        if a > 1: ov[f"{ks[i]}∩{ks[j]}"] = round(a)
union = zs[ks[0]]
for k in ks[1:]: union = union.union(zs[k])
nums["v001_zone_check"] = {"overlaps_m2": ov, "gap_inside_wall_m2": round(poly_v1.difference(union).area), "outside_wall_m2": round(union.difference(poly_v1).area)}

# ---------- 鎮長路線（N4 必經點）與守衛到場 ----------
def plen(P): return sum(math.dist(p, q) for p, q in zip(P, P[1:]))
mayor_out = [(-16, 74), (-22, 62), (-22, 12.5), (-22, -24), (13, -24), (13, -20.5)]   # 院門→鐘樓西巷→空地西緣→後巷東行→側門
mayor_back = [(13, -20.5), (13, -24), (22, -24), (22, -6), (20, -5)]                   # 側門→後巷→東巷北上→木架後方
guard_back = [(13, 54.5), (13, 58), (25, 58), (25, 12.5), (11, 6)]
lo, lb, lg = plen(mayor_out), plen(mayor_back), plen(guard_back)
cases = []
for vm, key_s in ((1.6, 20), (2.0, 15), (1.3, 30)):
    t_mayor = lo/vm + key_s + lb/1.3
    t_guard = lg/3.0
    cases.append({"mayor_speed": vm, "key_seconds": key_s, "mayor_appears_s_after_alarm": round(t_mayor), "guard_arrives_s_after_alarm": round(t_guard), "gap_s": round(t_mayor - t_guard)})
nums["mayor_N4"] = {"outbound_m": round(lo), "return_m": round(lb), "guard_clinic_to_yard_m": round(lg), "cases": cases}

# ---------- 住宅街廓樣本 ----------
BLOCKS = {
  "B1 東側密集（T03）": {"block": (60, 44), "lots": "兩排背對背，面寬 7 × 進深 20", "houses": 16},
  "B2 西側稀疏（T02）": {"block": (60, 50), "lots": "北側一排面寬 10 × 進深 25；南側菜圃＋3 戶", "houses": 9},
  "B3 晾衣竿巷（T05）": {"block": (50, 40), "lots": "兩排面寬 8 × 進深 18，中間晾衣院", "houses": 11},
}
for b in BLOCKS.values():
    b["gross_ha"] = round(b["block"][0]*b["block"][1]/10000, 3); b["per_ha"] = round(b["houses"]/b["gross_ha"])
nums["blocks"] = BLOCKS
z = nums["SB"]["zones_clipped_m2"]
dens = {"T01": 10, "T02": 28, "T03": 50, "T04": 35, "T05": 40}
public = {"T01": 9000, "T04": 3500, "T05": 600}     # 公共核心／糧倉／磨坊院等非住宅
road_share = 0.12
cap = {k: round(max(0, z[k]*(1-road_share) - public.get(k, 0))/10000*dens[k]) for k in z}
cap["外城帶"] = round(belt.area*(1-road_share)/10000*25)
nums["SB_capacity_estimate"] = {"density_per_ha": dens, "houses": cap, "total": sum(cap.values())}
json.dump(nums, open("study_numbers.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(nums, ensure_ascii=False, indent=1))

# ---------- 繪圖工具 ----------
class Svg:
    def __init__(s, x0, x1, y0, y1, scale, title):
        s.o = []; s.x0, s.x1, s.y0, s.y1 = x0, x1, y0, y1
        s.o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{(x1-x0)*1000/scale:.0f}mm" height="{(y1-y0)*1000/scale+0:.0f}mm" viewBox="{x0} {-y1} {x1-x0} {y1-y0}">')
        s.o.append(f'<rect x="{x0}" y="{-y1}" width="{x1-x0}" height="{y1-y0}" fill="#fbf8f1"/>')
        s.scale = scale; s.title = title
    def P(s, pts): return " ".join(f"{x:.2f},{-y:.2f}" for x, y in pts)
    def raw(s, t): s.o.append(t)
    def line(s, pts, c, w, dash=None, op=1, cap="round"):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        s.o.append(f'<polyline points="{s.P(pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-opacity="{op}" stroke-linecap="{cap}" stroke-linejoin="round"{d}/>')
    def poly(s, pts, fill, stroke="#2e2620", w=0.3, op=1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        s.o.append(f'<polygon points="{s.P(pts)}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{w}"{d}/>')
    def rect(s, cx, cy, w, d, fill, stroke="#2e2620", sw=0.3):
        s.o.append(f'<rect x="{cx-w/2:.2f}" y="{-cy-d/2:.2f}" width="{w}" height="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def text(s, x, y, t, size, anchor="middle", fill="#222", weight="normal", rot=0):
        tr = f' transform="rotate({rot} {x:.2f} {-y:.2f})"' if rot else ""
        s.o.append(f'<text x="{x:.2f}" y="{-y:.2f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}" paint-order="stroke" stroke="#fbf8f1" stroke-width="{size*0.25:.2f}" font-family="{FONT}"{tr}>{t}</text>')
    def grid(s, step, major):
        for x in range(math.ceil(s.x0/step)*step, int(s.x1)+1, step):
            m = x % major == 0
            s.line([(x, s.y0), (x, s.y1)], "#d8cfbd" if m else "#efe9dd", (0.3 if m else 0.12)*s.scale/2000, cap="butt")
        for y in range(math.ceil(s.y0/step)*step, int(s.y1)+1, step):
            m = y % major == 0
            s.line([(s.x0, y), (s.x1, y)], "#d8cfbd" if m else "#efe9dd", (0.3 if m else 0.12)*s.scale/2000, cap="butt")
    def scalebar(s, x, y, L, step, h):
        n = int(L/step)
        for i in range(n):
            s.rect(x+step*i+step/2, y, step, h, "#4a4036" if i % 2 == 0 else "#fbf8f1", "#4a4036", h*0.1)
            s.text(x+step*i, y-h*2.2, f"{i*step:g}", h*1.3)
        s.text(x+L, y-h*2.2, f"{L:g} m", h*1.3)
    def save(s, name):
        s.o.append("</svg>"); open(name, "w", encoding="utf-8").write("\n".join(s.o))

# 共用：核心建物
def core(s, label=True, fs=2.6):
    for k in G.CORE_KEYS:
        L = G.LANDMARKS[k]; x, y = L["xy"]
        if L.get("kind") == "open": s.rect(x, y, L["w"], L["d"], "#efe6d2", "#8a7a5c", 0.3)
        elif L.get("kind") == "round": s.raw(f'<circle cx="{x}" cy="{-y}" r="0.9" fill="#5f97b8"/>')
        else: s.rect(x, y, L["w"], L["d"], "#a9927a")
        if label and k not in ("well",): s.text(x, y-0.9, L["name"], fs, weight="bold")

def roads(s, ids=None, color="#d6cbb3", extra=None):
    for r in G.ROADS:
        if ids and r["id"] not in ids: continue
        s.line(r["pts"], "#9a8d72", r["w"]+0.4); s.line(r["pts"], color, r["w"])
    for pts, w in (extra or []):
        s.line(pts, "#9a8d72", w+0.4); s.line(pts, "#c2b59b", w)

# ---------- 圖一：全鎮輪廓比較 v001 vs SB ----------
s = Svg(-305, 345, -235, 255, 2000, "")
s.grid(10, 50)
s.line(G.CREEK, "#9cc3d9", 8, op=0.35); s.line(CREEK_SB, "#9cc3d9", 8)
s.poly(G.WALL_SEGMENTS[0], "none", "#8a7f6a", 1.2, dash="4 3")
s.poly(OUTER_BELT, "#e9c46a", "#b08a2e", 0.5, op=0.35, dash="2 1.5")
s.line(WALL_SB, "#4a4036", 2.4); s.line(WALL_SB_W, "#4a4036", 2.4)
roads(s, extra=[(R1_EXT, 6)])
core(s, label=False)
s.rect(*MILL, "#c7a27c")
for (x, y) in (W_HEAD, E_HEAD): s.raw(f'<rect x="{x-2.5}" y="{-y-2.5}" width="5" height="5" fill="#4a4036"/>')
s.text(0, -96, "外城帶（不設城牆，屋背與石籬為界）", 4, fill="#8a6a1e", weight="bold")
s.text(0, -40, "南路口", 3.5, weight="bold")
s.text(-60, -120, "v001 南牆（虛線）", 4, fill="#8a7f6a")
s.text(-150, -82, "SB 西南牆", 4, fill="#4a4036", weight="bold")
s.text(120, -60, "SB 東南牆", 4, fill="#4a4036", weight="bold")
s.text(-262, 120, "西溪改貼西牆", 4, fill="#3d6f8c", rot=-84, weight="bold")
s.text(-170, 0, "R1 西延至磨坊院", 3.5, fill="#5a4e36", rot=-25)
s.text(0, 238, "研究草圖一：全鎮輪廓比較（v001 虛線 vs 方案 SB 實線）", 7, weight="bold")
sb = nums["SB"]; v1 = nums["v001"]
s.text(0, 228, f"v001：城內 {v1['walled_m2']/1e4:.1f} ha｜SB：城內 {sb['walled_m2']/1e4:.1f} ha＋外城帶 {sb['outer_belt_m2']/1e4:.2f} ha；東西 {sb['ew_m']} m，南北 {sb['ns_wall_m']} m（含外城帶 {sb['ns_with_belt_m']} m）", 4.2)
s.text(0, -222, "比較用，不覆蓋 v001；未定案。核心座標不動。", 4, fill="#d62828")
s.scalebar(200, -205, 100, 20, 2.2)
s.save("study1_outline_compare.svg")

# ---------- 圖二：南緣局部 1:500 ----------
s = Svg(-75, 75, -95, 45, 500, "")
s.grid(5, 10)
s.poly(OUTER_BELT, "#e9c46a", "#b08a2e", 0.25, op=0.25, dash="1.5 1")
roads(s, ids={"R1", "R3", "R4", "R6", "R7", "R8"})
s.line([(-8, -24), (-6, -46), (-4, -86)], "#9a8d72", 4.4); s.line([(-8, -24), (-6, -46), (-4, -86)], "#d6cbb3", 4)
s.line(WALL_SB[:4], "#4a4036", 2.4); s.line(WALL_SB_W[-3:], "#4a4036", 2.4)
for (x, y) in (W_HEAD, E_HEAD): s.raw(f'<rect x="{x-2.5}" y="{-y-2.5}" width="5" height="5" fill="#4a4036"/>')
core(s, fs=1.6)
# 外城帶住宅示意
for (x, y, w, d) in [(-16, -33, 7, 6), (13, -33, 7, 6), (-20, -55, 8, 7), (12, -56, 8, 7), (-32, -70, 7, 6), (25, -70, 7, 6)]:
    s.rect(x, y, w, d, "#d8c3a5")
for pts in ([(-46, -44), (-48, -66), (-28, -84)], [(40, -45), (36, -70), (14, -84)]):
    s.line(pts, "#8a6a1e", 0.4, dash="1 0.6")
s.text(-36, -29, "西牆頭（角樓）", 1.4, weight="bold"); s.text(37, -29, "東牆頭（角樓）", 1.4, weight="bold")
s.text(2, -38.6, "艾倫家：門朝北直開後巷，與側門之間無牆", 1.3, fill="#8a1c1c")
s.text(-1, -45, "南路口：兩牆頭之間約 52 m，無門樓", 1.5, weight="bold")
s.text(-9.5, -78, "南路→南村", 1.4, rot=-87)
s.text(-44, -58, "外城帶石籬", 1.3, fill="#8a6a1e", rot=-80)
s.text(13, -22.6, "側門", 1.1, fill="#d62828")
s.text(72, -44, "東南牆（往東離後巷 8–12 m，可放一排背牆住宅）", 1.3, anchor="end")
s.text(0, 41, "研究草圖二：南緣、後巷、艾倫家與南路口（1:500）", 2.8, weight="bold")
s.text(0, 37.5, "方案 SB：城牆在後巷南緣兩端收頭；艾倫家所在的外城帶在牆線外，但與後巷之間沒有牆。", 1.7)
s.scalebar(40, -90, 20, 5, 0.8)
s.save("study2_south_edge.svg")

# ---------- 圖三：磨坊、水車、溪岸、城牆 1:500 ----------
s = Svg(-262, -180, -60, 20, 500, "")
s.grid(5, 10)
s.line(CREEK_SB, "#9cc3d9", 8, cap="butt"); s.line(CREEK_SB, "#5f97b8", 0.25, dash="2 1.5")
s.line(WALL_SB[-3:], "#4a4036", 2.4); s.line(WALL_SB_W[:3], "#4a4036", 2.4)
s.poly(MILL_YARD, "#efe6d2", "#8a7a5c", 0.25, dash="1 0.6")
s.line(R1_EXT, "#9a8d72", 6.4); s.line(R1_EXT, "#c2b59b", 6)
r7 = [p for p in next(r for r in G.ROADS if r["id"] == "R7")["pts"]][-2:]
s.line(r7, "#9a8d72", 3.4); s.line(r7, "#e4dccb", 3)
s.rect(*MILL, "#c7a27c")
s.rect(-231.2, -25, 2.0, 8, "#7fb3cf", "#2e2620", 0.2)          # 水車槽
s.rect(-231.2, -25, 1.2, 5.0, "#6b5d4f", "#2e2620", 0.2)        # 水車（側視為 5 m 直徑，俯視為 1.2 m 寬）
s.line([(-231.2, -25), (-226, -25)], "#2e2620", 0.3)
s.text(-222, -25.6, "磨坊 16 × 12 m", 2.0, weight="bold")
s.text(-207, -33.5, "磨坊院（糧車迴轉）", 1.8)
s.text(-236.5, -31, "水車槽 2 × 8 m", 1.6, anchor="end")
s.text(-236.5, -34, "下射式水車 直徑 5 m、寬 1.2 m", 1.6, anchor="end")
s.text(-232, -12, "城牆北段收頭於磨坊西北角", 1.7, anchor="start")
s.text(-226, -44, "城牆南段收頭於磨坊西南角", 1.7, anchor="start")
s.text(-195, 5, "R1 石子路西延", 2, rot=-35, fill="#5a4e36")
s.text(-195, -24.5, "R7 晾衣竿巷", 1.8, fill="#5a4e36", rot=8)
s.text(-244, 8, "西溪（東岸即牆腳）", 2.1, fill="#3d6f8c", rot=-85, weight="bold")
s.text(-221, 16, "研究草圖三：磨坊、水車、溪岸與城牆銜接（1:500）", 2.8, weight="bold")
s.scalebar(-200, -55, 20, 5, 0.8)
s.save("study3_mill_junction.svg")

# ---------- 圖四：住宅街廓樣本 1:500 ----------
s = Svg(-5, 205, -15, 75, 500, "")
def block(ox, oy, name, W, D, houses, gardens=(), court=None):
    s.rect(ox+W/2, oy+D/2, W+6, D+6, "#e4dccb", "#9a8d72", 0.2)
    s.rect(ox+W/2, oy+D/2, W, D, "#eef0e0", "#8a7f6a", 0.25)
    for g in gardens: s.rect(*g, "#cfe0b4", "#8ab17d", 0.15)
    if court: s.rect(*court, "#f3ead6", "#b09a70", 0.15)
    for (x, y, w, d) in houses: s.rect(x, y, w, d, "#c9a983")
    s.text(ox+W/2, oy+D+6.5, name, 2.6, weight="bold")
h = []
for i in range(8):
    h.append((5+3.75+i*7.5-3.75+3.5, 5+44-5, 6.6, 9)); h.append((5+i*7.5+3.5, 5+5, 6.6, 9))
block(5, 5, "B1 東側密集 60×44：16 戶，約 61 戶/ha", 60, 44, [(x, y, w, d) for (x, y, w, d) in h])
h = [(75+5+i*10, 5+50-5, 8, 9) for i in range(6)] + [(75+10+i*20, 5+5, 9, 8) for i in range(3)]
block(75, 5, "B2 西側稀疏 60×50：9 戶＋菜圃，約 30 戶/ha", 60, 50, h, gardens=[(105, 30, 56, 16)])
h = [(145+4+i*8.4, 5+40-4.5, 7, 8) for i in range(6)] + [(145+4+i*8.4+4, 5+4.5, 7, 8) for i in range(5)]
block(145, 5, "B3 晾衣竿巷 50×40：11 戶＋晾衣院，約 55 戶/ha", 50, 40, h, court=(170, 25, 30, 14))
s.text(100, 70, "研究草圖四：住宅街廓樣本（1:500，含四周半條路）", 3.4, weight="bold")
s.text(100, 65.5, "沿街連棟、背後院落；西疏東密。用來推估各區容量，不是逐棟定案。", 2.2)
s.scalebar(150, -10, 20, 5, 0.8)
s.save("study4_blocks.svg")
