# -*- coding: utf-8 -*-
import pickle, json
from town02lib import *
d = pickle.load(open("_detail.pkl", "rb"))
H, T5H, LANES, FAC, FAC_NOTE, cnt, t5 = d["H"], d["T5H"], d["LANES"], d["FAC"], d["FAC_NOTE"], d["cnt"], d["t5"]
def R(p): return [[round(x, 2), round(y, 2)] for x, y in list(p.exterior.coords)[:-1]]
def poly_out(g):
    if g.is_empty: return None
    if g.geom_type == "MultiPolygon": g = max(g.geoms, key=lambda q: q.area)
    return R(g.simplify(0.05))
houses = []
for z in ("T01", "T02", "T03", "T04", "T05"):
    zs = sorted([h for h in H + T5H if h["zone"] == z], key=lambda h: (round(-h["poly"].centroid.y, 0), h["poly"].centroid.x))
    for i, h in enumerate(zs, 1):
        e = {"id": f"{z}-H{i:03d}", "zone": z, "module": h["type"], "use": h["use"], "street_tag": h["tag"], "footprint": R(h["poly"]),
             "front_door": [round(h["door"][0], 2), round(h["door"][1], 2)], "exterior": "complete 4 sides + roof; no interior (generic house)"}
        if "back_door" in h: e["back_door"] = [round(h["back_door"][0], 2), round(h["back_door"][1], 2)]
        if "yard" in h and not h["yard"].is_empty: e["yard"] = poly_out(h["yard"])
        if h.get("from"): e["source"] = h["from"]
        if h["tag"] == "S09 既有": e["preserve"] = "S09 existing lane-mouth house: reuse existing grey model at its local position"
        houses.append(e)
fac = {}
for k, g in FAC.items():
    fac[k] = {"status": "approved (Elea 2026-12-18)", "polygon": poly_out(g), "note": FAC_NOTE[k]}
fac["東街井場"]["well_center"] = [122, 91.5]; fac["西區井場"]["well_center"] = [-124.1, 60]
fac["東北雨水塘"].update({"center": [150, 114], "radius_m": 7, "area_m2": round(FAC["東北雨水塘"].area), "inflow": [[153, 101], [150, 107]],
                       "overflow_to_wall_drain": [[156, 110], [179, 104]], "drinking_trough": {"center": [150, 122.3], "size": [4, 1], "side": "north bank only"}})
fac["磨坊院洗衣石槽"] = {"status": "approved (Elea 2026-12-18)", "polygon": t5["wash_trough_candidate"][:-1], "note": "引磨坊水道；排水回溪下游；不取井水；不占石階"}
fac["共用晾衣院"] = {"status": "T05 detail", "polygon": t5["laundry_court"][:-1], "laundry_rigs": t5["laundry_rigs"]}
fac["原有井（倉前空地）"] = {"status": "existing landmark", "center": [11, 6]}
out = {
 "version": "TOWN-02 living layout v002 (integrated, five zones)", "date": "2026-12-18", "author": "Claude",
 "status": "research — awaiting joint review and Elea approval; not for Codex yet",
 "base": "plan/v002/town_plan_v002.json (frozen, unchanged)",
 "units": "m", "origin": "倉前空地中心", "axes": "X+東 Y+北",
 "principles": ["三口井供居民生活用水", "洗衣在磨坊院石槽", "菜圃集中西側", "東側大量用水僅靠雨水水塘", "東北角：水塘、牲口圍欄、H-G 草料車棚",
                "R1 東段為市街；倉前空地保持糧運", "保留既有劇情地標、局部場景與相機", "住宅約 241 戶即可，自然增減"],
 "lanes": {k: {"status": "approved (Elea 2026-12-18)" if k != "P1" else "local path (paddock access)", "points": v[0], "width_m": v[1], "name": v[2]} for k, v in LANES.items()},
 "facilities": fac,
 "modules": {k: {"frontage_m": v[0], "depth_m": v[1], "eave_m": v[2], "name": v[4]} for k, v in TYPES.items()} | {"H-G": {"name": "作坊棚／車棚（非住宅）", "size_m": "6–10 × 4–6", "status": "approved (Elea 2026-12-18)"}},
 "exterior_rules": ["屋頂 35–45°", "出簷 0.6–0.9 m", "石砌牆基 0.4–0.6 m", "連棟共用側牆", "H-D 寬門板、支摘窗、雨棚（不占車行淨寬）", "每宅正門朝街巷或 ≥1.2 m 共用通道；後門朝自家院"],
 "counts": {"by_zone": cnt, "inside": sum(cnt.values()), "outer_belt": len(V["outer_belt_houses"]) + 1, "fixed_role_houses_extra": 3,
            "total_households_approx": sum(cnt.values()) + len(V["outer_belt_houses"]) + 1 + 3,
            "note": "固定角色宅（老倉丁家、守橋人家、鎮長宅）為既有地標，另計；艾倫家計入城外帶；H-G 非住宅不計"},
 "houses": houses,
 "preserve": {"S09": "R7 巷口四棟既有民宅與 7 處晾衣竿保留局部相對位置；相機不動", "S10": "磨坊石階、屋簷、米拉位置與相機整體平移 (+35,0)，不縮放",
              "story_landmarks": "糧倉、倉前空地、井、屋簷、木架、守衛室、議事廳、鐘樓、診療所、鎮長宅、老倉丁家、艾倫家、守橋人家、磨坊、藥棚、城門與南路口"},
 "files": {"integrated_svg": "plan/town02/town02_living_plan_v002.svg", "zone_sheets": [f"plan/town02/town02_{z}_detail_v001.svg" for z in ("T01", "T02", "T03", "T04")] + ["plan/town02/t05_detail_v002.svg"]},
}
json.dump(out, open("town02_living_plan_v002.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(out["counts"], len(houses))
