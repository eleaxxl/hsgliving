import json
P='config/world_constraints.json'
w=json.load(open(P,encoding='utf-8'))
v=json.load(open('plan/v002/town_plan_v002.json',encoding='utf-8'))
Lm=v['landmarks']
def lm(n):
    x=Lm[n]; return {"center":list(x['c']),"size_xy":[x.get('w'),x.get('d')]} if 'w' in x else {"center":list(x['c'])}
REF="plan/v002/town_plan_v002.json"
V2={
 "grain_yard":lm("倉前空地"),"well":lm("井"),"west_eaves":lm("屋簷"),
 "stone_road":{"road_id":"R1","width":6.0,"centerline_y":12.5,"west_extension":"to mill yard via (-160,-6),(-171,-17)"},
 "granary":lm("糧倉"),"granary_main_door":{"center":[-5.3,-8]},"granary_side_door":{"center":[13,-20]},
 "rear_alley":{"road_id":"R6","width":3.0,"note":"runs along the inside foot of the south wall"},
 "guardroom":lm("守衛室"),"council_hall":lm("議事廳"),"bell_tower":lm("鐘樓"),
 "mayor_house":dict(lm("鎮長宅"),property_bbox={"x":[-18,18],"y":[104,146]},gate=[0,104],moved="north 45 m from building centre y=71 (Elea 2026-12-18)"),
 "clinic":lm("診療所"),"keeper_house":lm("老倉丁家"),
 "allen_house":dict(lm("艾倫家"),outside_wall=True,door="south, path S1 to south road",note="leans against outside face of south wall (Elea 2026-12-18)"),
 "laundry_lane":{"road_id":"R7","width":3.0,"length_m":145.5},
 "mill":dict(lm("磨坊"),west_wall_is_town_wall=True,moved="east 35 m (rigid shift, no scaling)",wheel=v['wheel'],mill_yard=v['mill_yard']),
 "east_gate":{"center":list(v['nodes']['EG']),"clear_width":3.6,"moved":"west 27 m"},
 "medicine_shed":dict(lm("藥棚"),entrance=[288.8,28.5],distance_from_gate_along_road_m=90),
 "north_gate":{"center":list(v['nodes']['NG']),"clear_width":3.6,"moved":"to new north wall"},
 "bridgekeeper_house":dict(lm("守橋人家"),door="east to R2"),
 "west_creek":{"centerline":v['creek']['centerline'],"width":8,"note":v['creek']['note']},
 "south_road":{"road_id":"R8","passes_wall_at":list(v['nodes']['SO']),"opening_clear_width":4.5,"gatehouse":False},
}
for loc in w['locations']:
    if loc['id'] in V2:
        loc['v002']=V2[loc['id']]; loc['v002_status']='approved (PLAN-01 v002)'
w['locations'].append({"id":"timber_rack","name":"木架","v002":lm("木架"),"v002_status":"approved (PLAN-01 v002)"})
w['locations'].append({"id":"town_wall","name":"城牆","v002":{"centerline_loop":v['wall']['centerline_loop'],"segments":v['wall']['segments'],"thickness":2.4,"height":3.2,"openings":v['wall']['openings']},"v002_status":"approved (PLAN-01 v002)","note":"south wall runs continuously along the south edge of the rear alley; only opening there is the 4.5 m south road gap (Elea 2026-12-18)"})
w['locations'].append({"id":"green_belt","name":"城牆內側綠帶","v002":{"area_m2":v['green_belt_m2'],"between":"mayor property north edge y=146 and north wall"},"v002_status":"approved (PLAN-01 v002)"})
w['locations'].append({"id":"outer_belt","name":"城外住宅帶","v002":{"houses":v['outer_belt_houses'],"note":"grew south because the town was full; houses lean on the wall, doors face outward"},"v002_status":"approved (PLAN-01 v002)"})
for c in w['connections']:
    if c.get('to')=='east_gate' or c.get('from')=='east_gate':
        c['superseded_by_v002']="Measured on v002 roads: full 11-minute route 628 m (guardroom→east gate→shed→east gate→clinic). Single-segment 300–350 m range retired (Elea C1)."
    if c.get('from')=='granary_side_door' and c.get('to')=='guardroom':
        c['v002_measured_round_trip_m']=169
for r in w['routes']:
    if r['id']=='R_guard_11min': r['v002_measured_walk_m']=628; r['v002_note']="≈8.2–9.5 min incl. ~3 min search+handover; remainder absorbed by rain/mud; end point is clinic handover"
    if r['id']=='R_allen_rescue': r['v002_measured']={"side_door_to_mill_m":222,"mill_to_well_m":205,"side_door_guardroom_round_trip_m":169}
dr=w['dimensions_ranges']; ds=w['dimensions_ranges_status']
dr['town_width_ew']=[380,420]; ds['town_width_ew']='v002: 399 m (wall centreline)'
dr['town_depth_ns']=[220,240]; ds['town_depth_ns']='v002: 231 m (wall centreline)'
dr['side_door_to_mill']=[200,300]; ds['side_door_to_mill']='v002 measured 222 m (Elea C2)'
for k in ('guardroom_to_east_gate_research','guardroom_to_east_gate_test'):
    ds[k]='retired by v002 (use full 11-minute route length 550–700 m; v002 = 628 m)'
dr['guard_11min_route_total']=[550,700]; ds['guard_11min_route_total']='v002 measured 628 m'
dr['wall_height']=[3.0,3.5]; ds['wall_height']='v002 standard 3.2 m'
dr['stone_road_width']=[5,6]; ds['stone_road_width']='v002 6.0 m (narrows to 3.6 m at gates)'
w['plan_v002']={"file":REF,"svg":"plan/v002/town_plan_v002.svg","status":"frozen 2026-12-18","extent":v['extent'],
 "elea_decisions_20261218":[
  "South wall runs along south edge of rear alley; Allen's house leans on the outside face; Allen passes through the south road opening and the rear alley, which is why he hears the knocking (no text change)",
  "South road opening has no gatehouse; clear width 4.5 m",
  "Water wheel sits directly in the creek",
  "N-D3 direction approved: mayor house north 45 m with garden and green belt; north gate (-40,185) and bridgekeeper house (-56,170); mill east 35 m; east gate west 27 m; medicine shed ~90 m outside east gate",
  "Wall height standard 3.2 m (Claude/GPT consensus)",
  "Principle: readers never see the plan; the town remains imagination; be reasonable, not dogmatic"],
 "supersedes":"provisional_center values of listed locations; earlier dimension ranges marked retired",
 "unchanged":"text, V5.1, topology, Q1–Q5, D1–D5 narrative order"}
m=w['meta']; m['version']='1.3.0'; m['date']='2026-12-18'
m['title']='霧谷紀事｜Codex world constraints v1.3'
m['revision']={"previous_version":"1.2.0","previous_blob":"e1ce726eb35785c24e80729c6b0360feb31a159a","date":"2026-12-18","geometry_baseline":"PLAN-01 v002","target_phase":"TOWN-02 living town layout",
 "note":"Synced to frozen PLAN-01 v002 (Claude). v002 fields added to locations; provisional fields retained as history; new locations town_wall, timber_rack, green_belt, outer_belt; single-segment east-gate ranges retired.",
 "history":m.get('revision')}
m['plan_v002']=REF
json.dump(w,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('ok', sum(1 for l in w['locations'] if 'v002' in l))
