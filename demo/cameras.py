"""Build the tour in an existing Blender scene without touching its model objects."""

import json
from math import atan2, pi, radians, tan
from pathlib import Path

import bpy
import numpy as np
from mathutils import Matrix

from motion import travel
from optics import limits, trajectory

HERE = Path(__file__).resolve().parent


def pose(x, y, angle):
    return Matrix.Translation((x, y, 0)) @ Matrix.Rotation(angle, 4, "Z")


# Fixed campus datum, independent of the model's build environment.
WORLD = (
    pose(0, 13.78, -0.123).inverted() @ pose(89.5, -71.3, atan2(0.844, 0.536)) @ pose(-63, 159, -pi / 2)
)


def configure(scene):
    scene.name = "河海大学常州校区（新北） · 校园漫游"
    scene.render.engine = "CYCLES"
    scene.render.resolution_x, scene.render.resolution_y = 2560, 1440
    scene.render.resolution_percentage = 100
    scene.render.fps, scene.render.fps_base = 24, 1
    scene.render.use_motion_blur = False
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = "//frames/HHUC_"
    scene.render.use_overwrite = False
    scene.render.use_persistent_data = True
    scene.cycles.samples = 48
    scene.cycles.use_denoising = True
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.085
    scene.cycles.adaptive_min_samples = 6
    scene.cycles.max_bounces = 6
    scene.cycles.diffuse_bounces = 2
    scene.cycles.glossy_bounces = 2
    scene.cycles.transparent_max_bounces = 12
    scene.cycles.sample_clamp_direct = 12
    scene.cycles.sample_clamp_indirect = 1.65
    scene.cycles.blur_glossy = 1.0
    scene.sync_mode = "FRAME_DROP"
    scene.use_preview_range = False


def animate(scene, collection, shot, index, first):
    length = shot["n"]
    name = f"{index:02} · {shot['name']}"
    cam = bpy.data.objects.new(name, bpy.data.cameras.new(name))
    collection.objects.link(cam)
    scene.timeline_markers.new(name, frame=first).camera = cam
    cam.rotation_mode = "QUATERNION"
    cam.data.sensor_fit = "HORIZONTAL"
    cam.data.sensor_width = 36
    cam.data.clip_start, cam.data.clip_end = 0.075, 2400
    cam["起始帧"], cam["结束帧"] = first, first + length - 1
    gain = None if shot["travel"] else limits(shot)
    last = None
    for offset in range(length):
        frame = first + offset
        u = offset / (length - 1)
        if shot["travel"]:
            local, fov, shift, exposure = travel(shot, u)
        else:
            array, fov, shift, exposure, _ = trajectory(shot, u, gain)
            local = Matrix(array.tolist())
        world = WORLD @ local
        rotation = world.to_quaternion()
        if last is not None:
            rotation.make_compatible(last)
        last = rotation.copy()
        cam.location = world.translation
        cam.rotation_quaternion = rotation
        cam.data.lens = 18 / tan(radians(fov / 2))
        cam.data.shift_y = shift
        for prop in ("location", "rotation_quaternion"):
            cam.keyframe_insert(data_path=prop, frame=frame)
        for prop in ("lens", "shift_y"):
            cam.data.keyframe_insert(data_path=prop, frame=frame)
        if offset in (0, length - 1):
            scene.view_settings.exposure = exposure
            scene.view_settings.keyframe_insert(data_path="exposure", frame=frame)
    return first + length


def create(scene):
    if scene.camera or scene.timeline_markers or any(obj.type == "CAMERA" for obj in scene.objects):
        raise ValueError("Expected a static campus. Please select the modeling output HHUC.blend.")
    shots = json.loads((HERE / "sequence.json").read_text("utf8"))
    configure(scene)
    collection = bpy.data.collections.new("校园漫游 · 演示相机")
    scene.collection.children.link(collection)
    scene.frame_start = 1
    scene.frame_end = sum(r["n"] for r in shots)
    first = 1
    for i, shot in enumerate(shots, 1):
        first = animate(scene, collection, shot, i, first)
    scene.frame_set(1)
    scene.camera = min(scene.timeline_markers, key=lambda m: m.frame).camera
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                space = area.spaces.active
                space.camera = scene.camera
                space.use_local_camera = False
                space.region_3d.view_perspective = "CAMERA"
                space.region_3d.view_camera_zoom = 1
                space.overlay.show_overlays = False
    print(f"Tour: {len(shots)} shots, {scene.frame_end} frames", flush=True)


def verify(scene):
    reference = json.loads((HERE / "reference.json").read_text("utf8"))
    if scene.frame_end != reference[-1][0] or len(scene.timeline_markers) * 3 != len(reference):
        raise RuntimeError("Tour length differs from the reference")
    for frame, name, pose_matrix, lens, shift, exposure in reference:
        scene.frame_set(frame)
        cam = scene.camera
        if cam.name != name or np.max(np.abs(np.array(cam.matrix_world) - pose_matrix)) > 0.0005:
            raise RuntimeError(f"Camera mismatch at frame {frame} ({name})")
        if (
            max(
                abs(cam.data.lens - lens),
                abs(cam.data.shift_y - shift),
                abs(scene.view_settings.exposure - exposure),
            )
            > 0.001
        ):
            raise RuntimeError(f"Optics or exposure mismatch at frame {frame}")
    scene.frame_set(1)
    print(f"Verified {len(reference)} reference samples", flush=True)
