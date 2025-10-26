#!/usr/bin/env python3
# Blender 3.6 helper: round-trip STL -> PLY -> STL (silent on success)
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
    # delete all objects
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    # purge orphan datablocks (Blender 3.x supports this operator)
    try:
        bpy.ops.outliner.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)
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

    # Import STL
    bpy.ops.import_mesh.stl(filepath=stl_file)

    # Export to PLY (keep your params)
    select_all_objects()
    bpy.ops.export_mesh.ply(filepath=ply_file)

    # Clear and re-import PLY
    clean_scene()
    bpy.ops.import_mesh.ply(filepath=ply_file)

    # Export final STL (keep your params)
    select_all_objects()
    bpy.ops.export_mesh.stl(filepath=final_stl_file, use_selection=True)

except Exception:
    # Non-zero exit so the outer CLI can report failure
    sys.exit(1)