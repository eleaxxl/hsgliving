# -*- coding: utf-8 -*-
"""TOWN-02 四區細部（T01–T04）＋整合全鎮生活配置 v002｜Claude 2026-12-18
以 PLAN-01 v002 凍結座標為底；T05 直接採用 t05_detail_v002.json。示意配置，可建模，不過度工程化。"""
import json, math, random, pickle
from town02lib import *
rng = random.Random(20261218)
LANES = {   # Elea 12/18 核准
 "LB": ([(160, 12.5), (156, 60), (153, 100)], 2.5, "東區支巷"),
 "LC": ([(160, 12.5), (160, -24)], 3.0, "東南作坊巷（盡頭有迴車院）"),
 "LD": ([(-80, 61.1), (-78, 165)], 2.5, "西區果園巷"),
 "LF": ([(45, 58), (40, 101.5), (40, 150)], 2.5, "中央東側巷"),
 "P1": ([(122, 140), (134, 140)], 2.0, "圍欄出入小徑"),
}
WELL_E = Point(122, 91.5); WELL_W = Point(-124.1, 60)
FAC = {   # 生活設施（幾何）
 "東街井場": WELL_E.buffer(8), "西區井場": WELL_W.buffer(6),
 "東北雨水塘": Point(150, 114).buffer(7),
 "牲口圍欄": box(134, 125, 162, 152).intersection(INNER),
 "草料車棚 H-G": box(155, 101, 163, 107),
 "LC 迴車院": box(150, -30.5, 168, -20).intersection(INNER),
 "東南車棚 H-G": box(166, -19, 174, -11),
 "木石作坊卸料院": box(-74, 128, -54, 146),
 "北門作坊棚 H-G": box(-74, 146, -64, 152),
 "診療所門前排隊空間": box(7, 54.5, 19, 58),
 "東側曬場": box(19, 110, 38, 150),
}
FAC_NOTE = {
 "東街井場": "生活用水；井口居中，四周留取水與等候空間；糧車不經過",
 "西區井場": "生活用水；兼供西側菜圃少量澆水（以雨水為主）",
 "東北雨水塘": "收集屋頂與乾淨街溝雨水；防火備用水、牲口飲水；非飲用水；作坊污水、糞污不入塘；溢流經牆腳排水孔排出",
 "牲口圍欄": "東門糧車與車匠的牛驢過夜；木圍欄；飲水槽設在水塘北岸一側，避免整圈泥濘",
 "草料車棚 H-G": "非住宅；與鐵匠相距約 130 m，隔開火源",
 "LC 迴車院": "糧車可在盡頭掉頭或倒車；不堵南牆",
 "東南車棚 H-G": "車匠、鐵匠共用棚；非住宅",
 "木石作坊卸料院": "北門帶入的石材、木料卸放；柴棚遠離火源",
 "北門作坊棚 H-G": "木石作坊工作棚；非住宅",
 "診療所門前排隊空間": "燙傷的人排到門外；不堵 L1、R5",
 "東側曬場": "曬穀、曬柴、晾草蓆的公共空地；東側乾燥，適合不需用水的用途；平時也是孩子玩耍處",
}
T05REG = box(-205, -70, -22, 12.5)
blockers = unary_union([road_buf(0.3, more=[(p, w) for p, w, _ in LANES.values()]), PUBLIC_U, T05REG] + [g.buffer(0.3) for g in FAC.values()])
H = []
def go(pts, w, side, t, **kw): return place_along(pts, side, w, t, rng, H, blockers, **kw)
P, W = rpts, (lambda rid: ROADS[rid]["width_m"])
r1e = [(25, 12.5), (115.9, 12.5), (199.92, 12.5)]
go(r1e, 6, +1, "H-D", gap=(0.3, 1.2), passage_every=3, passage_w=3, tag="R1 市街")
go(r1e, 6, -1, "H-D", gap=(0.3, 1.2), passage_every=3, passage_w=3, tag="R1 市街")
go([(-22, 12.5), (-122, 12.5)], 6, -1, "H-D", gap=(2, 4), passage_every=3, tag="R1 西街")
go([(-122, 12.5), (-140, 8), (-160, -6), (-171, -17)], 6, -1, "H-B", gap=(1, 3), tag="磨坊路")
r2 = P("R2")
go(r2, 5, +1, "H-D", gap=(1, 2), passage_every=3, trim=(4, 20), tag="北門路小鋪", max_n=6)
go(r2[3:], 5, +1, "H-B", gap=(5, 10), trim=(2, 12), tag="北門路")
go(r2, 5, -1, "H-B", gap=(6, 10), trim=(4, 12), tag="北門路")
for k in ("LB", "LC", "LD", "LF"):
    pts, w, nm = LANES[k]
    t = {"LB": "H-C", "LC": "H-E", "LD": "H-B", "LF": "H-B"}[k]
    g = {"LB": (1, 2.5), "LC": (4, 8), "LD": (9, 16), "LF": (6, 10)}[k]
    for s in (+1, -1): go(pts, w, s, t, gap=g, passage_every=5 if t == "H-C" else 0, tag=k)
for rid, t, g, sides in [("R11", "H-C", (1, 2.5), (+1, -1)), ("R12", "H-C", (1, 2.5), (+1, -1)), ("R5", "H-B", (7, 12), (+1, -1)),
                         ("R15", "H-B", (7, 12), (+1, -1)), ("R6", "H-A", (2, 4), (+1,)), ("R9", "H-B", (9, 16), (+1, -1)),
                         ("R10", "H-B", (9, 16), (+1, -1)), ("R4", "H-A", (2, 4), (-1, +1))]:
    for s in sides: go(P(rid), W(rid), s, t, gap=g, passage_every=5 if t == "H-C" else 0, tag=rid)
# 北門木石作坊（H-E，面向北門路）
go([(-36, 140), (-38.7, 170)], 5, +1, "H-E", gap=(1, 2), trim=(0, 0), tag="北門木石作坊", max_n=1)
H = [h for h in H if not T05REG.contains(h["poly"].centroid)]
# ---- 分區、用途、後門、院落去重 ----
for h in H:
    c = h["poly"].centroid; h["zone"] = zone_of(c.x, c.y)
    (a, b) = h["front"]; nx, ny = h["normal"]
    h["back_door"] = ((a[0] + b[0]) / 2 + nx * h["depth"], (a[1] + b[1]) / 2 + ny * h["depth"])
    h["use"] = {"H-D": "前店後住", "H-E": "作坊宅", "H-C": "住宅（連棟）", "H-B": "住宅", "H-A": "住宅（小）"}[h["type"]]
houses_u = unary_union([h["poly"] for h in H])
roads_all = road_buf(0.0, more=[(p, w) for p, w, _ in LANES.values()])
taken = unary_union([houses_u, roads_all, PUBLIC_U] + list(FAC.values()))
for h in sorted(H, key=lambda h: h["poly"].centroid.x):
    y = h["yard"].difference(taken).buffer(0)
    if y.geom_type == "MultiPolygon": y = max(y.geoms, key=lambda g: g.area)
    h["yard"] = y; taken = taken.union(y)
# 指定用途（候選，非具名店家）
def nearest(pred, pt, n=1, exclude=()):
    c = [h for h in H if pred(h) and id(h) not in exclude]
    c.sort(key=lambda h: h["poly"].centroid.distance(Point(pt))); return c[:n]
used = set()
for h, u in zip(nearest(lambda h: h["tag"] == "LC", (160, -22), 3), ["鐵匠（近迴車院、遠離草料）", "車匠", "木工"]): h["use"] = u; used.add(id(h))
for h in nearest(lambda h: h["tag"] == "北門木石作坊", (-40, 150)): h["use"] = "石匠／木工（北門）"
shopuses = ["雜貨", "布匹裁縫", "鞋匠", "食堂", "油燈蠟燭", "陶器", "繩索麻袋", "藥草乾貨"]
mk = sorted([h for h in H if h["tag"] == "R1 市街"], key=lambda h: h["poly"].centroid.x)
for i, h in enumerate(mk[::5][:len(shopuses)]): h["use"] = "前店後住：" + shopuses[i]
# ---- T05 匯入 ----
t5 = json.load(open("t05_detail_v002.json", encoding="utf-8"))
T5H = []
for q in t5["houses"]:
    poly = Polygon(q["footprint"]); T5H.append({"type": q["type"], "zone": "T05", "tag": q["tag"], "poly": poly, "door": tuple(q["door"]),
        "use": {"H-D": "前店後住（石子路小鋪）", "H-E": "作坊宅（麵包坊候選）"}.get(q["type"], "住宅"), "from": "t05_detail_v002"})
cnt = {}
for h in H + T5H: cnt[h["zone"]] = cnt.get(h["zone"], 0) + 1
print("by zone", cnt, "inside", len(H) + len(T5H), "outer", len(V["outer_belt_houses"]) + 1)
pickle.dump({"H": H, "T5H": T5H, "LANES": LANES, "FAC": FAC, "FAC_NOTE": FAC_NOTE, "cnt": cnt, "t5": t5}, open("_detail.pkl", "wb"))
