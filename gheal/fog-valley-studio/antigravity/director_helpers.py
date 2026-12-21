"""Fog Valley director helpers for Blender 4.5.17 / Viewfinder 0.1.1.

Use only in a new, independent scene/workfile. No installation, file-system changes
outside explicit output paths, network calls, or modifications to Viewfinder.
"""
import hashlib
import json
import math
import sys
from pathlib import Path
import bpy
from mathutils import Matrix, Quaternion, Vector
from bpy_extras.object_utils import world_to_camera_view

TOOLS = Path("/Volumes/FLBR/FogValleyStudio/tools")
TOWN_SHA256 = "555ac0bd80d4e065ce5d84eb3ad2819c377462a4cb48e74982300e8e62da4f81"


def file_digest(path):
    """Stream large blend files instead of reading them all into memory."""
    path = Path(path)
    md5, sha = hashlib.md5(), hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            md5.update(block)
            sha.update(block)
    return {"name": path.name, "bytes": path.stat().st_size,
            "md5": md5.hexdigest(), "sha256": sha.hexdigest()}


def viewfinder():
    """Load the existing project-local addon, never install or replace it."""
    if str(TOOLS) not in sys.path:
        sys.path.insert(0, str(TOOLS))
    import fog_valley_viewfinder as f
    if not hasattr(bpy.types.Scene, "fvf"):
        f.register()
    if f.VERSION != "0.1.1":
        raise RuntimeError("Unexpected Viewfinder version")
    return f


def edit_roots(scene, collections):
    """Explicit scene-local editable collections, never all owned city objects."""
    result = {}
    for collection in collections:
        if isinstance(collection, str):
            collection = bpy.data.collections[collection]
        for obj in collection.all_objects:
            if obj.name in scene.objects and obj.get("fvf_kind") in ("actor", "prop"):
                result[obj.name] = obj
    return list(result.values())


def select_proxy(scene, obj):
    """Set the V0.1.1 dropdown explicitly; native selection alone won't sync it."""
    if bpy.context.scene != scene or not obj.visible_get():
        raise ValueError("Choose a visible root in the active scene")
    if obj.get("fvf_kind") not in ("actor", "prop") or not obj.get("fvf_owned"):
        raise ValueError("Not an editable director root")
    f = viewfinder()
    p = scene.fvf
    p.proxy_pick = obj.name
    f.loadproxy(p, bpy.context)
    if bpy.context.view_layer.objects.active != obj:
        raise RuntimeError("Proxy did not become active")


def configure_controls(scene, roots, *, focus=None, distance=None, selected=None):
    """Enable direct G/R Z control for a verified list of scene-local roots.

    Call AFTER making the intended GUI workspace and scene active. This routine
    preserves camera and object transforms; it changes selection/control settings.
    Shared city collections must be protected via a scene-local wrapper upstream.
    """
    if bpy.context.scene != scene:
        raise ValueError("Activate the intended scene before configuring it")
    f = viewfinder()
    w = bpy.context.window
    views = sorted((a for a in w.screen.areas if a.type == "VIEW_3D"),
                   key=lambda a: a.x)
    if len(views) < 2:
        raise RuntimeError("Open the saved Viewfinder workspace with at least two 3D views")
    if not scene.camera or not scene.camera.get("fvf_owned"):
        raise RuntimeError("Expected the existing scene-local owned working camera")
    roots = list(dict.fromkeys(roots))
    if not roots:
        raise ValueError("Specify editable roots explicitly")
    camera_before = camera_state(scene.camera)
    before = {o.name: matrix(o) for o in roots}
    selectable = set()
    def walk(layer, blocked=False):
        blocked = blocked or layer.exclude or layer.hide_viewport or layer.collection.hide_viewport or layer.collection.hide_select
        if not blocked:
            selectable.update(obj.name for obj in layer.collection.objects)
        for child in layer.children:
            walk(child, blocked)
    walk(bpy.context.view_layer.layer_collection)
    inaccessible = [o.name for o in roots if o.visible_get() and o.name not in selectable]
    if inaccessible:
        raise RuntimeError("Editable roots are under a locked collection: " + ", ".join(inaccessible))
    for obj in roots:
        if obj.name not in scene.objects or obj.get("fvf_kind") not in ("actor", "prop"):
            raise ValueError(f"Invalid edit root: {obj.name}")
        obj["fvf_owned"] = True
        if "identity" not in obj:
            obj["identity"] = obj.name
        obj.hide_select = False
        if obj.type == "EMPTY":
            obj.empty_display_type = "SPHERE"  # Top view shows the tested selectable control loop.
            obj.empty_display_size = max(.14, obj.empty_display_size)
            obj.show_in_front = True
            obj.show_name = True
            if obj.get("fvf_kind") == "prop" and obj.parent is not None:
                # Keep attached props independently editable without covering the actor foot control.
                obj.empty_display_size = min(.08, obj.empty_display_size)
                obj.show_in_front = False
                obj.show_name = False
        if obj.get("fvf_kind") == "actor":
            obj.lock_location = (False, False, True)
            obj.lock_rotation = (True, True, False)
            obj.lock_scale = (True, True, True)
        # Individual props nested in a person remain independently selectable.
        # Body/prop meshes remain editable via explicit pose mode below.
        for part in obj.children_recursive:
            if part.get("fvf_kind") == "part":
                part.hide_select = True
    left = views[0]
    sp = left.spaces.active
    sp.use_local_camera = False
    sp.region_3d.view_perspective = "ORTHO"
    sp.region_3d.view_rotation = Quaternion((1, 0, 0, 0))
    if focus is not None:
        sp.region_3d.view_location = Vector(focus)
    if distance is not None:
        sp.region_3d.view_distance = float(distance)
    sp.overlay.show_overlays = True
    sp.overlay.show_extras = True
    sp.overlay.show_text = True
    sp.overlay.show_relationship_lines = False
    sp.overlay.show_floor = False
    sp.overlay.show_axis_x = False
    sp.overlay.show_axis_y = False
    sp.shading.type = "SOLID"
    sp.shading.show_xray = True
    sp.shading.xray_alpha = .35
    sp.lock_camera = False
    sp.show_gizmo = True
    sp.show_region_ui = False
    # Preserve two- and three-view workspaces; use the real scene camera in both.
    for area in views[1:]:
        view = area.spaces.active
        view.use_local_camera = False
        view.region_3d.view_perspective = "CAMERA"
        view.lock_camera = False
        view.overlay.show_overlays = False
        view.show_region_ui = area == views[-1]
        view.show_gizmo = False
    p = scene.fvf
    p.lock = False
    p.ui_mask = False
    p.labels = False
    p.camera_pick = scene.camera.name
    f.readcam(scene)
    bpy.context.view_layer.update()
    visible = [o for o in roots if o.visible_get()]
    if not visible:
        raise RuntimeError("No visible editable root")
    if selected is None:
        selected = next((o for o in visible if o.get("fvf_kind") == "actor"), visible[0])
    if selected not in visible:
        raise ValueError("Selected root is hidden or out of scope")
    select_proxy(scene, selected)
    assert before == {o.name: matrix(o) for o in roots}
    assert camera_before == camera_state(scene.camera)
    return {"left_extras": sp.overlay.show_extras, "left_xray": sp.shading.show_xray,
            "root_count": len(roots), "selected": selected.name,
            "camera_unchanged": True}


def pose_edit(actor, enabled=False):
    """Unlock only this actor's articulated parts for explicit limb editing.

    Restore default whole-person mode afterward; props retain independent roots.
    """
    if actor.get("fvf_kind") != "actor":
        raise ValueError("Expected actor root")
    for part in actor.children_recursive:
        if part.get("fvf_kind") == "part":
            ancestor = part.parent
            while ancestor and ancestor != actor and ancestor.get("fvf_kind") != "prop":
                ancestor = ancestor.parent
            if ancestor == actor:
                part.hide_select = not enabled


def clone_tree(source, collection, name, *, copy_geometry=True):
    """Copy a complete actor/prop hierarchy; preserve local transforms and nesting."""
    root = source.copy()
    root.name = name
    collection.objects.link(root)
    root.parent = None
    root.matrix_world = source.matrix_world.copy()
    def rec(old_parent, new_parent):
        for old in old_parent.children:
            obj = old.copy()
            obj.name = name + "｜" + old.name.split("｜")[-1]
            collection.objects.link(obj)
            if copy_geometry and obj.type in ("MESH", "CURVE") and obj.data:
                obj.data = obj.data.copy()
            obj.parent = new_parent
            obj.matrix_parent_inverse = old.matrix_parent_inverse.copy()
            obj.matrix_basis = old.matrix_basis.copy()
            rec(old, obj)
    rec(source, root)
    return root


def limb_between(part, start, end, *, overlap=1.025):
    """Set one proxy limb in parent-local coordinates. No world-axis surprises."""
    a, b = Vector(start), Vector(end)
    delta = b - a
    if delta.length == 0:
        raise ValueError("Limb endpoints coincide")
    length = max(v[2] for v in part.bound_box) - min(v[2] for v in part.bound_box)
    if length <= 0:
        raise ValueError("Expected a Z-axis limb mesh")
    part.location = (a + b) / 2
    part.rotation_euler = delta.to_track_quat("Z", "Y").to_euler()
    part.scale.z = delta.length / length * overlap


def attach_prop(prop, parent, *, local_matrix=None):
    """Parent the independent prop root to a hand/belt, preserving world pose by default."""
    bpy.context.view_layer.update()
    old = prop.matrix_world.copy()
    prop.parent = parent
    prop.matrix_parent_inverse = Matrix.Identity(4)
    if local_matrix is None:
        prop.matrix_world = old
    else:
        prop.matrix_basis = Matrix(local_matrix)
    prop["fvf_owned"] = True
    prop["fvf_kind"] = "prop"
    bpy.context.view_layer.update()


def matrix(obj):
    return [[float(v) for v in row] for row in obj.matrix_world]


def camera_state(cam):
    return {"name": cam.name, "matrix_world": matrix(cam),
            "location": list(cam.location), "rotation_euler": list(cam.rotation_euler),
            "lens_mm": cam.data.lens, "sensor_width_mm": cam.data.sensor_width,
            "sensor_height_mm": cam.data.sensor_height, "sensor_fit": cam.data.sensor_fit,
            "shift": [cam.data.shift_x, cam.data.shift_y], "type": cam.data.type,
            "clip": [cam.data.clip_start, cam.data.clip_end],
            "ortho_scale": cam.data.ortho_scale}


def entity_state(obj):
    return {"name": obj.name, "kind": obj.get("fvf_kind"),
            "identity": obj.get("identity"), "pose": obj.get("pose"),
            "height_m": obj.get("height"), "relation": obj.get("fvf_relation", ""),
            "parent": obj.parent.name if obj.parent else None, "matrix_world": matrix(obj),
            "matrix_basis": [[float(v) for v in row] for row in obj.matrix_basis],
            "location": list(obj.location), "rotation_euler": list(obj.rotation_euler),
            "dimensions": list(obj.dimensions), "visible": obj.visible_get(),
            "hidden_render": obj.hide_render}


def next_directory(parent, shot_id):
    parent = Path(parent)
    parent.mkdir(parents=True, exist_ok=True)
    i = 1
    while (parent / f"{shot_id}-preview-v{i:03d}").exists():
        i += 1
    out = parent / f"{shot_id}-preview-v{i:03d}"
    out.mkdir()
    return out


def write_json(path, data):
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def capture_preview(scene, out, *, shot_id, source_model, source_sha256, story,
                    collections, references=None):
    """Capture the actual selected camera without modifying saved original file.

    Output a candidate only. Keep model/set context distinct from old addon card.
    The folder must be new/empty. Annotation/top-view bases support later approved package.
    """
    if scene != bpy.context.scene or not scene.camera:
        raise ValueError("Activate the director scene and camera")
    out = Path(out)
    if not out.is_dir() or any(out.iterdir()):
        raise ValueError("Use a new empty output folder")
    if file_digest(source_model)["sha256"] != source_sha256:
        raise ValueError("Source model SHA256 mismatch")
    layer = bpy.context.view_layer
    layer.update()
    cam = scene.camera
    cam_before = camera_state(cam)
    roots = edit_roots(scene, collections)
    entities = {o.name: o for o in roots}
    for root in roots:
        for obj in root.children_recursive:
            if obj.name in scene.objects:
                entities[obj.name] = obj
    original = {name: matrix(o) for name, o in entities.items()}
    all_scene_matrices = {o.name: matrix(o) for o in scene.objects}
    original_file = bpy.data.filepath
    prior = (scene.render.engine, scene.render.resolution_x, scene.render.resolution_y,
             scene.render.resolution_percentage, scene.render.filepath,
             scene.render.image_settings.file_format, scene.render.film_transparent)
    info = {"schema_version": "1.0.0", "shot_id": shot_id,
            "status": "candidate_awaiting_Elea_confirmation",
            "tool_version": "0.1.1", "axes": "X+ east, Y+ north, Z+ up; meters",
            "model": {"path": str(source_model), "sha256": source_sha256},
            "set_context": {"actual_workfile": original_file, "scene_name": scene.name,
                            "view_layer": layer.name, "staging": "staging.blend"},
            "story": story, "resolution": [1920, 1080], "references": references or {},
            "camera": cam_before,
            "set_entities": [entity_state(o) for o in entities.values()]}
    try:
        scene.render.engine = "BLENDER_WORKBENCH"
        scene.render.resolution_x, scene.render.resolution_y = 1920, 1080
        scene.render.resolution_percentage = 100
        scene.render.image_settings.file_format = "PNG"
        scene.render.film_transparent = False
        scene.render.filepath = str(out / "clean-clay.png")
        bpy.ops.render.render(write_still=True)
        layer.update()
        assert camera_state(cam) == cam_before
        assert original == {name: matrix(o) for name, o in entities.items()}
        assert all_scene_matrices == {o.name: matrix(o) for o in scene.objects}
        bpy.ops.wm.save_as_mainfile(filepath=str(out / "staging.blend"), copy=True)
        # Record projected marks from the real camera, not an occlusion test.
        legend = []
        for idx, obj in enumerate(roots, 1):
            point = obj.matrix_world.translation.copy()
            if obj.get("fvf_kind") == "actor":
                point += Vector((0, 0, .8 if obj.get("pose") != "sit" else .45))
            else:
                point += Vector((0, 0, .15))
            projection = world_to_camera_view(scene, cam, point)
            on_screen = obj.visible_get() and projection.z > 0 and 0 <= projection.x <= 1 and 0 <= projection.y <= 1
            legend.append({"number": idx, "name": obj.name, "kind": obj.get("fvf_kind"),
                           "world_point": list(point), "in_frustum": on_screen,
                           "pixel": [round(projection.x * 1920), round((1 - projection.y) * 1080)]})
        info["annotation_legend"] = legend
        # Top render includes camera and all visible editable roots, even far from town center.
        points = [cam.matrix_world.translation] + [o.matrix_world.translation for o in roots if o.visible_get()]
        min_x, max_x = min(v.x for v in points), max(v.x for v in points)
        min_y, max_y = min(v.y for v in points), max(v.y for v in points)
        cx, cy = (min_x + max_x) / 2, (min_y + max_y) / 2
        span = max(12., (max_x - min_x) + 8, ((max_y - min_y) + 8) * 1920 / 1080)
        top_data = bpy.data.cameras.new("temporary package top camera")
        top = bpy.data.objects.new("temporary package top camera", top_data)
        scene.collection.objects.link(top)
        top.location = (cx, cy, 300)
        top.rotation_euler = (0, 0, 0)
        top_data.type = "ORTHO"
        top_data.ortho_scale = span
        top_data.clip_end = 1500
        # Calculate actual horizontal frustum directions incl. lens and shift before switching.
        corners = cam.data.view_frame(scene=scene)
        forward = cam.matrix_world.to_quaternion() @ Vector((0, 0, -1))
        edges = []
        # Average top/bottom corners on each local x edge, then project direction onto XY.
        sorted_corners = sorted(corners, key=lambda q: q.x)
        for pair in (sorted_corners[:2], sorted_corners[2:]):
            v = cam.matrix_world.to_quaternion() @ ((pair[0] + pair[1]) * .5)
            v.z = 0
            edges.append(list(v.normalized()) if v.length else [0, 0, 0])
        info["camera_map"] = {"center": [cx, cy], "ortho_scale_m": span,
                              "camera_position": list(cam.matrix_world.translation),
                              "forward_world": list(forward), "horizontal_edge_directions_world": edges}
        try:
            scene.camera = top
            scene.render.filepath = str(out / "camera-map-base.png")
            bpy.ops.render.render(write_still=True)
        finally:
            scene.camera = cam
            bpy.data.objects.remove(top, do_unlink=True)
            bpy.data.cameras.remove(top_data)
        layer.update()
        assert camera_state(cam) == cam_before
        assert all_scene_matrices == {o.name: matrix(o) for o in scene.objects}
        info["set_context"]["staging_sha256"] = file_digest(out / "staging.blend")["sha256"]
        info["exact_camera_and_poses_preserved"] = True
        write_json(out / "scene.json", info)
        files = [file_digest(out / n) for n in ("clean-clay.png", "staging.blend", "camera-map-base.png", "scene.json")]
        write_json(out / "shot-manifest.json", {"schema_version": "1.0.0", "shot_id": shot_id,
                   "status": "candidate_awaiting_Elea_confirmation", "approval": False, "files": files})
    finally:
        scene.camera = cam
        (scene.render.engine, scene.render.resolution_x, scene.render.resolution_y,
         scene.render.resolution_percentage, scene.render.filepath,
         scene.render.image_settings.file_format, scene.render.film_transparent) = prior
    return out

