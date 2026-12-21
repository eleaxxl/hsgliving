"""Finalize a verified ART-03D preview without altering the clean render or blend.

Requires existing Pillow; use the project's existing Python environment.
Technical-only output is deliberately NOT an approved package.
"""
import argparse
import datetime
import hashlib
import json
import math
import shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

DEFAULT_FONT = Path("/Users/elealai/Library/Fonts/NotoSansCJKtc-Regular.otf")


def digest(path):
    md5, sha = hashlib.md5(), hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            md5.update(block)
            sha.update(block)
    return {"name": path.name, "bytes": path.stat().st_size,
            "md5": md5.hexdigest(), "sha256": sha.hexdigest()}


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def verify_local(folder):
    manifest = json.loads((folder / "shot-manifest.json").read_text())
    files = manifest["files"]
    if len({row["name"] for row in files}) != len(files):
        raise ValueError("Duplicate manifest filenames")
    for row in files:
        file = folder / row["name"]
        if file.resolve().parent != folder.resolve() or not file.is_file():
            raise ValueError(f"Invalid manifest file: {row['name']}")
        if digest(file) != row:
            raise ValueError(f"Hash or length mismatch: {file.name}")
    return manifest


def verify_cloud_receipt(folder):
    """Offline comparison only. Actual Drive parent/ID/metadata readback is external."""
    manifest = verify_local(folder)
    receipt = json.loads((folder / "cloud-receipt.json").read_text())
    if receipt["schema_version"] != "1.0.0" or receipt["shot_id"] != manifest["shot_id"] or receipt["verified"] is not True:
        raise ValueError("Receipt metadata mismatch")
    if not receipt["folder_url"].startswith("https://drive.google.com/drive/folders/"):
        raise ValueError("Invalid folder link")
    rows = {r["name"]: r for r in receipt["files"]}
    if set(rows) != {r["name"] for r in manifest["files"]}:
        raise ValueError("Receipt file list differs from manifest")
    for item in manifest["files"]:
        row = rows[item["name"]]
        if any(row[k] != item[k] for k in ("name", "bytes", "md5", "sha256")) or not row.get("id") or not row.get("url"):
            raise ValueError(f"Receipt mismatch: {row['name']}")
    return receipt


def annotate(folder, info, font_path):
    font = lambda size: ImageFont.truetype(str(font_path), size)
    clean = Image.open(folder / "clean-clay.png").convert("RGB")
    if clean.size != (1920, 1080):
        raise ValueError("Expected 1920x1080 clean source")
    marks = [m for m in info["annotation_legend"] if m["in_frustum"]]
    # Projection annotation only; not a visibility/occlusion guarantee.
    ref = Image.new("RGB", (1920, 1170 + math.ceil(len(marks) / 2) * 40), "#f2f0e9")
    ref.paste(clean, (0, 0))
    draw = ImageDraw.Draw(ref)
    for m in marks:
        x, y = m["pixel"]
        draw.ellipse((x - 16, y - 16, x + 16, y + 16), fill="#eac47f", outline="#4a3930", width=2)
        draw.text((x, y), str(m["number"]), font=font(20), fill="#242424", anchor="mm")
    draw.text((20, 1095), "投影標註｜畫外或遮擋的角色不得自行搬入畫面", font=font(28), fill="#353535")
    for i, m in enumerate(marks):
        draw.text((20 + (i % 2) * 960, 1152 + (i // 2) * 40),
                  f"{m['number']}  {m['name']}", font=font(20), fill="#353535")
    ref.save(folder / "composition-reference.png")
    # V6 uses movable reader; the mask is an optional inspection position only.
    ui = clean.convert("RGBA")
    over = Image.new("RGBA", ui.size)
    d = ImageDraw.Draw(over)
    d.rectangle((1229, 0, 1919, 1079), fill=(20, 28, 35, 170))
    d.line((1229, 0, 1229, 1079), fill=(224, 188, 111, 255), width=3)
    d.text((1245, 30), "閱讀框位置示意（可移動／收合）", font=font(23), fill="#f0d8aa")
    Image.alpha_composite(ui, over).convert("RGB").save(folder / "ui-preview.png")
    # Overlay real camera position and direction on an actual geometry top render.
    cfg = info["camera_map"]
    base = Image.open(folder / "camera-map-base.png").convert("RGBA")
    if base.size != (1920, 1080):
        raise ValueError("Invalid top render size")
    cx, cy = cfg["center"]
    span = cfg["ortho_scale_m"]
    vspan = span * 1080 / 1920
    def project(x, y):
        return (1920 * (.5 + (x - cx) / span), 1080 * (.5 - (y - cy) / vspan))
    x, y, z = cfg["camera_position"]
    at = project(x, y)
    distance = min(17, span * .40)
    overlay = Image.new("RGBA", base.size)
    d = ImageDraw.Draw(overlay)
    rays = [project(x + v[0] * distance, y + v[1] * distance)
            for v in cfg["horizontal_edge_directions_world"]]
    if len(rays) == 2:
        d.polygon([at] + rays, fill=(226, 126, 43, 60), outline=(170, 75, 35, 255), width=3)
    vx, vy = cfg["forward_world"][:2]
    length = math.hypot(vx, vy)
    if length > 1e-6:
        d.line((at, project(x + vx / length * distance, y + vy / length * distance)),
               fill=(170, 40, 30, 255), width=4)
    d.ellipse((at[0]-8, at[1]-8, at[0]+8, at[1]+8), fill=(170, 40, 30, 255))
    d.text((at[0]+10, at[1]-24), "CAM", font=font(25), fill=(170, 40, 30, 255))
    for e in info["set_entities"]:
        if e["kind"] == "actor" and e["visible"]:
            p = project(e["matrix_world"][0][3], e["matrix_world"][1][3])
            d.ellipse((p[0]-5, p[1]-5, p[0]+5, p[1]+5), fill=(24, 85, 140, 255))
    map_img = Image.new("RGB", (1920, 1160), "#f2f0e9")
    map_img.paste(Image.alpha_composite(base, overlay).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(map_img)
    d.text((20, 1102), f"北上東右｜實際相機 ({x:.2f}, {y:.2f}, {z:.2f}) m｜{info['camera']['lens_mm']:.2f} mm", font=font(24), fill="#353535")
    map_img.save(folder / "camera-map.png")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--preview", required=True, type=Path)
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--font", type=Path, default=DEFAULT_FONT)
    p.add_argument("--technical-only", action="store_true")
    p.add_argument("--approval-text")
    p.add_argument("--approved-preview-sha256")
    args = p.parse_args()
    source = args.preview.resolve()
    out = args.out.resolve()
    manifest = verify_local(source)
    clean = digest(source / "clean-clay.png")
    if not args.technical_only:
        if not args.approval_text or args.approved_preview_sha256 != clean["sha256"]:
            raise ValueError("Approved package requires Elea's actual approval text and shown preview SHA256")
        if manifest.get("status") != "candidate_awaiting_Elea_confirmation":
            raise ValueError("Expected a captured candidate")
    if out.exists():
        raise ValueError("Output folder already exists; increment version")
    if not args.font.is_file():
        raise ValueError("Specify an existing Traditional Chinese font; do not install one automatically")
    out.mkdir(parents=True)
    for row in manifest["files"]:
        shutil.copy2(source / row["name"], out / row["name"])
        assert digest(out / row["name"]) == row
    info = json.loads((out / "scene.json").read_text())
    annotate(out, info, args.font)
    status = "technical_check_only" if args.technical_only else "composition_approved_for_illustration"
    approval = {"schema_version": "1.0.0", "shot_id": manifest["shot_id"],
                "director": "Elea", "director_comment_verbatim": None if args.technical_only else args.approval_text,
                "approved_preview_sha256": None if args.technical_only else clean["sha256"],
                "final_composition_approved": not args.technical_only, "final_illustration_approved": False,
                "recorded_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                "status": status}
    write_json(out / "director-approval.json", approval)
    if not args.technical_only:
        shutil.copy2(out / "clean-clay.png", out / "director-approved-preview.png")
        assert digest(out / "director-approved-preview.png")["sha256"] == clean["sha256"]
    info["status"] = status
    info["director_approval"] = approval
    info["cloud"] = {"status": "not_uploaded"}
    write_json(out / "scene.json", info)
    story = json.dumps(info.get("story"), ensure_ascii=False, indent=2)
    refs = json.dumps(info.get("references"), ensure_ascii=False, indent=2)
    (out / "README.md").write_text(
        "# 霧谷紀事｜取景資料包\n\n" +
        f"場景：{info['set_context']['scene_name']}\n\n狀態：{status}\n\n"
        "乾淨底圖及 staging 是原取景保存。投影標註不保證遮擋／入鏡。閱讀框示意獨立，正式插畫保持原構圖。\n\n"
        "## 正文與道具時序\n\n" + story + "\n\n## 核准風格與人物來源\n\n" + refs +
        "\n\n雲端狀態：尚未上傳；須以 Drive 實際回讀檔名、大小、MD5、SHA256及父目錄確認。\n"
    )
    files = [digest(file) for file in sorted(out.iterdir()) if file.is_file()]
    write_json(out / "shot-manifest.json", {"schema_version": "1.0.0",
               "shot_id": manifest["shot_id"], "status": status, "approval": not args.technical_only,
               "files": files})
    verify_local(out)
    print(f"{status} | {out} | files verified: {len(files)}")


if __name__ == "__main__":
    main()

