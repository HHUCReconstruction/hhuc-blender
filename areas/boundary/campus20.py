import bpy, sys, json, hashlib, os
from pathlib import Path
from mathutils import Matrix, Vector
from math import *
import numpy as np

D = Path(__file__).resolve().parent
proof = D / "proof"
bpy.context.preferences.filepaths.temporary_directory = str(D / "temp")
bpy.context.preferences.filepaths.save_version = 0
mode = sys.argv[sys.argv.index("--") + 1]
orig = previous_blend
dest = D / "HHUC.blend"
bpy.ops.wm.open_mainfile(filepath=str(orig if mode == "make" else dest), load_ui=True)
s = bpy.context.scene


def put(name, info):
    (proof / (name + ".json")).write_text(json.dumps(info, ensure_ascii=False, indent=2), "utf8")


def zone_id(ob):
    return ob.users_collection[0].name.split(" |")[0] if ob.users_collection else ""


def pose(x, y, z=0, a=0):
    return Matrix.Translation((x, y, z)) @ Matrix.Rotation(a, 4, "Z")


G = pose(0, 13.78, 0, -0.123)
P = G.inverted() @ pose(89.5, -71.3, 0, atan2(0.844, 0.536))
W = P @ pose(-63, 159, 0, -pi / 2)
inv = W.inverted()


def finger(exclude=()):
    rows = []
    for o in s.objects:
        if o.name in exclude:
            continue
        rows.append(
            (
                o.name,
                o.type,
                o.data.name if o.data else "",
                len(o.data.vertices) if o.type == "MESH" else -1,
                tuple(round(float(v), 4) for row in o.matrix_basis for v in row),
                o.parent.name if o.parent else "",
                o.hide_render,
                o.hide_viewport,
                zone_id(o),
            )
        )
    return hashlib.sha256(json.dumps(sorted(rows), ensure_ascii=False).encode()).hexdigest()


def targets():
    return [
        o
        for o in s.objects
        if o.name.startswith(
            (
                "远景体量 · ",
                "南界外 · 住宅远景轮廓",
                "南界外 · 训练坡道后方住宅参照",
                "南界外 · 街区远景轮廓",
            )
        )
    ]


def packed():
    return dict(
        images=sum(i.source == "FILE" for i in bpy.data.images),
        external_images=[i.name for i in bpy.data.images if i.source == "FILE" and not i.packed_file],
        external_fonts=[
            f.name
            for f in bpy.data.fonts
            if f.filepath and f.filepath != "<builtin>" and not f.packed_file
        ],
        libraries=[l.name for l in bpy.data.libraries],
    )


def geometry(o):
    xf = inv @ o.matrix_world
    me = o.data
    arr = np.empty((len(me.vertices), 3), np.float32)
    me.vertices.foreach_get("co", arr.ravel())
    return arr @ np.asarray(xf)[:3, :3].T + np.asarray(xf)[:3, 3]


def expected_size(changes):
    return (
        changes["original_count"]
        - len(changes["removed"])
        + len(changes["roads"])
        + len(changes.get("perimeter", []))
        + len(changes.get("city", []))
    )


run_part("route")
route = campus_route()
lengths = check_route(route)

# Four trunks intersected existing south walls. Two street trees obstructed
# the newly identified north driveway. Retain their
# species, scale and side of the wall. Offsets are in campus coordinates.
root_offsets = {
    "工训 · 林带树冠.231": (274.895, -79.57, 0, .84),
    "为学 · tree_small.196": (21.763, -66.661, 0, -.54),
    "为学 · tree_small.199": (-87.098, -66.551, 0, -.51),
    "为学 · tree_small.069": (-94.928, -66.318, 0, -.75),
    "北区 · 行道树.518": (308.143, 248.537, 5.66, 1.58),
    "北区 · 行道树.357": (308.421, 252.242, -5.98, 3.04),
}


def check_roots(moved):
    for name, (x, y, dx, dy) in root_offsets.items():
        tree = s.objects[name]
        assert tree.parent is None
        pos = inv @ tree.location
        assert dist((pos.x, pos.y), (x + dx * moved, y + dy * moved)) < .012, name


def build_perimeter():
    check_roots(False)
    for name, (_, _, dx, dy) in root_offsets.items():
        s.objects[name].location += W.to_3x3() @ Vector((dx, dy, 0))
    check_roots(True)
    run_part("perimeter")
    bpy.context.view_layer.update()
    return built


def check_perimeter(names):
    check_roots(True)
    assert {o.name for o in s.objects if zone_id(o) in {"236", "237", "238"}} == set(names)
    assert len(names) == len(set(names)) == 36
    labels = {s.objects[n].get("校界分段") for n in names}
    assert {r["label"] for r in route if r["bays"]} <= labels
    for name in names:
        ob = s.objects[name]
        assert not ob.hide_render and ob.data.uv_layers.active and all(ob.data.materials)
        assert len(ob.data.polygons) and np.isfinite(geometry(ob)).all()
    return dict(lengths=lengths, route=route, roots=root_offsets,
                bays=sum(s.objects[n].get("分跨数", 0) for n in names),
                pickets=sum(s.objects[n].get("竖杆数", 0) for n in names))


if mode == "make":
    old = targets()
    assert len(old) == 27 and all(
        o.type == "MESH" and len(o.users_collection) == 1 and not o.children for o in old
    )
    assert [sum(zone_id(o) == g for o in old) for g in ["90", "102", "148"]] == [2, 21, 4]
    extents = json.loads((D / "bounds.json").read_text("utf8"))
    manifest = dict(
        source=orig.name,
        original_count=len(s.objects),
        untouched=finger({o.name for o in old} | set(root_offsets)),
        images=packed(),
        removed=[],
        roads=[],
    )
    for o in old:
        n = o.name
        g = zone_id(o)
        me = o.data
        v = geometry(o)
        limits = np.r_[v.min(0), v.max(0)]
        assert np.max(np.abs(limits - np.asarray(extents[n]))) < 0.025, (n, limits, extents[n])
        xmin, ymin, zmin, xmax, ymax, zmax = limits
        assert (g == "102" and (xmax < -259 or ymin > 295)) or (g in ["90", "148"] and ymax < -70), n
        cnt = 7 if g == "90" else 4 if n == "南界外 · 街区远景轮廓" else 1
        manifest["removed"].append(dict(name=n, group=g, bounds=extents[n], building_count=cnt))
        if g == "90":
            # V9 far9() emitted one asphalt box immediately before each seven-building row.
            faces = [p for p in me.polygons if me.materials[p.material_index].name == "路面 | 沥青"]
            ids = sorted(set(i for p in faces for i in p.vertices))
            print("Southern road:", n, len(faces), len(ids), v[ids].min(0), v[ids].max(0), flush=True)
            assert (
                len(ids) == 8
                and len(faces) == 6
                and np.allclose(np.ptp(v[ids], axis=0), [243, 10, 0.081], atol=0.003)
            )
            title = "南界 · " + ("卓越楼" if xmin > 0 else "文体馆") + "外侧沥青路面"
            road = bpy.data.meshes.new(title)
            road.from_pydata(
                [me.vertices[i].co.copy() for i in ids],
                [],
                [[ids.index(j) for j in p.vertices] for p in faces],
            )
            road.materials.append(me.materials[faces[0].material_index])
            road.update()
            new = bpy.data.objects.new(title, road)
            o.users_collection[0].objects.link(new)
            new.matrix_world = o.matrix_world.copy()
            assert np.allclose(geometry(new), v[ids], atol=0.0001)
            manifest["roads"].append(dict(name=title, positions=v[ids].round(4).tolist()))
        bpy.data.objects.remove(o, do_unlink=True)
        if me.users == 0:
            bpy.data.meshes.remove(me)
    for num, txt in [
        ("90", "南侧校界 · 沥青路面与林带"),
        ("102", "北侧与西侧 · 道路、球场与行道树"),
        ("148", "工训场地外 · 南侧林带与照明"),
    ]:
        co = next(c for c in bpy.data.collections if c.name.startswith(num + " | "))
        co.name = num + " | " + txt
    assert not targets() and len(s.objects) == expected_size(manifest) and len(manifest["roads"]) == 2
    assert manifest["untouched"] == finger({r["name"] for r in manifest["roads"]} | set(root_offsets))
    manifest["buildings"] = sum(r["building_count"] for r in manifest["removed"])
    manifest["perimeter"] = build_perimeter()
    put("perimeter", check_perimeter(manifest["perimeter"]))
    run_part("city")
    manifest["city"] = build_city(D / "city_plan.json", W)
    put("changes", manifest)
    s.name = "河海大学常州校区（新北）"
    for block in list(bpy.data.texts):
        bpy.data.texts.remove(block)
    note = bpy.data.texts.new("00 阅读 | 校园模型")
    note.write("""河海大学常州校区（新北）

本文件内含图书馆 24 幅摄影展板，拍摄者与公开范围待本人确认。
确认来源并遮挡所有入镜同学（包括远景和背影）前，请暂缓分发本模型、展板及含展板的画面。

校外街区依据 2023 年地图及航拍概建，高度为估计值。\n© OpenStreetMap contributors · https://www.openstreetmap.org/copyright · ODbL 1.0
""")
    note.cursor_set(0, character=0)
    # Open directly on the campus in an editable, free 3D view.
    from mathutils import Euler

    for screen in bpy.data.screens:
        for panel in screen.areas:
            if panel.type == "VIEW_3D":
                sp = panel.spaces.active
                sp.clip_start, sp.clip_end = 0.08, 3500
                sp.shading.type = "SOLID"
                sp.shading.color_type = "MATERIAL"
                sp.overlay.show_extras = False
                sp.overlay.show_floor = False
                view = sp.region_3d
                view.view_perspective = "ORTHO"
                view.view_location = W @ Vector((92, 112, 4))
                view.view_rotation = (
                    W.to_quaternion() @ Euler((radians(33), 0, radians(-16))).to_quaternion()
                )
                view.view_distance = 735
    s.view_settings.look = "AgX - Base Contrast"
    s.cycles.samples = 48
    s.cycles.diffuse_bounces = 4
    s.cycles.max_bounces = 7
    s.cycles.transparent_max_bounces = 16
    # Both the image and each embedded file retain a path in a saved blend.
    # A shorter RNA string leaves the previous bytes after the new terminator.
    def replace_path(owner, field, value):
        capacity = owner.bl_rna.properties[field].length_max
        padding = b" " if isinstance(value, bytes) else " "
        setattr(owner, field, padding * (capacity - 1))
        setattr(owner, field, value)

    def local_name(path):
        return "//" + bpy.path.basename(path.replace("\\", "/"))

    for image in bpy.data.images:
        if image.packed_file:
            # Packing a procedurally generated bitmap can leave both paths empty.
            name = image.filepath_raw or image.name
            if not image.filepath_raw and not name.lower().endswith(".png"):
                name += ".png"
            replace_path(image, "filepath_raw", local_name(name))
            for part in image.packed_files:
                replace_path(part, "filepath", local_name(part.filepath or name))
    for font in bpy.data.fonts:
        if font.packed_file:
            replace_path(font, "filepath", local_name(font.filepath))
    # Appending vegetation also records the source .blend on each local data-block.
    for block in bpy.data.user_map():
        ref = block.library_weak_reference
        if ref and ref.filepath:
            replace_path(ref, "filepath", local_name(ref.filepath))
    for screen in bpy.data.screens:
        for area in screen.areas:
            for space in area.spaces:
                if space.type == "FILE_BROWSER" and space.params:
                    replace_path(space.params, "directory", b"//")
    bpy.ops.wm.save_as_mainfile(filepath=str(dest), compress=True, relative_remap=False)
    print("Saved", dest, dest.stat().st_size, len(s.objects), manifest["buildings"], flush=True)
if mode == "check":
    m = json.loads((proof / "changes.json").read_text("utf8"))
    roads = {r["name"] for r in m["roads"]}
    report = dict(
        file=dest.name,
        bytes=dest.stat().st_size,
        objects=len(s.objects),
        untouched=finger(roads | set(m["perimeter"]) | set(m["city"]) | set(root_offsets)),
        removed_remaining=[o.name for o in targets()],
        **packed(),
    )
    check_perimeter(m["perimeter"])
    put("verified", report)
    print(report, flush=True)
    assert (
        len(s.objects) == expected_size(m)
        and not targets()
        and not any(o["name"] in bpy.data.objects for o in m["removed"])
    )
    assert report["untouched"] == m["untouched"], (m["untouched"], report["untouched"])
    assert not any(report[k] for k in ["external_fonts", "external_images", "libraries"])
    for rd in m["roads"]:
        obj = s.objects[rd["name"]]
        assert (
            np.allclose(geometry(obj), np.array(rd["positions"]), atol=0.0002)
            and len(obj.data.polygons) == 6
            and obj.data.materials[0].name == "路面 | 沥青"
        )
    print("CAMPUS VERIFIED", flush=True)
