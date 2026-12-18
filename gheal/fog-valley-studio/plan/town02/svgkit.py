# -*- coding: utf-8 -*-
import math
FONT = "Noto Sans CJK TC, sans-serif"
class Svg:
    def __init__(s, x0, x1, y0, y1, scale):
        s.x0, s.x1, s.y0, s.y1, s.scale = x0, x1, y0, y1, scale
        s.o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{(x1-x0)*1000/scale:.0f}mm" height="{(y1-y0)*1000/scale:.0f}mm" viewBox="{x0} {-y1} {x1-x0} {y1-y0}">',
               f'<rect x="{x0}" y="{-y1}" width="{x1-x0}" height="{y1-y0}" fill="#fbf8f1"/>']
        s.k = scale / 2000
    @staticmethod
    def P(pts): return " ".join(f"{x:.2f},{-y:.2f}" for x, y in pts)
    def line(s, pts, c, w, dash=None, op=1, cap="round"):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        s.o.append(f'<polyline points="{s.P(pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-opacity="{op}" stroke-linecap="{cap}" stroke-linejoin="round"{d}/>')
    def poly(s, pts, fill, stroke="none", sw=0.3, op=1, dash=None, pattern=None):
        ds = f' stroke-dasharray="{dash}"' if dash else ""
        f = f"url(#{pattern})" if pattern else fill
        s.o.append(f'<polygon points="{s.P(pts)}" fill="{f}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}"{ds}/>')
    def geom(s, g, fill, stroke="none", sw=0.3, op=1, dash=None, pattern=None):
        if g.is_empty: return
        for p in getattr(g, "geoms", [g]):
            if p.geom_type != "Polygon": continue
            if not p.interiors:
                s.poly(list(p.exterior.coords), fill, stroke, sw, op, dash, pattern); continue
            dpath = ""
            for ring in [p.exterior] + list(p.interiors):
                cs = list(ring.coords); dpath += "M" + " L".join(f"{x:.2f},{-y:.2f}" for x, y in cs) + " Z "
            ds = f' stroke-dasharray="{dash}"' if dash else ""
            f = f"url(#{pattern})" if pattern else fill
            s.o.append(f'<path d="{dpath}" fill="{f}" fill-rule="evenodd" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}"{ds}/>')
    def rect(s, cx, cy, w, d, fill, stroke="#2e2620", sw=0.3, op=1, dash=None):
        ds = f' stroke-dasharray="{dash}"' if dash else ""
        s.o.append(f'<rect x="{cx-w/2:.2f}" y="{-cy-d/2:.2f}" width="{w}" height="{d}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}"{ds}/>')
    def circle(s, x, y, r, fill, stroke="none", sw=0.3, op=1):
        s.o.append(f'<circle cx="{x}" cy="{-y}" r="{r}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}"/>')
    def text(s, x, y, t, size, anchor="middle", fill="#222", weight="normal", rot=0, halo=True):
        tr = f' transform="rotate({rot} {x:.2f} {-y:.2f})"' if rot else ""
        h = f' paint-order="stroke" stroke="#fbf8f1" stroke-width="{size*0.28:.2f}"' if halo else ""
        s.o.append(f'<text x="{x:.2f}" y="{-y:.2f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}"{h}{tr} font-family="{FONT}">{t}</text>')
    def defs(s, txt): s.o.insert(1, f"<defs>{txt}</defs>")
    def grid(s, step, major):
        k = s.scale / 2000
        for x in range(math.ceil(s.x0 / step) * step, int(s.x1) + 1, step):
            m = x % major == 0; s.line([(x, s.y0), (x, s.y1)], "#dcd3c1" if m else "#efe9dd", (0.3 if m else 0.12) * k, cap="butt")
        for y in range(math.ceil(s.y0 / step) * step, int(s.y1) + 1, step):
            m = y % major == 0; s.line([(s.x0, y), (s.x1, y)], "#dcd3c1" if m else "#efe9dd", (0.3 if m else 0.12) * k, cap="butt")
    def scalebar(s, x, y, L, step, h):
        for i in range(int(L / step)):
            s.rect(x + step * i + step / 2, y, step, h, "#4a4036" if i % 2 == 0 else "#fbf8f1", "#4a4036", h * 0.12)
            s.text(x + step * i, y - h * 2.3, f"{i*step:g}", h * 1.2, halo=False)
        s.text(x + L, y - h * 2.3, f"{L:g} m", h * 1.2, halo=False)
    def north(s, x, y, r):
        s.o.append(f'<g transform="translate({x},{-y})"><circle r="{r}" fill="#fbf8f1" stroke="#4a4036" stroke-width="{r*0.06}"/><path d="M0,{-r*0.85} L{r*0.32},{r*0.32} L0,{r*0.12} L{-r*0.32},{r*0.32} Z" fill="#4a4036"/></g>')
        s.text(x, y + r * 1.35, "N", r * 0.5, weight="bold")
    def save(s, fn):
        s.o.append("</svg>"); open(fn, "w", encoding="utf-8").write("\n".join(s.o))
PATTERNS = ('<pattern id="garden" width="3" height="3" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            '<rect width="3" height="3" fill="#dfe9cc"/><line x1="0" y1="0" x2="0" y2="3" stroke="#9cbf7f" stroke-width="0.7"/></pattern>'
            '<pattern id="court" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="4" fill="#f1ead9"/><circle cx="2" cy="2" r="0.35" fill="#cbbd9c"/></pattern>')
