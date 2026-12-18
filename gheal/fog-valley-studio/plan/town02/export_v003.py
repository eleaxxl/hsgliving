# -*- coding: utf-8 -*-
"""TOWN-02 建模交接資料 v003（Claude 2026-12-18）：完整房屋清單（城內、城外、固定角色宅）、生活設施、模組規格、資產對照、保護清單。"""
import pickle, json, csv, io
from town02lib import *
d = pickle.load(open("_final.pkl", "rb"))
H, T5H, LANES, FAC, FAC_NOTE, t5 = d["H"], d["T5H"], d["LANES"], d["FAC"], d["FAC_NOTE"], d["t5"]
def R(p): return [[round(x, 2), round(y, 2)] for x, y in list(p.exterior.coords)[:-1]]
def P(g):
    if g is None or g.is_empty: return None
    if g.geom_type == "MultiPolygon": g = max(g.geoms, key=lambda q: q.area)
    return R(g.simplify(0.05))
def facing(door, poly):
    c = poly.centroid; vx, vy = door[0] - c.x, door[1] - c.y
    a = math.degrees(math.atan2(vy, vx)) % 360
    return ["E", "NE", "N", "NW", "W", "SW", "S", "SE"][int(((a + 22.5) % 360) // 45)], round(a, 1)
import math
MOD = {
 "H-A": {"name": "小型獨立宅", "footprint_m": "5–6 × 6–7.5", "storeys": "1（可有閣樓）", "eave_m": "2.8–3.2", "ridge_m": "4.5–5.5", "front": "單扇木門 0.9 m＋1–2 小窗", "variants": 2},
 "H-B": {"name": "一般住宅", "footprint_m": "6–8 × 8–10", "storeys": "1–1.5", "eave_m": "3.0–3.8", "ridge_m": "5.5–7.0", "front": "木門 1.0 m＋2 窗；側或後設柴棚", "variants": 3},
 "H-C": {"name": "沿街連棟", "footprint_m": "4.5–6 × 8–10", "storeys": "2 或 1＋閣樓", "eave_m": "4.5–5.5", "ridge_m": "6.5–8.0", "front": "臨街木門＋2 樓小窗；相鄰共側牆、屋頂可連續", "variants": 3},
 "H-D": {"name": "住商混合（前店後住）", "footprint_m": "6–8 × 9–11", "storeys": "2", "eave_m": "4.5–5.5", "ridge_m": "7.0–8.0", "front": "寬門板或支摘窗店面 2.5–3.5 m＋雨棚（不超出路緣）", "variants": 3},
 "H-E": {"name": "院落作坊宅", "footprint_m": "7–10 × 8–11", "storeys": "1–1.5", "eave_m": "3.2–4.0", "ridge_m": "5.5–7.0", "front": "臨街木門；工作院大門 2.5–3 m 供車", "variants": 2},
 "H-F": {"name": "城外倚牆宅", "footprint_m": "5–7 × 5–7", "storeys": "1", "eave_m": "2.6–3.0（低於城牆頂 3.2 m）", "ridge_m": "單坡，向外（南）洩水", "front": "門朝外（南），小徑接南路", "variants": 2},
 "H-G": {"name": "作坊棚／車棚（非住宅）", "footprint_m": "6–10 × 4–6", "storeys": "1", "eave_m": "2.6–3.0", "ridge_m": "單坡或雙坡；一側半開敞", "front": "開口朝路或院", "variants": 2},
}
COMMON = ["屋頂 35–45°，屋瓦或木板瓦", "出簷 0.6–0.9 m；獨立宅相鄰時可縮簷避免互碰", "石砌牆基 0.4–0.6 m，上為木構或抹灰牆", "四面外牆與屋頂完整，一般住宅不建室內",
          "每宅前門朝街巷或 ≥1.2 m 共用通道；後門朝自家院；不朝實牆開門", "院落用木籬或矮石牆，留院門，不封死前後門", "地面標高沿用既有地形，不另做精細地形"]
houses = []
def add(hid, zone, mod, use, poly, door, back=None, yard=None, tag="", src="", preserve=None, note=None):
    f, ang = facing(door, poly)
    e = {"id": hid, "zone": zone, "module": mod, "use": use, "street": tag, "footprint": R(poly), "front_door": [round(door[0], 2), round(door[1], 2)],
         "facing": f, "facing_deg": ang, "back_door": [round(back[0], 2), round(back[1], 2)] if back else None, "yard": P(yard), "exterior": "完整四面＋屋頂；無室內"}
    if src: e["source"] = src
    if preserve: e["preserve"] = preserve
    if note: e["note"] = note
    houses.append(e)
for z in ("T01", "T02", "T03", "T04", "T05"):
    zs = sorted([h for h in H + T5H if h["zone"] == z], key=lambda h: (round(-h["poly"].centroid.y, 0), h["poly"].centroid.x))
    for i, h in enumerate(zs, 1):
        add(f"{z}-H{i:03d}", z, h["type"], h["use"], h["poly"], h["door"], h.get("back_door"), h.get("yard"), h["tag"], h.get("from", ""),
            "S09 巷口既有民宅：沿用原模型與局部位置" if h["tag"] == "S09 既有" else None)
# 城外住宅帶
for i, (x, y) in enumerate(V["outer_belt_houses"], 1):
    lean = abs(y + 31.4) < 0.3 or abs(y + 33.8) < 0.3
    poly = box(x - 3.5, y - 3, x + 3.5, y + 3); door = (x, y - 3)
    add(f"OB-H{i:03d}", "城外", "H-F", "住宅（城外住宅帶）", poly, door, None, box(x - 3.5, y - 8, x + 3.5, y - 3), "南路小徑",
        note="倚牆第一排：北牆貼城牆南面，單坡向南洩水" if lean else "城外第二排：獨立小宅，小徑接南路")
# 固定角色宅（既有地標，引用 v002，不重建）
LMk = V["landmarks"]
FIXED = [("FX-ALLEN", "艾倫家", "城外", (2, -34.4), "倚牆於城外；門朝南經 S1 接南路；既有角色宅，不重建、不重算"),
         ("FX-KEEPER", "老倉丁家", "T04", (30.5, -17), "米拉同住；西向小院與 1.4 m 矮牆；既有角色宅"),
         ("FX-BRIDGEKEEPER", "守橋人家", "T02", (-52, 170), "東門經專用通路接北門路；既有角色宅，隨北門移位"),
         ("FX-MAYOR", "鎮長宅", "T01", (0, 104), "建物北移 45 m；院門朝南接 R15；宅院 36×42 m；既有角色宅與室內")]
for fid, nm, z, door, note in FIXED:
    v = LMk[nm]; c = v["c"]; poly = box(c[0] - v["w"] / 2, c[1] - v["d"] / 2, c[0] + v["w"] / 2, c[1] + v["d"] / 2)
    add(fid, z, "既有地標", nm, poly, door, None, None, "", "v002 landmark", "既有模型與室內、相機保留；只依 v002 位移", note)
# 生活設施
fac = {}
for k, g in FAC.items():
    fac[k] = {"polygon": P(g), "note": FAC_NOTE[k], "status": "approved"}
fac["東街井場"]["well_mouth"] = list(d["WELLS"]["F-WELL-E 東街井"]); fac["西區井場"]["well_mouth"] = list(d["WELLS"]["F-WELL-W 西區井"])
fac["原井（倉前空地）"] = {"well_mouth": [11, 6], "status": "existing landmark"}
fac["東北雨水塘"].update({"center": [150, 114], "radius_m": 7, "area_m2": round(FAC["東北雨水塘"].area), "inflow": [[153, 101], [150, 107]],
                       "overflow_to_wall_drain": [[156, 110], [179, 104]], "wall_drain": "牆腳手掌大小排水孔，非人行洞",
                       "drinking_lane": P(d["DRINK_LANE"]), "drinking_trough": P(d["TROUGH"]), "non_potable": True})
fac["牲口圍欄"]["gates"] = {k: {"at": list(v["at"]), "width_m": v["width"], "to": v["to"]} for k, v in d["GATES"].items()}
for k, v in d["SHED_DOORS"].items(): fac[k]["door"] = list(v["door"]); fac[k]["faces"] = v["faces"]
fac["木石作坊卸料院"]["driveway"] = {"points": d["DRIVE_N"], "width_m": 3.5}
fac["守橋人家專用通路"] = {"points": d["PATH_BK"], "width_m": 2.4, "status": "approved fix"}
fac["磨坊院洗衣石槽"] = {"polygon": t5["wash_trough_candidate"][:-1], "status": "approved", "note": "引磨坊水道，排水回溪下游；不取井水；不占石階與車行區"}
fac["共用晾衣院"] = {"polygon": t5["laundry_court"][:-1], "laundry_rigs": t5["laundry_rigs"], "note": "R14 西側留入口；晾衣竿不阻通行"}
fac["磨坊水車維修平台"] = {"polygon": [[-197.4, -32.5], [-195.8, -32.5], [-195.8, -29.9], [-197.4, -29.9]], "access": "由磨坊內部出入；不另開可通行牆洞"}
fac["磨坊院（卸貨、迴車）"] = {"polygon": [[-179, -33], [-165, -33], [-165, -17], [-179, -17]], "note": "迴車以實際糧車模型確認；石槽、石階靠邊"}
# 資產對照（依 TOWN-01 建築清冊快照）
inv = list(csv.reader(io.StringIO(open("town01_inventory_snapshot.csv", encoding="utf-8-sig").read().replace("\\", ""))))
inv = [r for r in inv[1:] if len(r) > 2]
pools = {}
for r in inv: pools.setdefault(r[2], []).append(r[1])
need = {}
for h in houses:
    if h["module"] == "既有地標": continue
    need[h["zone"]] = need.get(h["zone"], 0) + 1
asset_rules = {
 "source_file": "fog-valley-town-v001.blend（TOWN-01｜霧谷鎮主模型）；S09/S10 局部：episode1-west-lane-s09-s10-v001.blend、ART-03D/S09/S09-director-work-v003.blend",
 "inventory_snapshot": "plan/town02/town01_inventory_snapshot.csv（Drive 建築清冊 1xC_7LxTbYCcQBF9uVlkAICDf0Q3MjHwc 的快照）",
 "pools": {k: len(v) for k, v in pools.items()},
 "need_by_zone": need, "need_total_generic": sum(need.values()),
 "assignment": [
   {"target": "T05（28）＋城外住宅帶 10", "pool": "reused_S09_S10（47）", "rule": "S09 巷口四棟保留原模型與局部位置；其餘依面寬、進深最接近者實例化；剩 9 棟轉 T02"},
   {"target": "T01（28）", "pool": "reused_SET01（28）", "rule": "已有立面；H-D 需換店面門窗"},
   {"target": "T02（60−9）、T03（98）、T04（7）", "pool": "new_provisional（168）", "rule": "依模組尺寸挑選；共用 156 棟，剩 12 棟收入資產庫"},
   {"target": "H-G 作坊棚／車棚 3 棟", "pool": "新建", "rule": "草料車棚、東南車棚、北門作坊棚"}],
 "landmarks": {
   "原位不動": ["granary", "grain_yard", "well", "west_eaves", "guardroom", "council_hall", "bell_tower", "clinic", "keeper_house", "rear_alley", "laundry_lane（改依 v002 R7）", "timber_rack"],
   "位移（整組平移，不縮放，局部相機同移）": {"mayor_house": "(0,+45) 建物中心 y71→116；室內同移", "mill＋水車＋石階＋屋簷＋S10 組": "(+35,0)",
       "east_gate": "(−27,0) → (199.92,12.5)", "north_gate": "→ (−40,185)", "bridgekeeper_house": "→ (−56,170)", "medicine_shed": "→ (288.8,31.5)", "allen_house": "→ (2,−31.4) 倚牆城外"},
   "退役": {"TOWN-01 暫定南門門樓 (−20,−57.5)": "Elea 定案南路口無門樓：移除門樓，改 4.5 m 牆口", "TOWN-01 城牆補段": "依 v002 牆段重建（3.2 m 高、在開口處斷開）"}},
 "note": "本表依清冊名稱與數量規劃；實際 collection／object 名稱與位置須由 Codex 在 blend 內核對。總需求 231 棟一般住宅 ≤ 243 棟既有資產。"}
PROTECT = {
 "S09 晾衣竿巷": ["S09 原有四棟巷口民宅（S09/S10 v001 所稱「原四棟」）", "S09 v003 補建四棟（清冊：晾衣巷民宅 01–04｜暫定）", "七處晾衣設施（14 根木竿、7 條繩、21 件衣物）", "三位婦人、守衛灰模及頸部修正", "S09 35 mm 相機與 capture-v001／v002 鏡位資料", "R7 巷寬 3 m、巷口石板與積水灰模"],
 "S10A/B/C 磨坊": ["磨坊東門石階、屋簷", "坐姿米拉、雙手包紮、鑰匙放置／收回、小冊子（敘事狀態）", "巷口群眾", "S10 相機三組", "以上整組平移 (+35,0)，不縮放"],
 "其他故事地標": ["糧倉（含帳房、防火門、正門、側門）", "倉前空地、井、屋簷、木架", "守衛室（室內：木桌、長凳、油燈、五銅鉤）", "議事廳、鐘樓", "診療所", "鎮長宅（室內與門燈）", "老倉丁家與矮牆", "艾倫家", "守橋人家", "北門、東門、藥棚", "121 台既有相機與 ART03 全鏡位工作棚、S06–S10 原場景"],
}
out = {"version": "TOWN-02 modelling handoff data v003", "date": "2026-12-18", "author": "Claude",
 "status": "configuration finalizable (GPT final review 2026-12-18); handoff awaiting Elea approval — not yet for Codex",
 "base": {"plan": "plan/v002/town_plan_v002.json (frozen)", "world_constraints": "config/world_constraints.json v1.3.2", "previous": "town02_living_plan_v002.json (kept)"},
 "units": "m", "origin": "倉前空地中心", "axes": "X+東 Y+北 Z+上", "precedence": "v002 > town02 v003 > 舊 provisional／歷史值",
 "fixes_from_final_review": d["FIX"],
 "counts": {"inside_generic": sum(1 for h in houses if h["zone"] in ("T01", "T02", "T03", "T04", "T05") and h["module"] != "既有地標"), "outer_generic": sum(1 for h in houses if h["zone"] == "城外" and h["module"] == "H-F"),
            "fixed_role": 4, "households_total": None},
 "modules": MOD, "exterior_rules": COMMON, "lanes": {k: {"points": v[0], "width_m": v[1], "name": v[2], "status": "approved"} for k, v in LANES.items()},
 "facilities": fac, "houses": houses, "asset_mapping": asset_rules, "protect": PROTECT}
c = out["counts"]; c["households_total"] = c["inside_generic"] + c["outer_generic"] + 4
c["note"] = "固定角色宅 4（艾倫家、老倉丁家、守橋人家、鎮長宅）；H-G 非住宅不計"
json.dump(out, open("town02_modelling_handoff_v003.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(c, asset_rules["pools"], need)
# 建築清冊 CSV（給 Codex 對照）
with open("town02_buildings_v003.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "zone", "module", "use", "street", "front_door_x", "front_door_y", "facing", "back_door", "preserve", "note"])
    for h in houses: w.writerow([h["id"], h["zone"], h["module"], h["use"], h["street"], *h["front_door"], h["facing"], h["back_door"] or "", h.get("preserve", ""), h.get("note", "")])
