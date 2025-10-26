#!/usr/bin/env python3
# Blender 4.4 helper: round-trip STL -> PLY -> STL (silent on success)
import sys, os
from pathlib import Path
import bpy

# --- parse args after '--': <input_stl> <output_dir>
argv = sys.argv
try:
    i = argv.index("--") + 1
    stl_file, output_dir = argv[i], argv[i + 1]
except Exception:
    sys.exit(2)

stem = Path(stl_file).stem
ply_file = os.path.join(output_dir, f"{stem}_temp.ply")
final_stl_file = os.path.join(output_dir, f"{stem}_final.stl")

def clean_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    # Prefer 4.x orphans purge; fall back if context differs
    try:
        bpy.ops.outliner.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)
    except Exception:
        try:
            bpy.data.orphans_purge(do_recursive=True)
        except Exception:
            pass

def select_all_objects():
    for obj in bpy.data.objects:
        obj.select_set(True)
    if bpy.context.selected_objects:
        bpy.context.view_layer.objects.active = bpy.context.selected_objects[0]

try:
    # start clean
    clean_scene()

    # Import STL (Blender 4.4 operators)
    bpy.ops.wm.stl_import(filepath=stl_file)

    # Export to PLY (keep original operator/params)
    select_all_objects()
    bpy.ops.wm.ply_export(filepath=ply_file)

    # Clear and re-import PLY
    clean_scene()
    bpy.ops.wm.ply_import(filepath=ply_file)

    # Export final STL (keep original operator/params)
    select_all_objects()
    bpy.ops.wm.stl_export(filepath=final_stl_file)

except Exception:
    # Non-zero exit so the outer CLI can report failure
    sys.exit(1)