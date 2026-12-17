# -*- coding: utf-8 -*-
"""研究草圖二 b：依 Elea 指正（後巷南側有城牆）修正的南緣方案 SC。"""
import sys; sys.path.insert(0, "../src")
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open("study.py", encoding="utf-8").read().split("# ---------- 圖一")[0])
import geom as G
from shapely.geometry import Polygon
WALL_Y = -27.2            # 牆中心：後巷南緣（巷寬 3 m，牆厚 2.4 m）
OPEN_W = 4.5              # 南路口淨寬（無門樓）
ox = -6.5                 # 南路穿牆處
WALL_SC_E = [(ox + OPEN_W/2 + 1.2, WALL_Y), (60, WALL_Y), (134, -36), (190, -45), (218, -30), (226.92, 12.5)]
WALL_SC_W = [MILL_SW, (-200, -44), (-150, -46), (-90, -40), (-40, WALL_Y), (ox - OPEN_W/2 - 1.2, WALL_Y)]
ALLEN = (2, -31.6, 7, 6)   # 北牆倚靠城牆南面（牆南面 y=-28.4）
s = Svg(-75, 75, -70, 40, 500, "")
s.grid(5, 10)
roads(s, ids={"R1", "R3", "R4", "R6", "R7"})
road = [(-8, -24), (-6.5, -30), (-5.5, -68)]
s.line(road, "#9a8d72", 4.4); s.line(road, "#d6cbb3", 4)
s.line([(ox + 1.5, -36.5), (2, -36.5), (2, -34.6)], "#9a8d72", 1.6); s.line([(ox + 1.5, -36.5), (2, -36.5), (2, -34.6)], "#e4dccb", 1.2)
s.line(WALL_SC_E[:3], "#4a4036", 2.4, cap="butt"); s.line(WALL_SC_W[-3:], "#4a4036", 2.4, cap="butt")
core(s, fs=1.6)
s.rect(*ALLEN, "#c7a27c")
for (x, y, w, d) in [(-18, -31.6, 7, 6), (16, -31.6, 7, 6), (28, -31.6, 7, 6), (-30, -31.6, 7, 6), (-16, -52, 8, 7), (14, -54, 8, 7)]:
    s.rect(x, y, w, d, "#d8c3a5")
s.line([(-35, -42), (-10, -42)], "#8a6a1e", 0.35, dash="1 0.6"); s.line([(-2, -41), (36, -41)], "#8a6a1e", 0.35, dash="1 0.6")
s.text(2, -32.1, "艾倫家", 1.5, weight="bold")
s.text(9, -39.6, "倚牆而建；門朝南，經小徑接南路", 1.15, fill="#8a1c1c")
s.text(-6.2, -25.9, "南路口 4.5 m", 1.2, weight="bold", anchor="end")
s.text(40, -25.6, "城牆（後巷南緣，高約 3–3.5 m）", 1.3, weight="bold", anchor="start")
s.text(-9, -60, "南路→南村", 1.4, rot=-88)
s.text(13, -22.6, "側門", 1.1, fill="#d62828")
s.text(-22, -46, "城外住宅帶：鎮內住不下，沿牆往南加蓋", 1.3, fill="#8a6a1e")
s.text(0, 37, "研究草圖二 b：南緣方案（Elea 12/18 核准：後巷南側有城牆）1:500", 2.6, weight="bold")
s.text(0, 33.6, "城牆沿後巷南緣連續，南路穿牆處留 4.5 m 無門樓開口；艾倫家倚牆在城外，進出都要經南路口穿過後巷。", 1.55)
s.scalebar(40, -66, 20, 5, 0.8)
s.save("study2b_south_edge_SC.svg")
encl = WALL_SC_E + [(207.4, 87.84), (143.96, 136.64), (40, 158.6), (-40, 161.04), (-146.4, 153.72), (-225.7, 115.9), (-234.24, 30), MILL_NW, MILL_SW] + WALL_SC_W[1:]
p = Polygon(encl).buffer(0)
print("SC walled m2", round(p.area), "ns", round(p.bounds[3] - p.bounds[1]))
from math import dist
print("Allen->side door", round(dist((0.5,-36.5),(ox,-36.5)) + dist((ox,-36.5),(-6.5,-30)) + dist((-6.5,-30),(-8,-24)) + 21 + 3.5))
