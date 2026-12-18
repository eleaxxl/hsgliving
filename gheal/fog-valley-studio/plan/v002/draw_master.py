# -*- coding: utf-8 -*-
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    exec(open("master_nd3.py", encoding="utf-8").read())
X0, X1, Y0, Y1 = -280, 325, -100, 275
o = []
def sy(y): return -y
def P(pts): return " ".join(f"{x:.2f},{-y:.2f}" for x, y in pts)
def line(pts, c, w, dash=None, op=1, cap="round"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-opacity="{op}" stroke-linecap="{cap}" stroke-linejoin="round"{d}/>')
def rect(cx, cy, w, d, fill, stroke="#2e2620", sw=0.3, op=1, dash=None):
    ds = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<rect x="{cx-w/2:.2f}" y="{-cy-d/2:.2f}" width="{w}" height="{d}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}"{ds}/>')
def poly(pts, fill, stroke="none", sw=0.3, op=1, dash=None):
    ds = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<polygon points="{P(pts)}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}"{ds}/>')
def text(x, y, t, size=2.6, anchor="middle", fill="#222", weight="normal", rot=0, halo=True):
    tr = f' transform="rotate({rot} {x:.2f} {-y:.2f})"' if rot else ""
    h = f' paint-order="stroke" stroke="#fbf8f1" stroke-width="{size*0.28:.2f}"' if halo else ""
    o.append(f'<text x="{x:.2f}" y="{-y:.2f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}"{h}{tr} font-family="{FONT}">{t}</text>')
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{(X1-X0)/2:.0f}mm" height="{(Y1-Y0)/2:.0f}mm" viewBox="{X0} {-Y1} {X1-X0} {Y1-Y0}">')
o.append(f'<rect x="{X0}" y="{-Y1}" width="{X1-X0}" height="{Y1-Y0}" fill="#fbf8f1"/>')
for x in range(-270, 321, 10):
    m = x % 50 == 0; line([(x, Y0), (x, Y1)], "#dcd3c1" if m else "#efe9dd", 0.3 if m else 0.12, cap="butt")
for y in range(-100, 271, 10):
    m = y % 50 == 0; line([(X0, y), (X1, y)], "#dcd3c1" if m else "#efe9dd", 0.3 if m else 0.12, cap="butt")
for x in range(-250, 321, 50): text(x, Y1 - 5, f"X {x:+d}" if x else "X 0", 2.4, fill="#8a7f6a", halo=False)
for y in range(-100, 271, 50): text(X0 + 2, y + 1, f"Y {y:+d}" if y else "Y 0", 2.4, anchor="start", fill="#8a7f6a", halo=False)
# 住宅區塊底色（分區）
zc = {"T01": "#e9c46a", "T02": "#8ab17d", "T03": "#7fb0c9", "T04": "#e07a5f", "T05": "#b39ddb"}
for k, r in ZONE_RECT.items():
    gz = r.intersection(WALL_POLY)
    for gg in getattr(gz, "geoms", [gz]):
        poly(list(gg.exterior.coords), zc[k], op=0.13)
# 城外住宅帶範圍
poly([(-42, -29), (40, -29), (44, -55), (30, -88), (-26, -88), (-46, -60)], "#e9c46a", "#b08a2e", 0.35, 0.22, "1.5 1")
# 溪
line(CREEK, "#9cc3d9", CREEK_W); line(CREEK, "#5f97b8", 0.25, dash="3 2")
# 道路
rcol = {"主路": "#c2b59b", "次路": "#d6cbb3", "巷": "#e4dccb", "小徑": "#ece4d3", "城外路": "#d9cfb9"}
for rid, nm, cls, w, seq in ROADS:
    pts = [N[k] for k in seq]; line(pts, "#9a8d72", w + 0.5); line(pts, rcol[cls], w)
for a, b in LINKS:
    if a.startswith("D_") or b.startswith("D_"): line([N[a], N[b]], "#b9ad94", 0.8, dash="1 0.8")
# 綠帶、鎮長宅院
poly(list(GREEN_BELT.exterior.coords), "#a7c88a", "#6b8f4e", 0.3, 0.55)
for i in range(6):
    for j in range(5):
        x = -15 + i * 6; y = 150 + j * 6.5
        if GREEN_BELT.contains(Point(x, y)): o.append(f'<circle cx="{x}" cy="{-y}" r="2.1" fill="#6b8f4e" fill-opacity="0.7"/>')
x0, x1, y0, y1 = MAYOR_PROP
rect((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0, "#d8e6c4", "#6b8f4e", 0.4)
# 城牆
for sgm in WALL_SEGMENTS:
    if len(sgm) > 1: line(sgm, "#4a4036", WALL_T, cap="butt")
for nm, (nk, w, _) in OPENINGS.items():
    if nk == "SO": continue
    x, y = N[nk]; gw, gd = (10, 8) if nk == "NG" else (8, 10)
    o.append(f'<rect x="{x-gw/2}" y="{-y-gd/2}" width="{gw}" height="{gd}" fill="none" stroke="#4a4036" stroke-width="0.9"/>')
# 建物
for k, v in L.items():
    x, y = v["c"]
    if "r" in v: o.append(f'<circle cx="{x}" cy="{-y}" r="{v["r"]+0.4}" fill="#5f97b8" stroke="#2e2620" stroke-width="0.25"/>'); continue
    fill = "#efe6d2" if v.get("open") else ("#c7a27c" if "moved" in v else "#a9927a")
    rect(x, y, v["w"], v["d"], fill, "#8a7a5c" if v.get("open") else "#2e2620", 0.3, dash="1.2 0.8" if v.get("open") else None)
for (x, y) in OUTER_HOUSES: rect(x, y, 7, 6, "#e3cfb0", "#6b5d4f", 0.25)
# 磨坊院、水車、護岸、石階
mx0, mx1, my0, my1 = MILL_YARD; rect((mx0 + mx1) / 2, (my0 + my1) / 2, mx1 - mx0, my1 - my0, "#efe6d2", "#8a7a5c", 0.3, dash="1 0.6")
rect(*WHEEL["c"], WHEEL["w"], WHEEL["d"], "#6b5d4f", "#2e2620", 0.2)
for r in REVET: line(r, "#6b5d4f", 0.6)
for i in range(3): line([(-178.6 + i * 0.6, -27), (-178.6 + i * 0.6, -23)], "#8a7a5c", 0.25)
# 糧倉門、卸貨點
rect(13, -20, 1.2, 0.9, "#d62828", "none"); rect(-5.3, -8, 3, 0.9, "#d62828", "none")
o.append(f'<circle cx="{N["UNLOAD"][0]}" cy="{-N["UNLOAD"][1]}" r="1.3" fill="none" stroke="#264653" stroke-width="0.35"/>')
# 標籤：建物
LAB = {"倉前空地": (0, 2.5, 2.2), "糧倉": (0, -15, 2.4), "屋簷": (-12.5, -8.5, 1.6), "木架": (22.5, -2, 1.6), "守衛室": (16, 31, 1.8),
       "議事廳": (-9, 24, 2.2), "鐘樓": (-9, 44.5, 1.8), "診療所": (13, 49.3, 1.8), "鎮長宅": (-1, 115.2, 2.4), "老倉丁家": (35, -24.5, 1.9),
       "艾倫家": (2, -32.2, 1.5), "守橋人家": (-56, 176, 2.2), "磨坊": (-187, -25.8, 2.4), "藥棚": (288.8, 37, 2.4)}
for k, (x, y, sz) in LAB.items(): text(x, y, k, sz, weight="bold")
text(11, 8.3, "井", 1.6); text(14.6, -18.4, "側門", 1.3, fill="#d62828", anchor="start"); text(-5.3, -5.6, "正門", 1.3, fill="#d62828")
text(-4, -1.3, "卸貨點", 1.3, fill="#264653")
text(0, 134, "鎮長宅院 36×42 m（院門朝南接 R15）", 2.1, fill="#3f5f2a"); text(0, 164, "城牆內側自然綠帶（公共）", 2.3, fill="#3f5f2a", weight="bold")
text(-199, -34, "水車（入溪）", 1.8, anchor="end"); text(-172, -36, "磨坊院", 1.8); text(-176, -21.2, "石階", 1.4, anchor="start")
text(0, -94, "城外住宅帶（含艾倫家，約 11 戶）", 2.6, fill="#8a6a1e", weight="bold")
text(-230, 150, "西溪", 3.6, fill="#3d6f8c", weight="bold", rot=-72)
# 門洞標籤
text(-40, 191.5, "北門（淨寬 3.6 m）", 2.6, weight="bold"); text(206, 21.5, "東門（淨寬 3.6 m）", 2.6, weight="bold", anchor="start")
text(-12, -30.7, "南路口 4.5 m（無門樓）", 1.9, weight="bold", anchor="end")
# 道路標籤
RL = {"R1": (60, 12.5, 0), "R2": (-33, 125, -80), "R3": (-22, -12, -90), "R4": (25, 30, -90), "R5": (40, 58, 0), "R6": (85, -26.2, -5),
      "R7": (-100, -9.5, 8), "R8": (-5.7, -55, -89), "R9": (-125, 100, -87), "R10": (-145, 60, 0), "R11": (95, 77.5, 28), "R12": (119, 50, -86),
      "R14": (-74, -20, -86), "R15": (22, 101.5, 0), "L1": (12, 41, 0), "X1": (-50, 240, -80), "X3": (250, 18, 10)}
names = {r[0]: (r[1], r[3]) for r in ROADS}
for k, (x, y, rot) in RL.items():
    nm, w = names[k]; text(x, y - 0.8, f"{k} {nm.split('（')[0]} {w:g} m", 1.9, fill="#5a4e36", rot=rot)
# 尺寸
bx = WALL_POLY.bounds
line([(bx[0], -75), (bx[2], -75)], "#d62828", 0.35); text((bx[0] + bx[2]) / 2 - 60, -73, f"城牆中心線東西 {bx[2]-bx[0]:.0f} m（X {bx[0]:+.0f}～{bx[2]:+.0f}）", 2.6, fill="#d62828", weight="bold")
line([(250, bx[1]), (250, bx[3])], "#d62828", 0.35); text(253, 80, f"南北 {bx[3]-bx[1]:.0f} m（Y {bx[1]:+.0f}～{bx[3]:+.0f}）", 2.6, fill="#d62828", weight="bold", rot=-90)
for xx in (bx[0], bx[2]): line([(xx, -78), (xx, -50)], "#d62828", 0.2, dash="1 1")
for yy in (bx[1], bx[3]): line([(230, yy), (253, yy)], "#d62828", 0.2, dash="1 1")
# 原點、指北、比例尺
line([(-3, 0), (3, 0)], "#d62828", 0.3); line([(0, -3), (0, 3)], "#d62828", 0.3)
o.append(f'<g transform="translate(305,{-250})"><circle r="8" fill="#fbf8f1" stroke="#4a4036" stroke-width="0.5"/><path d="M0,-7 L2.6,2.6 L0,1 L-2.6,2.6 Z" fill="#4a4036"/></g>')
text(305, 260, "N", 4, weight="bold")
for i in range(5): rect(200 + i * 20 + 10, -88, 20, 2, "#4a4036" if i % 2 == 0 else "#fbf8f1", "#4a4036", 0.3); text(200 + i * 20, -93, f"{i*20}", 2.2, halo=False)
text(300, -93, "100 m", 2.2, halo=False); text(250, -84, "比例尺 1:2000（A3 橫向）", 2.2, halo=False)
# 圖例
lg = [("#c2b59b", "主路 5–6 m"), ("#d6cbb3", "次路 3.5–4 m"), ("#e4dccb", "巷 2.5–3 m"), ("#a9927a", "既有地標（座標不動）"), ("#c7a27c", "移位地標（研究座標）"),
      ("#e3cfb0", "城外住宅"), ("#a7c88a", "綠帶／庭樹"), ("#4a4036", f"城牆 厚 {WALL_T} m、高 {WALL_H} m；開口處斷開"), ("#9cc3d9", "西溪 寬 8 m")]
lx, ly = -205, 266
o.append(f'<rect x="{lx-2}" y="{-ly-3}" width="72" height="{len(lg)*5+6}" fill="#fbf8f1" stroke="#4a4036" stroke-width="0.3"/>')
for i, (c, t) in enumerate(lg):
    yy = ly - 2 - i * 5; rect(lx + 3, yy, 6, 3, c, "#4a4036", 0.2); text(lx + 8, yy - 1, t, 2.2, anchor="start", halo=False)
# 分區標籤
for k, (x, y) in {"T01": (40, 130), "T02": (-140, 120), "T03": (150, 60), "T04": (45, -12), "T05": (-120, -30)}.items():
    text(x, y, k, 5, weight="bold", fill=zc[k])
# 標題欄
tx, ty = 150, 268
o.append(f'<rect x="{tx}" y="{-ty}" width="140" height="28" fill="#fbf8f1" stroke="#4a4036" stroke-width="0.4"/>')
c = OUT["capacity"]; e = OUT["extent"]
text(tx + 3, ty - 6, "霧谷鎮 研究總圖：SC 南緣＋N-D3", 4.2, anchor="start", weight="bold", halo=False)
text(tx + 3, ty - 11.5, f"PLAN-01 第六輪｜2026-12-18｜Claude｜共同研究，非定案", 2.4, anchor="start", halo=False)
text(tx + 3, ty - 16, f"東西 {e['ew_m']} × 南北 {e['ns_m']} m（{e['ratio']}:1）｜城內中心線面積 {e['walled_centerline_m2']/1e4:.1f} ha", 2.4, anchor="start", halo=False)
text(tx + 3, ty - 20.5, f"住宅容量：城內約 {c['inside_total']}（布局參考 215–220）＋城外 {c['outer_belt']}", 2.4, anchor="start", halo=False)
text(tx + 3, ty - 25, "單位公尺｜原點＝倉前空地中心｜X+東、Y+北｜座標逐點、道路共享節點", 2.2, anchor="start", halo=False)
o.append("</svg>")
open("master_nd3.svg", "w", encoding="utf-8").write("\n".join(o))
