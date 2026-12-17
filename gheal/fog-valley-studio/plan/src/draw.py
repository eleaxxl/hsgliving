# -*- coding: utf-8 -*-
import json, math
import geom as G

X0, X1, Y0, Y1 = -305, 345, -260, 255          # 圖框（公尺）
SCALE = 2000                                    # 1:1500
W_MM, H_MM = (X1 - X0) * 1000 / SCALE, (Y1 - Y0) * 1000 / SCALE
FONT = "Noto Sans CJK TC, sans-serif"
out = []
def sy(y): return -y                            # SVG y 向下：翻轉
def P(pts): return " ".join(f"{x:.2f},{sy(y):.2f}" for x, y in pts)
def esc(t): return str(t).replace("&", "&amp;").replace("<", "&lt;")
def text(x, y, t, size=3.2, anchor="middle", weight="normal", fill="#222", rot=0, halo=True):
    tr = f' transform="rotate({rot} {x:.2f} {sy(y):.2f})"' if rot else ""
    h = ' paint-order="stroke" stroke="#fbf8f1" stroke-width="0.9"' if halo else ""
    out.append(f'<text x="{x:.2f}" y="{sy(y):.2f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{fill}"{h}{tr} font-family="{FONT}">{esc(t)}</text>')

out.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_MM:.1f}mm" height="{H_MM:.1f}mm" viewBox="{X0} {sy(Y1)} {X1-X0} {Y1-Y0}">')
out.append('<!-- 單位：公尺。1 SVG 單位 = 1 m。原點＝倉前空地中心；X+ 東、Y+ 北（SVG 內 y 已翻轉）。 -->')
out.append(f'<rect x="{X0}" y="{sy(Y1)}" width="{X1-X0}" height="{Y1-Y0}" fill="#fbf8f1"/>')

# 格線
for x in range(-300, 341, 10):
    major = x % 50 == 0
    out.append(f'<line x1="{x}" y1="{sy(Y0)}" x2="{x}" y2="{sy(Y1)}" stroke="{"#cfc6b4" if major else "#ebe5d8"}" stroke-width="{0.35 if major else 0.15}"/>')
for y in range(-260, 251, 10):
    major = y % 50 == 0
    out.append(f'<line x1="{X0}" y1="{sy(y)}" x2="{X1}" y2="{sy(y)}" stroke="{"#cfc6b4" if major else "#ebe5d8"}" stroke-width="{0.35 if major else 0.15}"/>')
for x in range(-300, 341, 50):
    text(x, Y1 - 6, f"X {x:+d}" if x else "X 0", 2.6, fill="#8a7f6a", halo=False)
for y in range(-250, 251, 50):
    text(X0 + 3, y + 1, f"Y {y:+d}" if y else "Y 0", 2.6, anchor="start", fill="#8a7f6a", halo=False)

# 分區
zc = {"T01": "#e9c46a", "T02": "#8ab17d", "T03": "#7fb0c9", "T04": "#e07a5f", "T05": "#b39ddb"}
for k, z in G.ZONES.items():
    out.append(f'<polygon points="{P(z["poly"])}" fill="{zc[k]}" fill-opacity="0.16" stroke="{zc[k]}" stroke-width="0.6" stroke-dasharray="3 2"/>')
zone_label = {"T01": (35, 112), "T02": (-140, 95), "T03": (140, 40), "T04": (95, -78), "T05": (-120, -55)}
zone_label = {k: G.T(v) for k, v in zone_label.items()}
zone_label["T04"] = (75, -110)
for k, (x, y) in zone_label.items():
    text(x, y, k, 6, weight="bold", fill=zc[k])
    text(x, y - 6, G.ZONES[k]["name"], 3.0, fill="#555")

# 西溪
out.append(f'<polyline points="{P(G.CREEK)}" fill="none" stroke="#9cc3d9" stroke-width="{G.CREEK_W}" stroke-linecap="round" stroke-linejoin="round"/>')
out.append(f'<polyline points="{P(G.CREEK)}" fill="none" stroke="#5f97b8" stroke-width="0.4" stroke-dasharray="4 3"/>')
text(-262, 170, "西溪", 4, fill="#3d6f8c", weight="bold", rot=-82)
text(-262, -160, f"溪寬約 {G.CREEK_W} m，北→南", 2.6, fill="#3d6f8c", rot=-78)

# 道路
rc = {"主路": "#c2b59b", "次路": "#d6cbb3", "巷": "#e4dccb", "城外路": "#d9cfb9"}
for r in G.ROADS:
    out.append(f'<polyline points="{P(r["pts"])}" fill="none" stroke="#9a8d72" stroke-width="{r["w"]+0.5}" stroke-linecap="round" stroke-linejoin="round"/>')
    out.append(f'<polyline points="{P(r["pts"])}" fill="none" stroke="{rc[r["cls"]]}" stroke-width="{r["w"]}" stroke-linecap="round" stroke-linejoin="round"/>')
    if r["cls"] in ("主路", "次路"):
        out.append(f'<polyline points="{P(r["pts"])}" fill="none" stroke="#fff" stroke-width="0.25" stroke-dasharray="2 2"/>')
# 道路標籤
road_lab = {"R1": (120, 12.5, 0), "R2": (-36, 108, -76), "R3": (-22, -12, -90), "R4": (25, 36, -90),
            "R5": (45, 58, 0), "R6": (85, -27, -7), "R7": (-90, -10, 9), "R8": (-6, -90, -89),
            "R9": (-97, 38, -84), "R10": (-140, 60, 0), "R11": (125, 79, 6), "R12": (100, 45, -88),
            "R13": (125, -66, 13), "R14": (-90, -71, 18), "X1": (-50, 182, -76), "X2": (0, -160, -82), "X3": (235, 17, 14), "R15": (200, 9, 0)}
for r in G.ROADS:
    if r["id"] in road_lab:
        x, y, rot = road_lab[r["id"]]
        x, y = G.T((x, y))
        text(x, y - 0.9, f'{r["id"]} {r["name"].split("（")[0]} {r["w"]:.1f} m', 2.3, fill="#5a4e36", rot=rot)

# 城牆
for seg in G.WALL_SEGMENTS:
    out.append(f'<polyline points="{P(seg)}" fill="none" stroke="#4a4036" stroke-width="{G.WALL_THICK}" stroke-linejoin="round"/>')
# 城門
for k, g in G.GATES.items():
    x, y = g["xy"]
    w, d = (g["w"], g["d"])
    out.append(f'<rect x="{x-w/2:.2f}" y="{sy(y)-d/2:.2f}" width="{w}" height="{d}" fill="#6b5d4f" stroke="#2e2620" stroke-width="0.4"/>')
    text(x, y + d / 2 + 3.5 if k != "south_gate" else y - d / 2 - 5, f'{g["name"]}（門洞 {g["opening"]} m）', 3.2, weight="bold")

# 地標
for k, L in G.LANDMARKS.items():
    x, y = L["xy"]; w, d = L["w"], L["d"]
    if L.get("kind") == "open":
        out.append(f'<rect x="{x-w/2}" y="{sy(y)-d/2}" width="{w}" height="{d}" fill="#efe6d2" stroke="#8a7a5c" stroke-width="0.4" stroke-dasharray="1.5 1"/>')
    elif L.get("kind") == "round":
        out.append(f'<circle cx="{x}" cy="{sy(y)}" r="{w/2+0.4}" fill="#5f97b8" stroke="#2e2620" stroke-width="0.3"/>')
    else:
        fill = "#a9927a" if "沿用" in L["status"] else "#c7a27c"
        out.append(f'<rect x="{x-w/2}" y="{sy(y)-d/2}" width="{w}" height="{d}" fill="{fill}" stroke="#2e2620" stroke-width="0.35"/>')
# 糧倉內部：帳房、防火門、門
out.append(f'<line x1="10" y1="{sy(-8)}" x2="10" y2="{sy(-20)}" stroke="#2e2620" stroke-width="0.35"/>')
out.append(f'<rect x="12.4" y="{sy(-19.6)}" width="1.2" height="0.9" fill="#d62828"/>')
out.append(f'<rect x="-6.8" y="{sy(-7.6)}" width="3" height="0.9" fill="#d62828"/>')
# 標籤（位置微調）
lab = {"grain_yard": (-3, 1), "granary": (-3, -15), "well": (11, 9.5), "west_eaves": (-12.5, -9.5), "guardroom": (14, 34),
       "council_hall": (-9, 24), "bell_tower": (-9, 46), "clinic": (13, 45), "mayor_house": (-1, 73),
       "keeper_house": (44, -11), "allen_house": (12, -40), "timber_rack": (27, -4), "bridgekeeper_house": (-58, 119),
       "mill": (-182, -38), "medicine_shed": (232, 36)}
for k, (x, y) in lab.items():
    L = G.LANDMARKS[k]
    if k not in G.CORE_KEYS: x, y = G.T((x, y))
    sz = 2.6 if k in ("well", "guardroom", "timber_rack", "west_eaves") else 3.0
    text(x, y, L["name"], sz, weight="bold")
text(4.5, -18.8, "側門", 1.8, fill="#d62828", halo=False)
text(-5.3, -11, "正門", 1.8, fill="#d62828", halo=False)
text(5, -11.5, "麥袋區", 1.8, fill="#4a4036", halo=False)
text(12.5, -11.5, "帳房", 1.7, fill="#4a4036", halo=False)
# 水車
out.append(f'<circle cx="-235" cy="{sy(-25)}" r="4" fill="none" stroke="#2e2620" stroke-width="0.6"/>')
out.append(f'<line x1="-239" y1="{sy(-25)}" x2="-231" y2="{sy(-25)}" stroke="#2e2620" stroke-width="0.4"/>')
text(-236, -33, "水車", 2.4)

# 原點
out.append(f'<g stroke="#d62828" stroke-width="0.4"><line x1="-4" y1="0" x2="4" y2="0"/><line x1="0" y1="-4" x2="0" y2="4"/></g>')
out.append(f'<circle cx="0" cy="0" r="1.2" fill="none" stroke="#d62828" stroke-width="0.35"/>')
text(5, 2.5, "原點 (0,0)", 2.2, anchor="start", fill="#d62828")

# 尺寸線：全鎮東西、南北
def dim(x1, y1, x2, y2, label, off_label=(0, 0), rot=0):
    out.append(f'<line x1="{x1}" y1="{sy(y1)}" x2="{x2}" y2="{sy(y2)}" stroke="#d62828" stroke-width="0.35" marker-start="url(#a)" marker-end="url(#a)"/>')
    text((x1 + x2) / 2 + off_label[0], (y1 + y2) / 2 + off_label[1], label, 3.2, fill="#d62828", weight="bold", rot=rot)
out.insert(1, '<defs><marker id="a" viewBox="0 0 6 6" refX="3" refY="3" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,3 L6,0 L6,6 z" fill="#d62828"/></marker></defs>')
xs = [p[0] for s in G.WALL_SEGMENTS for p in s]; ys = [p[1] for s in G.WALL_SEGMENTS for p in s]
wmin, wmax, hmin, hmax = min(xs), max(xs), min(ys), max(ys)
for x in (wmin, wmax):
    out.append(f'<line x1="{x}" y1="{sy(hmin-6)}" x2="{x}" y2="{sy(-180)}" stroke="#d62828" stroke-width="0.2" stroke-dasharray="1 1"/>')
dim(wmin, -176, wmax, -176, f"城牆東西最寬 {wmax-wmin:.0f} m（X {wmin:+.0f} ～ {wmax:+.0f}）", (0, 2.5))
for y in (hmin, hmax):
    out.append(f'<line x1="{wmax-60}" y1="{sy(y)}" x2="{318}" y2="{sy(y)}" stroke="#d62828" stroke-width="0.2" stroke-dasharray="1 1"/>')
dim(314, hmin, 314, hmax, f"城牆南北最深 {hmax-hmin:.0f} m（Y {hmin:+.0f} ～ {hmax:+.0f}）", (4, 0), rot=-90)
# 關鍵距離（直線，供對照）
def key(a, b, label, off=(0, 0)):
    (x1, y1), (x2, y2) = a, b
    out.append(f'<line x1="{x1}" y1="{sy(y1)}" x2="{x2}" y2="{sy(y2)}" stroke="#264653" stroke-width="0.3" stroke-dasharray="2 1.2"/>')
    text((x1 + x2) / 2 + off[0], (y1 + y2) / 2 + off[1], label, 2.4, fill="#264653")
def dd(a, b): return math.hypot(a[0]-b[0], a[1]-b[1])
ge = G.GATES["east_gate"]["xy"]; ml = G.LANDMARKS["mill"]["xy"]
key((9, 30), ge, f"守衛室→東門 直線 {dd((9,30), ge):.0f} m", (0, 4))
key((13, -20), (ml[0]+8, ml[1]), f"側門→磨坊 直線 {dd((13,-20), (ml[0]+8, ml[1])):.0f} m", (0, -3.5))

# 指北針
nx, ny = 318, 228
out.append(f'<g transform="translate({nx},{sy(ny)})"><circle r="9" fill="#fbf8f1" stroke="#4a4036" stroke-width="0.5"/><path d="M0,-8 L3,3 L0,1 L-3,3 Z" fill="#4a4036"/></g>')
text(nx, ny + 11, "N", 4.5, weight="bold")
# 比例尺
bx, by = 190, -236
for i in range(5):
    out.append(f'<rect x="{bx+i*20}" y="{sy(by)}" width="20" height="2.2" fill="{"#4a4036" if i%2==0 else "#fbf8f1"}" stroke="#4a4036" stroke-width="0.3"/>')
    text(bx + i * 20, by - 5, f"{i*20}", 2.4, halo=False)
text(bx + 100, by - 5, "100 m", 2.4, halo=False)
text(bx + 50, by + 3.5, f"比例尺 1:{SCALE}（列印 A3 橫向 100% 時）", 2.4, halo=False)

# 圖例
lx, ly = -295, -200
items = [("#c2b59b", "主路（5–6 m）"), ("#d6cbb3", "次路（3.5–4 m）"), ("#e4dccb", "巷（2.5–3 m）"), ("#a9927a", "既有地標（沿用 core 座標）"), ("#c7a27c", "移位地標（新座標，待核准）"), ("#4a4036", "城牆（厚 2.4 m，高約 5 m）"), ("#9cc3d9", "西溪")]
out.append(f'<rect x="{lx-3}" y="{sy(ly+6)}" width="76" height="{len(items)*6+8}" fill="#fbf8f1" stroke="#4a4036" stroke-width="0.3"/>')
for i, (c, t) in enumerate(items):
    yy = ly - i * 6
    out.append(f'<rect x="{lx}" y="{sy(yy)-1.8}" width="7" height="3.6" fill="{c}" stroke="#4a4036" stroke-width="0.2"/>')
    text(lx + 10, yy - 1.1, t, 2.6, anchor="start", halo=False)
# 標題欄
tx, ty = 222, -188
out.append(f'<rect x="{tx}" y="{sy(ty)}" width="118" height="26" fill="#fbf8f1" stroke="#4a4036" stroke-width="0.4"/>')
text(tx + 4, ty - 6, "霧谷鎮 工程總平面圖", 4.6, anchor="start", weight="bold", halo=False)
text(tx + 4, ty - 12, f"{G.VERSION}｜{G.DATE}｜狀態：草案，待 Elea 驗收", 2.6, anchor="start", halo=False)
text(tx + 4, ty - 17, "單位：公尺｜原點：倉前空地中心｜X+ 東、Y+ 北｜正交俯視", 2.6, anchor="start", halo=False)
text(tx + 4, ty - 22, f"依據：正式城鎮地圖拓撲（非比例尺）＋ core-v003 座標；外圍係數 S={G.S}", 2.4, anchor="start", halo=False)
out.append("</svg>")
open("town_master_plan_v001.svg", "w", encoding="utf-8").write("\n".join(out))
print("ok", round(W_MM), round(H_MM))
