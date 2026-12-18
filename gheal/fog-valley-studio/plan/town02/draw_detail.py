# -*- coding: utf-8 -*-
import pickle, json, math, os
SRC = os.environ.get("SRC", "_detail.pkl"); SUF = os.environ.get("SUF", "v001"); ISUF = os.environ.get("ISUF", "v002")
from town02lib import *
from svgkit import Svg, PATTERNS
d = pickle.load(open(SRC, "rb")); FINAL = "WELLS" in d
H, T5H, LANES, FAC, cnt, t5 = d["H"], d["T5H"], d["LANES"], d["FAC"], d["cnt"], d["t5"]
ALLH = H + T5H
roads_all = road_buf(0.0, more=[(p, w) for p, w, _ in LANES.values()] + ([(d["PATH_BK"], 2.4), (d["DRIVE_N"], 3.5)] if FINAL else []))
houses_u = unary_union([h["poly"] for h in ALLH])
yards_u = unary_union([h["yard"] for h in H + T5H if "yard" in h and not h["yard"].is_empty]).difference(houses_u).difference(roads_all)
T5Y = unary_union([Polygon(q) for q in []]) if False else None
land = INNER.difference(PUBLIC_U).difference(roads_all).difference(unary_union(list(FAC.values())))
left = land.difference(houses_u).difference(yards_u)
WEST = box(-1000, -1000, -22, 1000)
garden = left.intersection(WEST); court = left.difference(WEST)
ZC = {"T01": "#e9c46a", "T02": "#8ab17d", "T03": "#7fb0c9", "T04": "#e07a5f", "T05": "#b39ddb"}
ZONEBOX = {"T01": box(-22, 12.5, 60, 1000), "T02": box(-1000, 12.5, -22, 1000), "T03": box(60, -1000, 1000, 1000), "T04": box(-22, -1000, 60, 12.5), "T05": box(-1000, -1000, -22, 12.5)}
FACC = {"東街井場": "#f1d98a", "西區井場": "#f1d98a", "東北雨水塘": "#9cc3d9", "牲口圍欄": "#e8dcc0", "草料車棚 H-G": "#9b7b55", "LC 迴車院": "#efe6d2",
        "東南車棚 H-G": "#9b7b55", "木石作坊卸料院": "#efe6d2", "北門作坊棚 H-G": "#9b7b55", "診療所門前排隊空間": "#f6e3a8", "東側曬場": "#efe0b8"}
def render(x0, x1, y0, y1, scale, fn, title, sub, focus=None, detail=False):
    s = Svg(x0, x1, y0, y1, scale); s.defs(PATTERNS); k = scale / 2000
    s.grid(5 if detail else 10, 10 if detail else 50)
    s.line(V["creek"]["centerline"], "#9cc3d9", 8)
    s.geom(garden, None, pattern="garden"); s.geom(court, None, pattern="court")
    s.geom(yards_u, "#f6efdf", "#bfae8a", 0.12 if detail else 0.1)
    if detail:
        for h in H + T5H:
            if "yard" in h and not h["yard"].is_empty:
                for g in getattr(h["yard"], "geoms", [h["yard"]]):
                    if g.geom_type == "Polygon": s.poly(list(g.exterior.coords), "none", "#8a6a3a", 0.1, dash="0.6 0.4")
    PUBC = {"倉前空地與糧倉": "#f1d98a", "議事廳鐘樓前庭": "#f1d98a", "守衛室前庭": "#f1d98a", "診療所": "#f1d98a", "鎮長宅院": "#d8e6c4",
            "城牆內側綠帶": "#a7c88a", "磨坊與磨坊院": "#f1d98a", "老倉丁家院": "#efe3c4"}
    for kk, g in PUBLIC.items(): s.geom(g.intersection(INNER), PUBC[kk], "#b9a36a", 0.2, 0.75)
    for kk, g in FAC.items():
        s.geom(g, FACC[kk], "#6b5d4f", 0.25, 0.9, dash="1.2 0.8" if kk in ("牲口圍欄", "LC 迴車院", "木石作坊卸料院") else None)
    wells = list(d["WELLS"].values()) if FINAL else [(11, 6), (122, 91.5), (-124.1, 60)]
    for (wx, wy) in wells: s.circle(wx, wy, 0.9, "#5f97b8", "#2e2620", 0.2)
    if FINAL:
        s.geom(d["DRINK_LANE"], "#e8dcc0", "#8a6a3a", 0.15); s.geom(d["TROUGH"], "#7fa7bf", "#2e2620", 0.12)
        for nm, g in d["GATES"].items():
            gx, gy = g["at"]; s.rect(gx, gy, 2.5 if "南" in nm else 0.6, 0.6 if "南" in nm else 2.5, "#c0392b", "none")
    # 水塘：入流、溢流、飲水槽
    s.line([(153, 101), (150, 107)], "#5f97b8", 0.35, dash="0.8 0.5"); s.line([(156, 110), (179, 104)], "#5f97b8", 0.35, dash="0.8 0.5")
    if not FINAL: s.rect(150, 122.3, 4, 1, "#7fa7bf", "#2e2620", 0.12)
    rcol = {"主路": "#c2b59b", "次路": "#d6cbb3", "巷": "#e4dccb", "小徑": "#ece4d3", "城外路": "#d9cfb9"}
    for rid, r in ROADS.items():
        pts = rpts(rid); s.line(pts, "#9a8d72", r["width_m"] + 0.4 * k); s.line(pts, rcol[r["class"]], r["width_m"])
    for kk, (pts, w, nm) in LANES.items(): s.line(pts, "#9a8d72", w + 0.4 * k); s.line(pts, "#efe4cc", w)
    if FINAL:
        for pts, w in ((d["PATH_BK"], 2.4), (d["DRIVE_N"], 3.5)): s.line(pts, "#9a8d72", w + 0.4 * k); s.line(pts, "#efe4cc", w)
    for p in (rpts("R1"), rpts("R2"), LANES["LC"][0], [N["R1_UL"], N["UNLOAD"]], rpts("X3"), rpts("X1")):
        s.line(p, "#2a6f97", 0.9 * k if not detail else 0.45, dash="3 1.6" if not detail else "1.6 0.9", op=0.85)
    for sg in V["wall"]["segments"]:
        if len(sg) > 1: s.line(sg, "#4a4036", 2.4, cap="butt")
    for nk, (gw, gd) in (("NG", (10, 8)), ("EG", (8, 10))):
        x, y = N[nk]; s.rect(x, y, gw, gd, "none", "#4a4036", 0.9 * k if not detail else 0.5)
    # 房屋
    for h in ALLH:
        col = TYPES[h["type"]][3]
        if h["tag"] == "S09 既有": col = "#c9a77c"
        s.geom(h["poly"], col, "#4a3a2a", 0.16 if detail else 0.15)
        dx, dy = h["door"]; s.circle(dx, dy, 0.45 if detail else 0.4, "#7a2e1e")
        if detail and "back_door" in h: s.circle(h["back_door"][0], h["back_door"][1], 0.28, "none", "#7a2e1e", 0.12)
        if detail and "front" in h:
            (a, b) = h["front"]; nx, ny = h["normal"]; dd = h["depth"] / 2
            s.line([(a[0] + nx * dd, a[1] + ny * dd), (b[0] + nx * dd, b[1] + ny * dd)], "#7a6248", 0.08)
    for kk in ("草料車棚 H-G", "東南車棚 H-G", "北門作坊棚 H-G"):
        g = FAC[kk]; s.geom(g, "#9b7b55", "#4a3a2a", 0.2)
    for kk, v in LM.items():
        x, y = v["c"]
        if "r" in v or v.get("open"): continue
        s.rect(x, y, v["w"], v["d"], "#8f7a62", "#2e2620", 0.3)
    for p in V["outer_belt_houses"]: s.rect(p[0], p[1], 7, 6, TYPES["H-F"][3], "#4a3a2a", 0.15)
    s.rect(2, -31.4, 7, 6, "#8f7a62", "#2e2620", 0.3)
    if detail:
        for kk, v in LM.items():
            x, y = v["c"]
            if "r" in v: s.text(x, y + 1.6, kk, 1.3 * k * 2, weight="bold"); continue
            s.text(x, y - 0.5, kk, 1.4 * k * 2, weight="bold", fill="#fff" if not v.get("open") and v.get("w", 0) > 8 else "#222", halo=bool(v.get("open")) or v.get("w", 0) <= 8)
        s.text(13, -22.2, "側門", 1.1 * k * 2, fill="#d62828", weight="bold"); s.text(-5.3, -6.4, "正門", 1.1 * k * 2, fill="#d62828", weight="bold")
        s.text(-4, -0.2, "卸貨點", 1.0 * k * 2, fill="#264653")
    # 焦點區外淡化
    if focus:
        fz = ZONEBOX[focus].intersection(INNER)
        dim = box(x0, y0, x1, y1).difference(fz)
        s.geom(dim, "#fbf8f1", op=0.55)
        s.geom(fz, "none", ZC[focus], 0.6, dash="3 1.5")
    # 標籤
    if detail:
        for h in ALLH:
            if h["use"] not in ("住宅", "住宅（連棟）", "住宅（小）", "前店後住") and (not focus or ZONEBOX[focus].contains(h["poly"].centroid)):
                c = h["poly"].centroid; s.text(c.x, c.y - 0.4, h["use"].replace("前店後住：", "").split("（")[0], 1.25 * k * 2, fill="#3b2a1a", weight="bold")
        for kk, g in FAC.items():
            c = g.centroid
            if not focus or ZONEBOX[focus].intersects(g): s.text(c.x, c.y + (4 if "井" in kk else 0), kk, 1.3 * k * 2, fill="#2a4a5a", weight="bold")
    return s
def legend(s, lx, ly, sz, extra=()):
    lg = [(TYPES["H-D"][3], "住商混合 H-D（前店後住）"), (TYPES["H-C"][3], "沿街連棟 H-C"), (TYPES["H-B"][3], "一般住宅 H-B"), (TYPES["H-A"][3], "小型獨立宅 H-A"),
          (TYPES["H-E"][3], "院落作坊宅 H-E"), ("#9b7b55", "作坊棚／車棚 H-G（非住宅）"), (TYPES["H-F"][3], "城外倚牆宅 H-F"), ("#8f7a62", "既有地標建物"),
          ("#f6efdf", "住家院落"), ("url(#garden)", "菜圃（僅西側）"), ("url(#court)", "乾燥工作院／後院"), ("#f1d98a", "公共空間、井場"),
          ("#9cc3d9", "雨水塘（非飲用）"), ("#2a6f97", "糧車動線"), ("#7a2e1e", "前門（實點）／後門（空點）")] + list(extra)
    rh = sz * 2.1
    s.o.append(f'<rect x="{lx-sz}" y="{-ly-sz*1.5}" width="{sz*36}" height="{len(lg)*rh+sz*3}" fill="#fbf8f1" stroke="#4a4036" stroke-width="{sz*0.12}"/>')
    for i, (c, t) in enumerate(lg):
        yy = ly - sz - i * rh
        if c == "#2a6f97": s.line([(lx, yy), (lx + sz * 3, yy)], c, sz * 0.35, dash=f"{sz} {sz*0.6}")
        else: s.o.append(f'<rect x="{lx}" y="{-yy-sz*0.7}" width="{sz*3}" height="{sz*1.4}" fill="{c}" stroke="#4a4036" stroke-width="{sz*0.08}"/>')
        s.text(lx + sz * 4, yy - sz * 0.4, t, sz, anchor="start", halo=False)
def title(s, x, y, t1, t2, sz):
    s.text(x, y, t1, sz * 1.6, anchor="start", weight="bold", halo=False); s.text(x, y - sz * 2.2, t2, sz, anchor="start", halo=False)
SHEETS = {
 "T01": (-45, 75, 5, 192, 500, "T01 中央公共區（鎮長宅至議事廳）", "公共核心與門前空間保留；LF 中央東側巷；北綠帶自然生長；診療所門前留排隊空間"),
 "T02": (-212, -12, 5, 192, 750, "T02 西側住宅（守橋人家）", "疏落住宅、果園菜圃、柴棚；LD 果園巷；西區井場；北門木石作坊與卸料院"),
 "T03": (55, 212, -42, 162, 750, "T03 東側住宅與市街", "R1 市街前店後住；LB 支巷；東街井場；東北雨水塘、牲口圍欄、草料車棚；LC 作坊巷與迴車院"),
 "T04": (-28, 68, -45, 34, 500, "T04 東南糧運區", "糧車與卸貨點、井、側門、木架後方保持暢通；R6 北側工人宅；南牆與城外艾倫家"),
}
for z, (x0, x1, y0, y1, sc, t1, t2) in SHEETS.items():
    sz = 1.3 * sc / 500
    LW = 34 * sz * 0.8 + 4 * sz
    x1 = x1 + LW
    s = render(x0, x1, y0, y1, sc, f"town02_{z}_detail_{SUF}.svg", t1, t2, focus=z, detail=True)
    s.o.append(f'<rect x="{x1-LW}" y="{-y1}" width="{LW}" height="{y1-y0}" fill="#fbf8f1"/>')
    n = cnt.get(z, 0)
    tb = (x0 + 2 * sz, y1 - 2.5 * sz)
    s.o.append(f'<rect x="{x0}" y="{-y1}" width="{x1-x0}" height="{6.5*sz}" fill="#fbf8f1" fill-opacity="0.92"/>')
    title(s, tb[0], tb[1], f"{t1}｜細部 {SUF}｜約 {n} 戶｜1:{sc}", f"{t2}｜Claude 2026-12-18｜示意配置，待統一審核", sz)
    legend(s, x1 - LW + 2 * sz, y1 - 18 * sz, sz * 0.8)
    s.north(x1 - LW / 2, y1 - 11 * sz, 3 * sz); s.scalebar(x1 - LW + 2 * sz, y0 + 4 * sz, 20 if sc == 500 else 40, 5 if sc == 500 else 10, 0.6 * sz)
    s.save(f"town02_{z}_detail_{SUF}.svg")
# 整合全鎮
s = render(-285, 325, -100, 275, 2000, "", "", "", detail=False)
ZL = {"T01": (60, 178, "T01 中央公共區"), "T02": (-150, 145, "T02 西側住宅"), "T03": (88, 150, "T03 東側住宅與市街"), "T04": (45, -5, "T04 糧運區"), "T05": (-110, -50, "T05 磨坊生活區")}
for z, (x, y, nm) in ZL.items(): s.text(x, y, f"{nm}（{cnt.get(z,0)} 戶）", 3.6, weight="bold", fill="#3b3226")
for kk, g in FAC.items():
    c = g.centroid
    if kk in ("東街井場", "西區井場", "東北雨水塘", "牲口圍欄", "LC 迴車院", "木石作坊卸料院", "東側曬場"): s.text(c.x, c.y + 9, kk, 2.1, fill="#2a4a5a", weight="bold")
s.text(-180, -33, "磨坊院洗衣石槽", 2.0, fill="#2a4a5a", weight="bold"); s.text(0, -95, f"城外住宅帶（含艾倫家 {len(V['outer_belt_houses'])+1} 戶）", 2.6, fill="#8a6a1e", weight="bold")
s.text(-40, 193, "北門", 2.8, weight="bold"); s.text(206, 21, "東門", 2.8, weight="bold", anchor="start"); s.text(288.8, 38, "藥棚", 2.4, weight="bold")
s.text(130, 18, "R1 市街", 2.6, fill="#7a3a10", weight="bold"); s.text(0, 165, "城牆內側綠帶", 2.4, fill="#3f5f2a", weight="bold")
for p in T5H: pass
# T05 院落與晾衣（簡示）
for r in t5["laundry_rigs"]: s.line(r, "#7a5c2e", 0.3)
legend(s, -280, 262, 2.1)
tot = sum(cnt.values()); outer = len(V["outer_belt_houses"]) + 1
s.o.append('<rect x="150" y="-268" width="150" height="27" fill="#fbf8f1" stroke="#4a4036" stroke-width="0.4"/>')
s.text(153, 262, f"TOWN-02 全鎮生活配置圖 {ISUF}（整合五區細部）", 4.0, anchor="start", weight="bold", halo=False)
s.text(153, 256.5, "2026-12-18｜Claude｜以 PLAN-01 v002 為底｜待統一審核，Elea 審定", 2.4, anchor="start", halo=False)
s.text(153, 252, f"城內 {tot} 戶（T01 {cnt['T01']}、T02 {cnt['T02']}、T03 {cnt['T03']}、T04 {cnt['T04']}、T05 {cnt['T05']}）＋城外 {outer}＝{tot+outer} 戶；另有固定角色宅 3 棟", 2.3, anchor="start", halo=False)
s.text(153, 247.5, "三井生活｜磨坊石槽洗衣｜菜圃在西｜東側大量用水僅雨塘｜R1 東段市街｜倉前空地保持糧運", 2.3, anchor="start", halo=False)
s.text(153, 243, "單位公尺｜原點＝倉前空地中心｜X+東 Y+北｜1:2000（A3 橫向）", 2.1, anchor="start", halo=False)
s.north(312, 225, 7); s.scalebar(200, -88, 100, 20, 2)
s.save(f"town02_living_plan_{ISUF}.svg")
print("ok", tot, outer)
