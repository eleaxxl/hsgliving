# -*- coding: utf-8 -*-
"""TOWN-02 T05 西南區（磨坊生活區）細部研究 v002｜Claude 2026-12-18｜1:500。以 PLAN-01 v002 為底，示意配置。"""
import json, math, random
from town02lib import *
from svgkit import Svg, PATTERNS
rng = random.Random(5050)
T05 = box(-200, -60, -22, 12.5).intersection(INNER)
LAUNDRY_COURT = box(-92, -26, -78, -14)          # 共用晾衣院（R14 西側，接 R7）
WASH = box(-171, -33, -166, -30.5)                # 洗衣石槽（候選），磨坊院東南角
CART_TURN = Point(-172, -25).buffer(5.5)
MILLB = box(-195, -31, -179, -19)
blockers = unary_union([road_buf(0.3), PUBLIC_U, LAUNDRY_COURT.buffer(0.3), MILLB.buffer(0.3)])
H = []
def go(pts, w, side, t, **kw): return place_along(pts, side, w, t, rng, H, blockers, **kw)
r7 = rpts("R7")
# Elea 12/18：石子路南側要有小鋪（住商混合，前店後住；後門開向晾衣竿巷）
shops = go([(-60, 12.5), (-118, 12.5)], 6, +1, "H-D", gap=(0, 1.0), trim=(0, 0), tag="石子路小鋪", yard=(2, 4), max_n=4)
# 磨坊路：作坊宅（麵包坊候選）與住宅
go([(-122, 12.5), (-140, 8), (-160, -6), (-171, -17)], 6, +1, "H-E", gap=(2, 4), trim=(5, 6), tag="磨坊路作坊", yard=(5, 8), max_n=2)

# S09：巷口原有四棟（R7 東端兩側各兩棟，連棟、緊鄰巷口）
s09 = go(r7, 3, +1, "H-C", gap=(0, 0.3), trim=(3, 0), tag="S09 既有", max_n=2) + go(r7, 3, -1, "H-C", gap=(0, 0.3), trim=(3, 0), tag="S09 既有", max_n=2)
# 晾衣竿巷兩側：連棟與一般住宅交錯，留晾衣空檔
go(r7, 3, +1, "H-B", gap=(2.5, 6), trim=(17, 6), tag="晾衣竿巷南側", yard=(8, 16))
go(r7, 3, -1, "H-C", gap=(1, 4), passage_every=3, passage_w=3, trim=(17, 6), tag="晾衣竿巷北側", yard=(4, 7))
# 石子路南側（T05 北緣）：面向主街，背對晾衣竿巷北排
go([(-22, 12.5), (-122, 12.5)], 6, +1, "H-B", gap=(4, 8), trim=(5, 5), tag="石子路南側", yard=(3, 5))
# R9 南段兩側、R14 兩側
go([(-122, 12.5), (-122, -12.4)], 3.5, +1, "H-A", gap=(2, 4), trim=(5, 4), tag="R9 南段")
go([(-122, 12.5), (-122, -12.4)], 3.5, -1, "H-A", gap=(2, 4), trim=(5, 4), tag="R9 南段")
go(rpts("R14"), 2.5, -1, "H-A", gap=(2, 4), trim=(4, 1), tag="R14", yard=(5, 8))
go(rpts("R14"), 2.5, +1, "H-A", gap=(2, 4), trim=(4, 1), tag="R14", yard=(5, 8))
H = [h for h in H if T05.contains(h["poly"].centroid)]
roads_u = road_buf(0.0)
houses_u = unary_union([h["poly"] for h in H])
yards_u = unary_union([h["yard"] for h in H if not h["yard"].is_empty]).difference(houses_u).difference(roads_u).intersection(T05)
land = T05.difference(PUBLIC_U).difference(roads_u).difference(LAUNDRY_COURT).difference(MILLB)
gardens = land.difference(houses_u).difference(yards_u)
bytype = {}
for h in H: bytype[h["type"]] = bytype.get(h["type"], 0) + 1
print("T05 houses", len(H), bytype)
# 晾衣設施 7 處：S09 巷口 3、巷中 2、共用晾衣院 2
LAUNDRY = [((-31, 3.6), (-31, -1.6)), ((-40, 3.2), (-40, -2.6)), ((-49, 2.0), (-49, -3.8)),
           ((-100, -6.5), (-100, -12)), ((-139, -11.5), (-139, -17.5)),
           ((-90, -16), (-80, -16)), ((-90, -22), (-80, -22))]
json.dump({"zone": "T05", "houses_total": len(H), "by_type": bytype, "s09_existing": len(s09), "shops_on_R1": len(shops),
           "houses": [{"type": h["type"], "tag": h["tag"], "footprint": [[round(a, 2), round(b, 2)] for a, b in list(h["poly"].exterior.coords)[:4]],
                       "door": [round(h["door"][0], 2), round(h["door"][1], 2)], "frontage_m": h["frontage"], "depth_m": h["depth"]} for h in H],
           "laundry_rigs": LAUNDRY, "laundry_court": list(LAUNDRY_COURT.exterior.coords), "wash_trough_candidate": list(WASH.exterior.coords),
           "cart_turn_radius_m": 5.5, "areas_m2": {"T05_inside_wall": round(T05.area), "yards": round(yards_u.area), "gardens": round(gardens.area)}},
          open("t05_detail_v002.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---------------- 繪圖 1:500 ----------------
s = Svg(-212, -12, -65, 22, 500); s.defs(PATTERNS); s.grid(5, 10)
for x in range(-210, -11, 10): s.text(x, 20.5, f"{x}", 1.1, fill="#8a7f6a", halo=False)
for y in range(-60, 21, 10): s.text(-211, y + 0.4, f"{y}", 1.1, anchor="start", fill="#8a7f6a", halo=False)
s.line(V["creek"]["centerline"], "#9cc3d9", 8, cap="butt"); s.line(V["creek"]["centerline"], "#5f97b8", 0.2, dash="2 1.5")
s.geom(gardens, None, pattern="garden"); s.geom(yards_u, "#f6efdf", "#a8987a", 0.12)
# 院落籬笆（後院邊緣）
for h in H:
    if not h["yard"].is_empty:
        for g in getattr(h["yard"], "geoms", [h["yard"]]):
            if g.geom_type == "Polygon": s.poly(list(g.exterior.coords), "none", "#8a6a3a", 0.12, dash="0.6 0.4")
s.geom(LAUNDRY_COURT, "#efe6d2", "#8a7a5c", 0.2, dash="1 0.6")
s.geom(box(-195, -33, -165, -17).difference(MILLB), "#efe6d2", "#8a7a5c", 0.2, dash="1 0.6")
s.geom(CART_TURN, "none", "#2a6f97", 0.2, dash="1 0.6")
s.geom(WASH, "#9cc3d9", "#2e2620", 0.15)
s.line([(-179, -28), (-171, -31.5)], "#5f97b8", 0.3, dash="0.8 0.5")
rcol = {"主路": "#c2b59b", "次路": "#d6cbb3", "巷": "#e4dccb", "小徑": "#ece4d3", "城外路": "#d9cfb9"}
for rid in ("R1", "R2", "R3", "R6", "R7", "R9", "R10", "R14", "R8"):
    r = ROADS[rid]; pts = rpts(rid); s.line(pts, "#9a8d72", r["width_m"] + 0.25); s.line(pts, rcol[r["class"]], r["width_m"])
for sg in V["wall"]["segments"]:
    if len(sg) > 1: s.line(sg, "#4a4036", 2.4, cap="butt")
# 磨坊、水車、護岸、石階、屋簷
s.geom(MILLB, "#8f7a62", "#2e2620", 0.3)
s.geom(box(-179, -27.5, -177.5, -22.5), "#bfb39b", "#6b5d4f", 0.1)          # 石階
for i in range(4): s.line([(-178.9 + i * 0.4, -27.3), (-178.9 + i * 0.4, -22.7)], "#6b5d4f", 0.08)
s.geom(box(-179, -28.5, -176.5, -21.5), "none", "#6b5d4f", 0.15, dash="0.5 0.3")  # 屋簷投影
s.rect(-196.2, -25, 1.2, 5, "#6b5d4f", "#2e2620", 0.15)
for y in (-29, -21): s.line([(-195, y), (-198.5, y)], "#6b5d4f", 0.4)
s.rect(-196.6, -31.2, 1.6, 2.6, "#c2a878", "#6b5d4f", 0.1)                    # 水車維修平台
# 糧車與故事動線
s.line([(-122, 12.5), (-140, 8), (-160, -6), (-171, -17), (-172, -21)], "#2a6f97", 0.5, dash="2 1")
s.line([(-22, -24), (-22, 0), (-73.2, -6), (-122, -12.4), (-140, -15), (-165, -24), (-177.5, -25)], "#c0392b", 0.3, dash="1.2 0.8")
# 房屋
for h in H:
    s.geom(h["poly"], "#c9a77c" if h["tag"] == "S09 既有" else TYPES[h["type"]][3], "#4a3a2a", 0.16)
    (a, b) = h["front"]; c = h["poly"].centroid
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    # 屋脊：平行街道
    nx, ny = h["normal"]; dd = h["depth"] / 2
    s.line([(a[0] + nx * dd, a[1] + ny * dd), (b[0] + nx * dd, b[1] + ny * dd)], "#7a6248", 0.1)
    s.rect(mx, my, 1.0, 0.5, "#7a2e1e", "none")
    if h["tag"] == "S09 既有": s.text(c.x, c.y - 0.5, "既有", 1.0, fill="#7a2e1e", weight="bold")
    elif h["type"] == "H-E": s.text(c.x, c.y - 0.5, "作坊", 1.1, fill="#fff", weight="bold", halo=False)
    elif h["type"] == "H-D": s.text(c.x, c.y - 0.5, "小鋪", 1.1, fill="#fff", weight="bold", halo=False)
for (p, q) in LAUNDRY:
    s.line([p, q], "#7a5c2e", 0.15); s.circle(p[0], p[1], 0.25, "#4a3a2a"); s.circle(q[0], q[1], 0.25, "#4a3a2a")
# 保護區
s.geom(Polygon([(-22, 6), (-56, 3), (-58, -12), (-22, -8)]), "none", "#d62828", 0.35, dash="1.5 0.8")
s.geom(box(-186, -36, -158, -10), "none", "#d62828", 0.35, dash="1.5 0.8")
# 標籤
s.text(-187, -25.5, "磨坊", 2.0, weight="bold", fill="#fff", halo=False)
s.text(-190, -45.5, "水車（入溪）", 1.3, anchor="start"); s.text(-190, -47.6, "維修平台：由磨坊內部出入，不另開牆洞", 1.1, anchor="start")
s.text(-175.8, -20, "石階＋屋簷（S10）", 1.1, anchor="start"); s.text(-168, -15.6, "磨坊院（卸貨、糧車迴轉 R≈5.5 m）", 1.1, anchor="start")
s.text(-168, -35.6, "洗衣石槽（候選，引磨坊水道）", 1.1, anchor="start", fill="#2a5f7a")
s.text(-85, -11.3, "共用晾衣院", 1.2, weight="bold")
s.text(-40, 8.5, "S09 保護區：巷口既有四棟＋三處晾衣竿", 1.3, fill="#d62828", weight="bold")
s.text(-172, -42, "S10 保護區", 1.3, fill="#d62828", weight="bold")
s.text(-70, 14.6, "R1 石子路 6 m（主街）", 1.3, fill="#5a4e36"); s.text(-120, -7.4, "R7 晾衣竿巷 3 m", 1.3, fill="#5a4e36", rot=7)
s.text(-148, 5, "R1 西延（糧車往磨坊）", 1.2, fill="#2a5f7a", rot=-36); s.text(-124, 0, "R9", 1.2, fill="#5a4e36", rot=-90)
s.text(-77, -22, "R14", 1.2, fill="#5a4e36", rot=-88); s.text(-23.5, -12, "R3 西巷", 1.2, fill="#5a4e36", rot=-90)
s.text(-60, -26.5, "R6 後巷→", 1.1, fill="#5a4e36")
s.text(-205, 5, "西溪", 2.2, fill="#3d6f8c", weight="bold", rot=-80)
s.text(-130, -38, "菜圃與後院（使用中土地）", 1.4, fill="#4a6b35", weight="bold")
s.text(-60, -34.3, "南牆（高 3.2 m）", 1.2, fill="#4a4036")
# 圖例與標題
lx, ly = -150, -49
items = [(TYPES["H-D"][3], "石子路小鋪 H-D（前店後住）"), (TYPES["H-B"][3], "一般住宅 H-B"), (TYPES["H-C"][3], "沿街連棟 H-C"), (TYPES["H-A"][3], "小型獨立宅 H-A"), (TYPES["H-E"][3], "院落作坊宅 H-E"),
         ("#c9a77c", "S09 既有巷口民宅"), ("#f6efdf", "住家院落（木籬）"), ("url(#garden)", "菜圃"), ("#7a2e1e", "門")]
for i, (c, t) in enumerate(items):
    yy = ly - (i % 5) * 2.6; xx = lx + (i // 5) * 26
    s.o.append(f'<rect x="{xx}" y="{-yy-0.8}" width="3" height="1.6" fill="{c}" stroke="#4a4036" stroke-width="0.1"/>'); s.text(xx + 4, yy - 0.5, t, 1.2, anchor="start", halo=False)
s.line([(lx + 54, ly), (lx + 58, ly)], "#2a6f97", 0.5, dash="2 1"); s.text(lx + 59, ly - 0.5, "糧車動線", 1.2, anchor="start", halo=False)
s.line([(lx + 54, ly - 2.6), (lx + 58, ly - 2.6)], "#c0392b", 0.3, dash="1.2 0.8"); s.text(lx + 59, ly - 3.1, "艾倫扶米拉路線（劇情參考）", 1.2, anchor="start", halo=False)
s.line([(lx + 54, ly - 5.2), (lx + 58, ly - 5.2)], "#7a5c2e", 0.15); s.text(lx + 59, ly - 5.7, "晾衣竿（共 7 處）", 1.2, anchor="start", halo=False)
s.text(-112, -63.4, f"T05 西南區（磨坊生活區）細部研究 v002｜1:500｜住宅 {len(H)} 戶（含 S09 既有 {len(s09)} 棟、石子路小鋪 {len(shops)} 間）｜Claude 2026-12-18｜示意配置，待 Elea 審定", 1.7, weight="bold")
s.north(-17, 13, 2.6); s.scalebar(-45, -55.5, 20, 5, 0.6)
s.save("t05_detail_v002.svg")
