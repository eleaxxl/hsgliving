"""Antigravity-only S02B repair entry point. Run in the active real GUI after selecting
the existing 霧谷取景台 workspace. Never run on a source model or diagnostic copy.
This creates a new version; it does not approve a composition or complete GUI acceptance.
"""
from pathlib import Path
import json
import sys
import bpy

HANDOFF = Path("/Users/elealai/Documents/Codex/2026-12-14/files-mentioned-by-the-user-fog/ART-03D/antigravity-handoff-20261221")
if str(HANDOFF) not in sys.path:
    sys.path.insert(0, str(HANDOFF))
import director_helpers as dh


def main():
    scene = bpy.context.scene
    original = Path(bpy.data.filepath).resolve()
    if original.parent.name != "S02B" or not original.name.startswith("S02B-director-town-v002-v") or not scene.name.startswith("S02B｜"):
        raise RuntimeError("Open the actual S02B director workfile, not a source or test copy")
    if bpy.context.window.workspace.name != "霧谷取景台":
        raise RuntimeError("Switch to existing 霧谷取景台 workspace first; then run this file")
    layer = bpy.context.view_layer
    layer.update()
    camera_before = dh.camera_state(scene.camera)
    matrices = {o.name: dh.matrix(o) for o in scene.objects}
    source_file_digest = dh.file_digest(original)
    selected_collections = [c for c in scene.collection.children if any(t in c.name for t in
                            ("主要人物", "傳水隊", "可獨立調整", "替代裂桶"))]
    roots = dh.edit_roots(scene, selected_collections)
    guard = scene.objects.get("人物01｜守衛・S02B")
    mayor = scene.objects.get("人物02｜鎮長・S02B")
    expected = [guard, mayor]
    if any(obj is None or obj not in roots or not obj.visible_get() for obj in expected):
        raise RuntimeError("Missing expected scene-local visible S02B primary actors")
    version = 3
    while (original.parent / f"S02B-director-town-v002-v{version:03d}.blend").exists() or (original.parent / f"S02B-before-control-fix-live-v{version:03d}.blend").exists():
        version += 1
    pre = original.parent / f"S02B-before-control-fix-live-v{version:03d}.blend"
    new = original.parent / f"S02B-director-town-v002-v{version:03d}.blend"
    # Backup Elea's exact unsaved state first; save COPY without changing active source file.
    bpy.ops.wm.save_as_mainfile(filepath=str(pre), copy=True)
    result = dh.configure_controls(scene, roots, selected=guard)
    layer.update()
    assert dh.camera_state(scene.camera) == camera_before
    assert matrices == {o.name: dh.matrix(o) for o in scene.objects}
    assert dh.file_digest(original) == source_file_digest
    bpy.ops.wm.save_as_mainfile(filepath=str(new))
    report = {"status": "controls_configured_pending_actual_GUI_acceptance",
              "original": str(original), "original_digest": source_file_digest,
              "live_backup": str(pre), "live_backup_digest": dh.file_digest(pre),
              "new_workfile": str(new), "new_workfile_digest": dh.file_digest(new),
              "camera_preserved": True, "all_scene_world_matrices_preserved": True,
              "controls": result,
              "pending": ["Physical GUI click foot control / G / R Z for guard, mayor and keeper",
                          "Actual GUI proxy dropdown position X/Y and yaw for each, restore",
                          "Realtime preview and attached key/bucket follow; verify ground height",
                          "Save, reopen and verify active workspace, extras, selected root; leave for Elea"]}
    report_path = original.parent / f"S02B-control-repair-v{version:03d}.json"
    dh.write_json(report_path, report)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

