# -*- coding: utf-8 -*-
"""以道路中心線建圖，計算劇情路線實際步行距離（Dijkstra）。"""
import math, heapq, json
import geom as G
def d(a, b): return math.hypot(a[0]-b[0], a[1]-b[1])
def key(p): return (round(p[0], 2), round(p[1], 2))

segs = []
for r in G.ROADS:
    for a, b in zip(r["pts"], r["pts"][1:]): segs.append([key(a), key(b), r["id"]])
pts = {key(p) for r in G.ROADS for p in r["pts"]}

def proj(p, a, b):
    ax, ay = a; bx, by = b; vx, vy = bx-ax, by-ay
    L2 = vx*vx + vy*vy
    t = max(0, min(1, ((p[0]-ax)*vx + (p[1]-ay)*vy) / L2))
    return (ax+t*vx, ay+t*vy), t

# 出入口（門口點；「接」為走到最近道路的短接段）
DOORS = {
    "守衛室門": (9, 27.75), "診療所門": (13, 54.5), "東門": G.GATES["east_gate"]["xy"],
    "藥棚": (G.LANDMARKS["medicine_shed"]["xy"][0], 24), "糧倉側門": (13, -20.5),
    "糧倉正門": (-5.3, -7.6), "井": (11, 6), "磨坊東門": (G.LANDMARKS["mill"]["xy"][0] + 8, -25),
    "鎮長家院門": (-16, 74), "老倉丁家": (30.5, -17), "艾倫家": (2, -30), "北門": G.GATES["north_gate"]["xy"],
    "南門": G.GATES["south_gate"]["xy"], "守橋人家": (G.LANDMARKS["bridgekeeper_house"]["xy"][0] + 4, G.LANDMARKS["bridgekeeper_house"]["xy"][1]),
    "議事廳門": (-9, 14.5),
}
# 倉前空地為開放廣場：井、正門、議事廳門直接以直線穿越空地接到 R1/R3/R4 節點
OPEN_LINKS = [("井", (25, 12.5)), ("井", (-22, 12.5)), ("糧倉正門", (-22, 12.5)), ("糧倉正門", (25, 12.5)),
              ("糧倉正門", (11, 6)), ("議事廳門", (-22, 12.5)), ("議事廳門", (25, 12.5)), ("守衛室門", (25, 12.5)), ("守衛室門", (-22, 12.5))]
access = {}
for name, p in DOORS.items():
    if key(p) in pts: access[name] = key(p); continue
    best = None
    for i, (a, b, rid) in enumerate(segs):
        q, t = proj(p, a, b)
        if best is None or d(p, q) < best[0]: best = (d(p, q), key(q), i)
    access[name] = best[1]; pts.add(best[1])
    if best[0] > 0.01: segs.append([key(p), best[1], "接"]); pts.add(key(p))
for n, q in OPEN_LINKS:
    segs.append([key(DOORS[n]), key(q), "空地"]); pts.add(key(DOORS[n]))
# 交點切分：凡落在線段上的點都插入
edges = {}
def add(a, b, rid):
    w = d(a, b)
    edges.setdefault(a, []).append((b, w, rid)); edges.setdefault(b, []).append((a, w, rid))
for a, b, rid in segs:
    on = [p for p in pts if p not in (a, b) and proj(p, a, b)[1] not in (0, 1) and d(p, proj(p, a, b)[0]) < 0.6]
    on.sort(key=lambda p: d(a, p)); chain = [a] + on + [b]
    for u, v in zip(chain, chain[1:]): add(u, v, rid)

def route(*names):
    total, via = 0, []
    for s, t in zip(names, names[1:]):
        src, dst = key(DOORS[s]), key(DOORS[t])
        dist = {src: 0}; prev = {}; pq = [(0, src)]
        while pq:
            c, u = heapq.heappop(pq)
            if u == dst: break
            if c > dist[u]: continue
            for v, w, rid in edges.get(u, []):
                if c + w < dist.get(v, 1e18): dist[v] = c + w; prev[v] = (u, rid); heapq.heappush(pq, (c + w, v))
        total += dist[dst]
        rids = []; u = dst
        while u != src:
            u, rid = prev[u]
            if rid not in ("接",) and (not rids or rids[-1] != rid): rids.append(rid)
        via.append(f"{s}→{t} {dist[dst]:.0f} m（{'、'.join(reversed(rids))}）")
    straight = sum(d(DOORS[s], DOORS[t]) for s, t in zip(names, names[1:]))
    return total, straight, via

ROUTES = [
    ("守衛取藥送藥（十一分鐘）", ["守衛室門", "東門", "藥棚", "東門", "診療所門"], 2.0, "雨夜跑／快走 2.0 m/s；另加找藥 2.5 分、交付 0.5 分"),
    ("守衛自診療所回火場", ["診療所門", "井"], 3.0, "聽警鐘後跑 3.0 m/s"),
    ("艾倫：守衛室取側門鑰匙→側門", ["守衛室門", "糧倉側門"], 2.5, "急走／跑 2.5 m/s"),
    ("艾倫：扶米拉 側門→磨坊", ["糧倉側門", "磨坊東門"], 1.0, "扶人慢行 1.0 m/s"),
    ("艾倫：磨坊→井（獨自回）", ["磨坊東門", "井"], 2.0, "快走 2.0 m/s"),
    ("鎮長：家→側門（取鑰匙）", ["鎮長家院門", "糧倉側門"], 1.6, "急走 1.6 m/s"),
    ("鎮長：側門→倉前空地", ["糧倉側門", "井"], 1.3, "步行 1.3 m/s"),
    ("米拉：老倉丁家→糧倉正門", ["老倉丁家", "糧倉正門"], 1.0, "摸黑慢行 1.0 m/s"),
    ("艾倫家→糧倉側門", ["艾倫家", "糧倉側門"], 1.3, "步行 1.3 m/s"),
    ("議事廳→北門（第二集出發）", ["議事廳門", "北門"], 1.3, "步行 1.3 m/s"),
    ("守橋人家→北門", ["守橋人家", "北門"], 1.3, "步行 1.3 m/s"),
    ("倉前空地→南門", ["井", "南門"], 1.3, "步行 1.3 m/s"),
    ("糧車：東門→倉前空地", ["東門", "井"], 1.0, "糧車 1.0 m/s（走石子路 6 m）"),
]
rows = []
for name, seq, v, note in ROUTES:
    tot, st, via = route(*seq)
    extra = 3.0 if name.startswith("守衛取藥") else 0
    mins = tot / v / 60 + extra
    rows.append({"route": name, "stops": seq, "walk_m": round(tot), "straight_m": round(st), "ratio": round(tot / st, 2) if st else None,
                 "speed_mps": v, "minutes": round(mins, 1), "assumption": note, "legs": via})
if __name__ == "__main__":
    for r in rows: print(f'{r["route"]}: 步行 {r["walk_m"]} m / 直線 {r["straight_m"]} m, {r["minutes"]} 分 | ' + "；".join(r["legs"]))
    g = rows[0]
    for v in (1.6, 2.0, 2.5): print("guard", v, round(g["walk_m"]/v/60 + 3, 1))
