# -*- coding: utf-8 -*-
"""TOWN-02 生活城鎮研究共用程式（Claude 2026-12-18）。以 PLAN-01 v002 凍結座標為底，不修改 v002。"""
import json, math, random
from shapely.geometry import Polygon, LineString, Point, box
from shapely.affinity import rotate, translate
from shapely.ops import unary_union
V = json.load(open("../v002/town_plan_v002.json", encoding="utf-8"))
N = {k: tuple(v) for k, v in V["nodes"].items()}
ROADS = {r["id"]: r for r in V["roads"]}
def rpts(rid): return [N[k] for k in ROADS[rid]["nodes"]]
WALL = Polygon(V["wall"]["centerline_loop"][:-1])
WALL_SEGS = [LineString(s) for s in V["wall"]["segments"] if len(s) > 1]
INNER = WALL.buffer(-(1.2 + 0.3))
LM = V["landmarks"]
def lmbox(n, pad=0):
    x = LM[n]; c = x["c"]; return box(c[0] - x["w"] / 2 - pad, c[1] - x["d"] / 2 - pad, c[0] + x["w"] / 2 + pad, c[1] + x["d"] / 2 + pad)
MP = V["mayor_property"]; MY = V["mill_yard"]
# 公共／不可建用地（含前庭與必要留空）
PUBLIC = {
 "倉前空地與糧倉": box(-20, -22.5, 20, 9.5),
 "議事廳鐘樓前庭": box(-18, 14.5, 0, 46),
 "守衛室前庭": box(3, 15.5, 22, 39.5),
 "診療所": box(5, 43.5, 22, 56.5),
 "鎮長宅院": box(MP[0], MP[2], MP[1], MP[3]),
 "城牆內側綠帶": box(-18, 146, 18, 185),
 "磨坊與磨坊院": box(-195, -33, -165, -17),
 "老倉丁家院": box(28, -23, 42, -11),
}
PUBLIC_U = unary_union(list(PUBLIC.values()))
def road_buf(extra=0.3, ids=None, more=()):
    geoms = []
    for rid, r in ROADS.items():
        if ids and rid not in ids: continue
        if r["class"] == "城外路": continue
        geoms.append(LineString(rpts(rid)).buffer(r["width_m"] / 2 + extra, cap_style=2))
    for pts, w in more: geoms.append(LineString(pts).buffer(w / 2 + extra, cap_style=2))
    return unary_union(geoms)
TYPES = {   # 代號: (面寬範圍, 進深範圍, 簷高, 顏色, 名稱)
 "H-A": ((5, 6), (6, 7.5), 3.0, "#ead9bb", "小型獨立宅"),
 "H-B": ((6, 8), (8, 10), 3.5, "#dcc39c", "一般住宅"),
 "H-C": ((4.5, 6), (8, 10), 5.0, "#c9a77c", "沿街連棟"),
 "H-D": ((6, 8), (9, 11), 5.0, "#e3995a", "住商混合"),
 "H-E": ((7, 10), (8, 11), 4.0, "#a86a4f", "院落作坊宅"),
 "H-F": ((5, 7), (5, 7), 3.0, "#e3cfb0", "城外倚牆宅"),
}
def place_along(pts, side, road_w, htype, rng, houses, blockers, gap=(0, 0), passage_every=0, passage_w=2.5,
                trim=(4, 4), setback=(0.3, 1.2), yard=(6, 10), zone=None, tag="", skip=None, max_n=999):
    """沿道路一側排房屋。side=+1 左側（行進方向左）、-1 右側。回傳新增房屋清單。"""
    line = LineString(pts); L = line.length
    t = trim[0]; out = []; k = 0
    while t < L - trim[1] and len(out) < max_n:
        (f0, f1), (d0, d1) = TYPES[htype][0], TYPES[htype][1]
        f = round(rng.uniform(f0, f1), 1); d = round(rng.uniform(d0, d1), 1); sb = rng.uniform(*setback)
        if t + f > L - trim[1]: break
        p0 = line.interpolate(t); p1 = line.interpolate(min(t + f, L))
        dx, dy = p1.x - p0.x, p1.y - p0.y; n = math.hypot(dx, dy) or 1; ux, uy = dx / n, dy / n
        nx, ny = -uy * side, ux * side
        off = road_w / 2 + sb
        a = (p0.x + nx * off, p0.y + ny * off); b = (p1.x + nx * off, p1.y + ny * off)
        c = (b[0] + nx * d, b[1] + ny * d); e = (a[0] + nx * d, a[1] + ny * d)
        h = Polygon([a, b, c, e])
        ok = INNER.contains(h) and not h.intersects(blockers) and all(not h.buffer(-0.05).intersects(o["poly"]) for o in houses[-60:] + out)
        if skip is not None and h.intersects(skip): ok = False
        if ok:
            yd = rng.uniform(*yard)
            ya, yb = c, e
            yc = (c[0] + nx * yd, c[1] + ny * yd); ye = (e[0] + nx * yd, e[1] + ny * yd)
            yp = Polygon([e, c, yc, ye]).intersection(INNER).difference(blockers)
            door = ((a[0] + b[0]) / 2 - nx * 0.0, (a[1] + b[1]) / 2 - ny * 0.0)
            out.append({"type": htype, "poly": h, "yard": yp, "door": door, "front": (a, b), "normal": (nx, ny), "zone": zone, "tag": tag,
                        "frontage": f, "depth": d})
            k += 1
            g = rng.uniform(*gap)
            if passage_every and k % passage_every == 0: g += passage_w
            t += f + g
        else:
            t += 1.0
    houses.extend(out)
    return out
def zone_of(x, y):
    if x >= 60: return "T03"
    if y >= 12.5: return "T01" if x >= -22 else "T02"
    return "T04" if x >= -22 else "T05"
