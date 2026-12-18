# -*- coding: utf-8 -*-
"""TOWN-02 全鎮生活機能配置草圖（Claude 2026-12-18）。房屋為示意配置，逐區細部時再調。"""
import json, math, random
from town02lib import *
rng = random.Random(20261218)
LANES = {   # 街坊內支巷提案（不改 v002 主路網；屬分區細部）
  "LB": ([(160, 12.5), (156, 60), (153, 100)], 2.5, "東區支巷 B"),
 "LC": ([(160, 12.5), (160, -30)], 3.0, "東南作坊巷（盡頭，糧車可入）"),
 "LD": ([(-80, 61.1), (-78, 165)], 2.5, "西區果園巷"),
 "LF": ([(45, 58), (40, 101.5), (40, 150)], 2.5, "中央東側巷"),
}
SQUARES = {"東街井場（候選取水點）": Point(122, 91.5).buffer(8), "西區井場（候選取水點）": Point(-124.1, 60).buffer(6)}
S09 = Polygon([(-22, 6), (-75, 0), (-78, -22), (-22, -14)])
S10 = box(-186, -36, -158, -10)
blockers = unary_union([road_buf(0.3, more=[(p, w) for p, w, _ in LANES.values()]), PUBLIC_U] + list(SQUARES.values()))
H = []
def run(pts, side, t, zone=None, **kw): return place_along(pts, side, None, t, rng, H, blockers, zone=zone, **kw)
def P(rid): return rpts(rid)
def W(rid): return ROADS[rid]["width_m"]
def go(pts, w, side, t, **kw): return place_along(pts, side, w, t, rng, H, blockers, **kw)
# 1. 主街 R1 東段：住商混合
r1e = [(25, 12.5), (115.9, 12.5), (199.92, 12.5)]
go(r1e, 6, +1, "H-D", gap=(0.3, 1.2), passage_every=3, passage_w=3, tag="主街")
go(r1e, 6, -1, "H-D", gap=(0.3, 1.2), passage_every=3, passage_w=3, tag="主街")
# R1 西段（核心以西）
r1w = [(-22, 12.5), (-122, 12.5)]
go(r1w, 6, -1, "H-D", gap=(2, 4), passage_every=3, tag="西街")        # 北側
go([(-60, 12.5), (-118, 12.5)], 6, +1, "H-D", gap=(0, 1.0), trim=(0, 0), tag="石子路小鋪", yard=(2, 4), max_n=4)   # Elea 12/18：石子路南側要有小鋪
go(r1w, 6, +1, "H-B", gap=(4, 8), tag="西街")        # 南側（T05）
r1x = [(-122, 12.5), (-140, 8), (-160, -6), (-171, -17)]
go(r1x, 6, -1, "H-B", gap=(1, 3), tag="磨坊路")
go(r1x, 6, +1, "H-E", gap=(2, 4), tag="磨坊路作坊")
# R2 北門路
r2 = P("R2")
go(r2, 5, +1, "H-D", gap=(1, 2), passage_every=3, trim=(4, 20), tag="北門路", max_n=6)
go(r2[3:], 5, +1, "H-B", gap=(5, 10), trim=(2, 12), tag="北門路")
go(r2, 5, -1, "H-B", gap=(6, 10), trim=(4, 12), tag="北門路")
# 支巷
for k, (pts, w, nm) in LANES.items():
    t = {"LB": "H-C", "LC": "H-E", "LD": "H-B", "LF": "H-B"}[k]
    g = {"LB": (1, 3), "LC": (4, 8), "LD": (12, 22), "LF": (9, 15)}[k]
    for s in (+1, -1): go(pts, w, s, t, gap=g, passage_every=5 if t == "H-C" else 0, tag=nm)
# 其他街巷
for rid, t, g, sides in [("R11", "H-C", (1.5, 3.5), (+1, -1)), ("R12", "H-C", (1.5, 3.5), (+1, -1)), ("R5", "H-B", (7, 12), (+1, -1)),
                         ("R15", "H-B", (7, 12), (+1, -1)), ("R6", "H-A", (2, 4), (+1,)), ("R7", "H-B", (5, 10), (+1, -1)),
                         ("R9", "H-B", (12, 22), (+1, -1)), ("R10", "H-B", (12, 22), (+1, -1)), ("R14", "H-A", (3, 5), (+1, -1)), ("R4", "H-A", (2, 4), (-1, +1))]:
    for s in sides: go(P(rid), W(rid), s, t, gap=g, passage_every=5 if t == "H-C" else 0, tag=rid)
for h in H:
    c = h["poly"].centroid; h["zone"] = zone_of(c.x, c.y)
# 城外住宅帶
OUT = [{"type": "H-F", "xy": tuple(p)} for p in V["outer_belt_houses"]] + [{"type": "H-F", "xy": (2, -31.4), "name": "艾倫家"}]
cnt = {}
for h in H: cnt[h["zone"]] = cnt.get(h["zone"], 0) + 1
bytype = {}
for h in H: bytype[h["type"]] = bytype.get(h["type"], 0) + 1
print("houses inside", len(H), cnt, bytype, "outer", len(OUT))
json.dump({"inside_total": len(H), "by_zone": cnt, "by_type": bytype, "outer_belt": len(OUT),
           "houses": [{"type": h["type"], "zone": h["zone"], "tag": h["tag"], "footprint": [list(map(lambda v: round(v, 2), p)) for p in h["poly"].exterior.coords][:4],
                       "door": [round(h["door"][0], 2), round(h["door"][1], 2)], "frontage": h["frontage"], "depth": h["depth"]} for h in H],
           "lanes_proposed": {k: {"pts": v[0], "width": v[1], "name": v[2]} for k, v in LANES.items()},
           "squares_candidate": list(SQUARES.keys())}, open("town02_layout_v001.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
import pickle; pickle.dump({"H": H, "LANES": LANES, "SQUARES": SQUARES, "S09": S09, "S10": S10}, open("_layout.pkl", "wb"))
