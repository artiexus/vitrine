"""Builds the sample model in parts/: a park bench with two seat styles and three armrest options.

Run headless with Blender 4.x or 5.x:
    blender -b --factory-startup --python tools/make_sample.py

Every part is exported from the same frame (metres, Z up in Blender, written as Y up), so the
viewer can lay them on top of each other at the origin. Material names are what the viewer
reads: they must match the names under "materials" in config.json.
"""
import math
import os

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = os.path.join(HERE, "..", "parts")

LENGTH = 1.80          # seat length
SEAT_Z = 0.45          # top of the seat
PAD_TOP = 0.06         # concrete pad
FRAME_X = 0.80         # side frames at +/- this


def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def mat(name):
    return bpy.data.materials.get(name) or bpy.data.materials.new(name)


def box(name, size, loc, material, rot=(0, 0, 0), bevel=0.004):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object
    o.name = name
    o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        m = o.modifiers.new("bevel", "BEVEL")
        m.width, m.segments = bevel, 2
    o.data.materials.append(mat(material))
    return o


def export(key):
    os.makedirs(PARTS, exist_ok=True)
    path = os.path.join(PARTS, key + ".fbx")
    bpy.ops.export_scene.fbx(filepath=path, use_selection=False, object_types={"MESH", "EMPTY"},
                             apply_scale_options="FBX_SCALE_ALL", axis_forward="-Z", axis_up="Y",
                             bake_space_transform=True, use_mesh_modifiers=True, mesh_smooth_type="OFF",
                             add_leaf_bones=False, bake_anim=False)
    print("wrote", path, os.path.getsize(path))


def pad():
    clear()
    box("Pad", (2.4, 1.2, PAD_TOP), (0, 0.02, PAD_TOP / 2), "Concrete", bevel=0.01)
    export("pad")


def frame():
    clear()
    for s in (-1, 1):
        x = s * FRAME_X
        box(f"FrontLeg_{s}", (0.05, 0.05, SEAT_Z - 0.04 - PAD_TOP), (x, -0.20, (SEAT_Z - 0.04 + PAD_TOP) / 2), "Steel_Black")
        box(f"BackLeg_{s}", (0.05, 0.05, 0.86 - PAD_TOP), (x, 0.22, (0.86 + PAD_TOP) / 2), "Steel_Black",
            rot=(math.radians(-6), 0, 0))
        box(f"SeatRail_{s}", (0.05, 0.50, 0.04), (x, 0.0, SEAT_Z - 0.06), "Steel_Black")
        box(f"Foot_{s}", (0.10, 0.52, 0.012), (x, 0.01, PAD_TOP + 0.006), "Steel_Black", bevel=0.002)
    export("frame")


def seat_slats():
    clear()
    for i in range(5):
        y = -0.22 + i * 0.095
        box(f"SeatSlat_{i}", (LENGTH, 0.07, 0.035), (0, y, SEAT_Z - 0.0175), "Wood_Teak")
    for i, z in enumerate((0.56, 0.67, 0.78)):
        y = 0.27 + (z - 0.56) * math.tan(math.radians(6))
        box(f"BackSlat_{i}", (LENGTH, 0.035, 0.08), (0, y, z), "Wood_Teak", rot=(math.radians(-6), 0, 0))
    export("seat_slats")


def seat_solid():
    clear()
    box("SeatPlate", (LENGTH, 0.48, 0.012), (0, -0.03, SEAT_Z - 0.006), "Steel_Green", bevel=0.003)
    box("BackPlate", (LENGTH, 0.012, 0.34), (0, 0.285, 0.67), "Steel_Green", rot=(math.radians(-6), 0, 0), bevel=0.003)
    export("seat_solid")


def armrest(tag, x):
    box(f"ArmPost_{tag}", (0.04, 0.04, 0.22), (x, -0.16, SEAT_Z + 0.11), "Steel_Black")
    box(f"ArmTop_{tag}", (0.06, 0.42, 0.03), (x, 0.03, SEAT_Z + 0.235), "Wood_Teak")


def arms_ends():
    clear()
    armrest("L", -FRAME_X - 0.03)
    armrest("R", FRAME_X + 0.03)
    export("arms_ends")


def arms_centre():
    clear()
    armrest("C", 0.0)
    export("arms_centre")


for build in (pad, frame, seat_slats, seat_solid, arms_ends, arms_centre):
    build()
