# -*- coding: utf-8 -*-
import pickle, json
from town02lib import *
from svgkit import Svg, PATTERNS
d = pickle.load(open("_layout.pkl", "rb")); H, LANES, SQUARES, S09, S10 = d["H"], d["LANES"], d["SQUARES"], d["S09"], d["S10"]
s = Svg(-285, 325, -100, 275, 2000); s.defs(PATTERNS); s.grid(10, 50)
for x in range(-250, 321, 50): s.text(x, 270, f"X {x:+d}" if x else "X 0", 2.4, fill="#8a7f6a", halo=False)
for y in range(-100, 271, 50): s.text(-283, y + 1, f"Y {y:+d}" if y else "Y 0", 2.4, anchor="start", fill="#8a7f6a", halo=False)
CREEK = V["creek"]["centerline"]; s.line(CREEK, "#9cc3d9", 8)
roads_all = road_buf(0.0, more=[(p, w) for p, w, _ in LANES.values()])
houses_u = unary_union([h["poly"] for h in H])
yards_u = unary_union([h["yard"] for h in H if not h["yard"].is_empty]).difference(houses_u).difference(roads_all)
land = INNER.difference(PUBLIC_U).difference(roads_all).difference(unary_union(list(SQUARES.values())))
left = land.difference(houses_u).difference(yards_u)
garden = left.intersection(box(-1000, -1000, -22, 1000))   # Elea 12/18：東邊缺水，菜圃集中西側
court = left.difference(garden)
s.geom(garden, None, pattern="garden"); s.geom(court, None, pattern="court")
s.geom(yards_u, "#f6efdf", "#cdbf9f", 0.15)
# 東北角（Elea 12/18）：小水塘＋牲口圍欄＋草料車棚，不作菜圃
POND = Point(150, 114).buffer(7); PADDOCK = box(134, 125, 162, 152).intersection(INNER); HAYSHED = box(155, 101, 163, 107)
s.geom(PADDOCK, "#e8dcc0", "#8a6a3a", 0.3, dash="1.2 0.8")
s.geom(POND, "#9cc3d9", "#5f97b8", 0.3)
s.geom(HAYSHED, "#9b7b55", "#4a3a2a", 0.2)
# 公共空間
PUBC = {"倉前空地與糧倉": "#f1d98a", "議事廳鐘樓前庭": "#f1d98a", "守衛室前庭": "#f1d98a", "診療所": "#f1d98a", "鎮長宅院": "#d8e6c4",
        "城牆內側綠帶": "#a7c88a", "磨坊與磨坊院": "#f1d98a", "老倉丁家院": "#efe3c4"}
for k, g in PUBLIC.items(): s.geom(g.intersection(INNER) if k == "城牆內側綠帶" else g, PUBC[k], "#b9a36a", 0.2, 0.75)
for k, g in SQUARES.items():
    s.geom(g, "#f1d98a", "#b9a36a", 0.3, 0.8); c = g.centroid; s.circle(c.x, c.y, 0.9, "#5f97b8", "#2e2620", 0.2)
# 道路
rcol = {"主路": "#c2b59b", "次路": "#d6cbb3", "巷": "#e4dccb", "小徑": "#ece4d3", "城外路": "#d9cfb9"}
for rid, r in ROADS.items():
    pts = rpts(rid); s.line(pts, "#9a8d72", r["width_m"] + 0.4); s.line(pts, rcol[r["class"]], r["width_m"])
for k, (pts, w, nm) in LANES.items(): s.line(pts, "#9a8d72", w + 0.4); s.line(pts, "#efe4cc", w)
# 糧車動線
CART = [rpts("R1"), rpts("R2"), LANES["LC"][0], [N["R1_UL"], N["UNLOAD"]]]
for p in CART: s.line(p, "#2a6f97", 0.9, dash="3 1.6", op=0.85)
s.line(rpts("X3"), "#2a6f97", 0.9, dash="3 1.6", op=0.85); s.line(rpts("X1"), "#2a6f97", 0.9, dash="3 1.6", op=0.85)
# 城牆
for sg in V["wall"]["segments"]:
    if len(sg) > 1: s.line(sg, "#4a4036", 2.4, cap="butt")
for nk, (gw, gd) in (("NG", (10, 8)), ("EG", (8, 10))):
    x, y = N[nk]; s.rect(x, y, gw, gd, "none", "#4a4036", 0.9)
# 房屋
for h in H:
    s.geom(h["poly"], TYPES[h["type"]][3], "#5a4a3a", 0.18)
    dx, dy = h["door"]; s.circle(dx, dy, 0.45, "#7a2e1e")
# 既有地標
for k, v in LM.items():
    x, y = v["c"]
    if "r" in v: s.circle(x, y, 1.2, "#5f97b8", "#2e2620", 0.25); continue
    if v.get("open"): continue
    s.rect(x, y, v["w"], v["d"], "#8f7a62", "#2e2620", 0.3)
for p in V["outer_belt_houses"]: s.rect(p[0], p[1], 7, 6, TYPES["H-F"][3], "#5a4a3a", 0.18)
s.rect(2, -31.4, 7, 6, "#8f7a62", "#2e2620", 0.3)
# S09 / S10
s.geom(S09, "none", "#d62828", 0.6, dash="2 1"); s.geom(S10, "none", "#d62828", 0.6, dash="2 1")
s.text(-48, 8.4, "S09 保護區（晾衣竿巷口）", 2.2, fill="#d62828", weight="bold"); s.text(-172, -40, "S10 保護區（磨坊入口）", 2.2, fill="#d62828", weight="bold")
# 標籤
cnt = json.load(open("town02_layout_v001.json", encoding="utf-8"))["by_zone"]
ZL = {"T01": (60, 175, "T01 中央公共區", "公共核心、北門路小鋪、鎮長宅與綠帶"),
      "T02": (-150, 140, "T02 西側住宅", "疏落住宅、果園菜圃、柴棚；北門往採石場"),
      "T03": (88, 150, "T03 東側住宅與市街", "主街前店後住、密集街坊；東北水塘與牲口圍欄；東南作坊"),
      "T04": (45, -5, "T04 糧運區", "糧倉、卸貨、搬運工住宅"),
      "T05": (-110, -47, "T05 磨坊生活區", "晾衣竿巷、磨坊院、洗衣槽")}
for k, (x, y, a, b) in ZL.items():
    s.text(x, y, f"{a}（約 {cnt.get(k,0)} 戶）", 3.6, weight="bold", fill="#3b3226"); s.text(x, y - 4.6, b, 2.5, fill="#5a4e36")
for k, (pts, w, nm) in LANES.items():
    m = LineString(pts).interpolate(0.5, normalized=True); s.text(m.x + 2, m.y, f"{k} {nm}", 1.9, anchor="start", fill="#7a5c2e")
for k, g in SQUARES.items():
    c = g.centroid; s.text(c.x, c.y + 9.5, k, 2.0, fill="#7a5c2e", weight="bold")
s.text(150, 160, "東北：小水塘（雨水、防火、牲口飲水）＋牲口圍欄＋草料車棚 H-G", 2.2, fill="#2a5f7a", weight="bold")
s.text(160, -13, "東南作坊（鐵匠、車匠、木工）", 2.4, fill="#7a2e1e", weight="bold")
s.text(-150, 20, "磨坊路作坊（麵包坊候選）", 2.2, fill="#7a2e1e", weight="bold", rot=-28)
s.text(0, -95, f"城外住宅帶（含艾倫家 {len(V['outer_belt_houses'])+1} 戶）", 2.6, fill="#8a6a1e", weight="bold")
s.text(0, 165, "城牆內側綠帶", 2.4, fill="#3f5f2a", weight="bold"); s.text(0, 125, "鎮長宅院", 2.2, fill="#3f5f2a")
s.text(288.8, 38, "藥棚", 2.4, weight="bold"); s.text(-40, 193, "北門", 2.8, weight="bold"); s.text(206, 20, "東門", 2.8, weight="bold", anchor="start")
s.text(-12, -31, "南路口", 2.0, weight="bold", anchor="end")
# 圖例
lg = [(TYPES["H-D"][3], "住商混合 H-D（前店後住）"), (TYPES["H-C"][3], "沿街連棟 H-C"), (TYPES["H-B"][3], "一般住宅 H-B"), (TYPES["H-A"][3], "小型獨立宅 H-A"),
      (TYPES["H-E"][3], "院落作坊宅 H-E"), (TYPES["H-F"][3], "城外倚牆宅 H-F"), ("#8f7a62", "既有地標建物"), ("#f6efdf", "住家院落（含廁所、柴棚、水桶位）"),
      ("url(#garden)", "菜圃／果園（集中西側，近水）"), ("url(#court)", "作坊院／後院空地"), ("#f1d98a", "公共空間"), ("#a7c88a", "綠帶"), ("#9cc3d9", "水塘（雨水、防火）"),
      ("#2a6f97", "糧車動線（虛線）；其餘為步行"), ("#d62828", "既有場景保護區")]
lx, ly = -280, 262
s.o.append(f'<rect x="{lx-2}" y="{-ly-3}" width="78" height="{len(lg)*4.6+6}" fill="#fbf8f1" stroke="#4a4036" stroke-width="0.3"/>')
for i, (c, t) in enumerate(lg):
    yy = ly - 2 - i * 4.6
    if c in ("#2a6f97",): s.line([(lx, yy), (lx + 6, yy)], c, 0.9, dash="3 1.6")
    elif c == "#d62828": s.rect(lx + 3, yy, 6, 3, "none", c, 0.5, dash="2 1")
    else: s.o.append(f'<rect x="{lx}" y="{-yy-1.5}" width="6" height="3" fill="{c}" stroke="#4a4036" stroke-width="0.2"/>')
    s.text(lx + 8, yy - 0.9, t, 2.1, anchor="start", halo=False)
tot = sum(cnt.values())
tx, ty = 150, 268
s.o.append(f'<rect x="{tx}" y="{-ty}" width="150" height="27" fill="#fbf8f1" stroke="#4a4036" stroke-width="0.4"/>')
s.text(tx + 3, ty - 6, "TOWN-02 全鎮生活機能配置草圖 v001", 4.2, anchor="start", weight="bold", halo=False)
s.text(tx + 3, ty - 11.5, "2026-12-18｜Claude｜以 PLAN-01 v002 為底｜共同研究，待 Elea 審定", 2.4, anchor="start", halo=False)
s.text(tx + 3, ty - 16, f"房屋為示意配置：城內約 {tot} 戶＋城外 {len(V['outer_belt_houses'])+1} 戶；逐區細部時再調（T05 細部另見）", 2.4, anchor="start", halo=False)
s.text(tx + 3, ty - 20.5, "紅點＝住宅門；支巷 LB–LF、井場為提案；主路網與城牆依 v002 不變", 2.4, anchor="start", halo=False)
s.text(tx + 3, ty - 25, "單位公尺｜原點＝倉前空地中心｜X+東 Y+北｜1:2000（A3 橫向）", 2.2, anchor="start", halo=False)
s.north(312, 225, 7); s.scalebar(200, -88, 100, 20, 2)
s.save("town02_living_layout_v001.svg")
print("saved", tot)
