"""Read-only Blender diagnostics. Run in a separate background process with --disable-autoexec."""
import bpy, json
from pathlib import Path
from mathutils import Vector
import sys
s=bpy.context.scene
lay=bpy.context.view_layer
def paths(layer, ancestors=()):
 c=layer.collection
 path=ancestors+({"name":c.name,"hide_select":c.hide_select,"hide_viewport":c.hide_viewport,"layer_exclude":layer.exclude,"layer_hide_viewport":layer.hide_viewport},)
 yield c,path
 for sub in layer.children:yield from paths(sub,path)
lookup={}
for c,path in paths(lay.layer_collection):lookup.setdefault(c.name,[]).append(path)
def data(o):
 return {"name":o.name,"type":o.type,"owned":o.get("fvf_owned"),"kind":o.get("fvf_kind"),"identity":o.get("identity"),"parent":o.parent.name if o.parent else None,"location":list(o.location),"rotation":list(o.rotation_euler),"matrix_world":[list(row) for row in o.matrix_world],"hide_select":o.hide_select,"hide_get":o.hide_get(),"visible":o.visible_get(),"selected":o.select_get(),"location_locks":list(o.lock_location),"rotation_locks":list(o.lock_rotation),"scale_locks":list(o.lock_scale),"display_type":o.empty_display_type if o.type=="EMPTY" else None,"display_size":o.empty_display_size if o.type=="EMPTY" else None,"show_in_front":o.show_in_front,"show_name":o.show_name,"constraints":[[c.name,c.type,c.mute] for c in o.constraints],"animation_drivers":[d.data_path for d in o.animation_data.drivers] if o.animation_data else [],"collection_paths":[p for c in o.users_collection for p in lookup.get(c.name,[])],"children":[{"name":x.name,"parent":x.parent.name if x.parent else None,"owned":x.get("fvf_owned"),"kind":x.get("fvf_kind"),"hide_select":x.hide_select,"visible":x.visible_get()} for x in o.children_recursive]}
roots=[o for o in s.objects if o.get("fvf_kind")=="actor" or o.get("fvf_kind")=="prop"]
# Screens are saved in the blend. Native GUI events cannot be verified in background mode.
screens=[]
for screen in bpy.data.screens:
 views=[]
 for a in screen.areas:
  if a.type=="VIEW_3D":
   sp=a.spaces.active;rv=sp.region_3d
   views.append({"x":a.x,"width":a.width,"perspective":rv.view_perspective,"overlays":sp.overlay.show_overlays,"show_extras":sp.overlay.show_extras,"show_xray":sp.shading.show_xray,"lock_camera":sp.lock_camera,"local_view":bool(sp.local_view),"show_gizmo":sp.show_gizmo,"gizmo_translate":sp.show_gizmo_object_translate,"gizmo_rotate":sp.show_gizmo_object_rotate,"tool_header":sp.show_region_tool_header if hasattr(sp,"show_region_tool_header") else None,"show_region_ui":sp.show_region_ui})
 if views:screens.append({"name":screen.name,"views":views})
workspaces=[{"name":ws.name,"screens":[scr.name for scr in ws.screens]} for ws in bpy.data.workspaces]
res={"file":bpy.data.filepath,"version":bpy.app.version_string,"scene":s.name,"view_layer":lay.name,"active_object":lay.objects.active.name if lay.objects.active else None,"camera":s.camera.name if s.camera else None,"roots":[data(o) for o in roots],"screens":screens,"workspaces":workspaces,"text_blocks":[t.name for t in bpy.data.texts]}
output=Path(globals()["diagnostic_output"]) if "diagnostic_output" in globals() else Path(sys.argv[sys.argv.index("--")+1]);output.write_text(json.dumps(res,ensure_ascii=False,indent=2))
print("DIAGNOSTIC_WRITTEN",str(output),len(roots))

