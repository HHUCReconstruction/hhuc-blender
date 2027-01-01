"""Compile an offline OSM way/geometry response into the optional city scenery.
© OpenStreetMap contributors, ODbL 1.0. See areas/boundary/city.md.
Run with Python 3.11+, NumPy and Shapely 2.1+. No network access at build time.
"""

import json
import sys
from pathlib import Path

import numpy as np
import shapely as sh
from shapely import LineString, Point, Polygon, box


def pts(r):
    return (
        np.array([(p["lon"], p["lat"]) for p in r["geometry"]]) - [119.976, 31.82]
    ) * [
        94680.0,
        110885.0,
    ]


def uv(xy):
    x, y = xy.T
    return np.column_stack((x * 0.987 - y * 0.161, x * 0.161 + y * 0.987))


def toxy(raw):
    u, v = uv(raw).T
    return np.c_[
        u * 0.9 + 107 + np.minimum(0, u + 412) * 0.10 + np.maximum(0, u - 400) * 0.1,
        v * 0.91 + 34 + np.minimum(0, v + 260) * 0.09 + np.maximum(0, v - 280) * 0.09,
    ]


def aligned(x, y):
    # Snap divided roads to the surveyed gate approaches in the model.
    if -286 < x < -252 and -130 < y < 285:
        x = -269.80 if x < -267 else -259.80
    if 441 < x < 485 and -105 < y < 284:
        x = 459.27 if x < 464 else 472.56
    if -330 < x < 486 and 257 < y < 285:
        y = 265.93 if y < 272 else 277.45
    return (x, y)


def candidate(r, area, campus):
    widths = {
        "primary": 10.6,
        "secondary": 10.3,
        "tertiary": 7.9,
        "service": 4,
        "residential": 6,
        "trunk": 12,
    }
    xy = toxy(pts(r))
    t = r["tags"]
    h = t["highway"]
    if h not in widths and not h.endswith("_link"):
        return
    if t.get("name") in ("学海路", "求是路", "书山路", "若水路"):
        return
    major = h in ["primary", "secondary", "tertiary", "trunk"]
    w = widths.get(h, 6)
    if major:
        xy = [aligned(x, y) for x, y in xy]
        if t.get("name") == "大渡河路":
            w = 9
        if t.get("name") == "惠山路" and np.mean(xy, axis=0)[1] > 285:
            w = 12
    line = LineString(xy).intersection(area).difference(campus)
    if line.length > 1:
        return (line, w, major)


def union(a):
    return sh.union_all(a, grid_size=0.01)


def clean(p):
    return sh.set_precision(p, 0.01).simplify(0.065)


def ring(p):
    return np.around(
        sh.get_coordinates(sh.orient_polygons(p).exterior)[:-1], 3
    ).tolist()


def height(x, y, p, t):
    if t.get("height"):
        return float(t["height"])
    # Indicative rooflines by block. Unknown storeys are not field measurements.
    if y > 280:
        if -255 < x < -155 and y < 390:
            return 11
        if 480 < x < 580 or 520 < x < 880 and y > 465:
            return 39 if p.area > 520 else 12
        return 18 if p.area > 375 else 10
    if x > 479 and y > -320:
        return 9 if p.area < 480 else (18 if y < 185 else 25)
    if -124 < y < -70 and -255 < x < 452:
        return 17.8
    if -310 < y < -125:
        if x < -635:
            return 50 if p.area > 650 else 21
        if x < -277:
            return 59 if y > -260 and p.area > 375 else 32
        if x < 308:
            return (69 if y > -260 else 52) if p.area > 350 else 16
        return 18
    if y < -320:
        if -450 < x < -265 and y > -420:
            return 48 if p.area > 560 else 18
        if y > -570:
            return 61 if p.area > 560 else 34
        return 40 if p.area > 530 else 16
    if x < -570:
        return 24 if p.area > 940 else 16
    if y > 90:
        return 18 if p.area > 360 else 11
    if y > 0:
        return 36 if p.area > 260 else 18
    return 30 if p.area > 450 else 15


def parts(p):
    return [q for q in sh.get_parts(p) if q.geom_type == "Polygon" and q.area > 0.005]


def triangles(p):
    coords = sh.get_coordinates(sh.constrained_delaunay_triangles(p))
    tri = coords.reshape((-1, 4, 2))[:, :3]
    a, b, c = tri.transpose(1, 0, 2)
    area2 = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (c[:, 0] - a[:, 0]) * (
        b[:, 1] - a[:, 1]
    )
    tri[area2 < 0] = tri[area2 < 0, ::-1]
    return tri[abs(area2) > 0.001].round(3).tolist()


def validate_plan(plan, campus, keep):
    """Check the rounded coordinates that will be read by Blender."""
    faces = sh.polygons(plan["road"])
    surface = sh.union_all(faces)
    # Campus clipping uses a centimetre grid. Road-to-road tests stay exact.
    if (
        abs(sh.area(faces).sum() - surface.area) > 0.001
        or surface.intersection(keep).area > 0.001
        or sh.intersection(surface, campus, grid_size=0.01).area > 0.001
    ):
        raise ValueError(
            "Duplicate asphalt triangles or intrusion into a gate approach"
        )
    if sh.intersects_xy(surface, *np.asarray(plan["trees"]).T).any():
        raise ValueError("Street tree on carriageway")
    buildings = [Polygon(loop) for _, _, loop in plan["buildings"]]
    buildings.extend(Polygon(loop) for loop in plan["media"].values())
    if (
        not sh.is_valid(buildings).all()
        or sh.area(sh.intersection(surface, buildings)).sum() > 0.005
    ):
        raise ValueError("Invalid outline or building projects into a road")
    # From each existing asphalt edge out into the surrounding district.
    for a, b in [
        ((457.01, 265.93), (815, 254.3)),
        ((457.01, 277.45), (813, 268)),
        ((-479, 268), (-319.01, 268)),
        ((459.3, -241), (459.3, -99.47)),
        ((472.56, -241), (472.56, -99.47)),
        ((-61.54, -75.2), (176.22, -85.4)),
        ((-269.8, -70.19), (-269.8, 260.33)),
        ((-259.8, -70.19), (-259.8, 48.27)),
        ((-275, -124), (456, -121)),
        ((-469, -315), (437, -315)),
    ]:
        if not surface.covers(LineString([a, b])):
            raise ValueError(f"Disconnected road between {a} and {b}")


def prepare(source, target):
    g = json.loads(source.read_text("utf8"))["elements"]
    area = box(-912, -774, 980, 775)
    # Actual edges of the existing road meshes in campus metres. Cut these out
    # AFTER merging all ways. Preserve the divided carriageway at East Gate.
    keep = sh.union_all(
        [
            box(*r)
            for r in [
                (-319, 260.34, 457, 283.30),
                (-265, 48.28, -254.60, 260.34),
                (454.10, -99.46, 479.10, 259.52),
                (387.18, 283.30, 402.22, 290.74),
                (-304.55, -80.20, -61.55, -70.20),
                (176.23, -90.98, 321.18, -79.90),
                (259.5, -90.10, 502.5, -80.10),
            ]
        ]
    )
    campus = Polygon(
        [
            (-254.6, -69),
            (-254.6, 260.34),
            (454.10, 260.34),
            (454.10, -79.5),
            (173, -79.5),
            (-60, -69),
        ]
    )
    mask = keep.union(campus)
    media_ids = [
        563529050,
        563529051,
        563529052,
        563529053,
        563529054,
        563529055,
        983748671,
        983748672,
    ]

    lines = [
        c for r in g if "highway" in r["tags"] and (c := candidate(r, area, campus))
    ]
    lines.append(
        (
            LineString([(-65, -75.2), (-49, -75.2), (150, -85.4), (179, -85.4)]),
            10,
            False,
        )
    )

    paved = union([line.buffer(w / 2, quad_segs=4) for line, w, m in lines])
    paved = union(
        [paved, keep, box(454.1, 255, 479.1, 282.75), box(-274.0, 259, -255, 282.0)]
    )

    road = clean(paved).difference(mask)

    # Retain access to all standing buildings, set the south-side apartment rows
    # behind the service road. Preserve the actual outlines of the tower complex.
    buildings = []
    footprints = []
    centres = {}
    sh.prepare(paved)
    for r in g:
        t = r["tags"]
        if r["id"] == 982362807:
            continue  # Duplicate outline within 982362806
        if not t.get("building") or len(r["geometry"]) < 4:
            continue
        xy = toxy(pts(r))
        p = Polygon(xy).buffer(0)
        if not p.area or not area.contains(p.centroid) or campus.contains(p.centroid):
            continue
        if r["id"] in media_ids:
            centres[str(r["id"])] = ring(p)
            footprints.append(p)
            continue
        x, y = p.centroid.coords[0]
        if -254 < x < 450 and -115 < y < -70:
            xy[:, 1] = -115 + (xy[:, 1] + 115) * np.interp(
                x, [-240, -80, 172, 440], [0.83, 0.82, 0.57, 0.60]
            )
            p = Polygon(xy).buffer(0)
        if p.intersects(mask) or p.intersects(paved):
            p = p.difference(mask.buffer(0.5)).difference(paved.buffer(0.55))
        for q in parts(p.simplify(0.2)):
            if q.area < 26:
                continue
            h = {
                982362850: 83,
                982362851: 68,
                982362829: 32,
                982362830: 32,
                982362809: 25,
                982362806: 25,
                # Low street frontage in front of the taller residential slabs.
                983748645: 10,
                983748646: 10,
                983748648: 12,
                983748715: 12,
                983748718: 10,
                983748721: 10,
                983748748: 10,
                983748749: 10,
                983748750: 10,
                983748683: 30,
                983748684: 30,
                983748743: 30,
                983748744: 30,
            }.get(r["id"]) or height(x, y, q, t)
            buildings.append([r["id"], h, ring(q)])
            footprints.append(q)
    assert len(centres) == 8 and len(buildings) > 650
    built = union(footprints)
    road = road.difference(built)
    artery = union([line.buffer(w / 2 + 2.6, quad_segs=4) for line, w, m in lines if m])
    walk = clean(artery).difference(paved).difference(mask).difference(built)
    streams = union(
        [
            LineString(toxy(pts(r))).buffer(
                9 if r["tags"]["waterway"] == "river" else 5, quad_segs=3
            )
            for r in g
            if r["tags"].get("waterway") in ["river", "stream"]
        ]
    )
    water = (
        streams.intersection(area)
        .difference(mask)
        .difference(built)
        .difference(paved)
        .difference(walk)
    )

    # Dashed markings and street trees use a shared exclusion geometry.
    marks = []
    trees = []
    occupied = set()
    nogo = union([mask.buffer(0.55), built.buffer(0.9), paved.buffer(0.72), water])
    sh.prepare(nogo)
    sh.prepare(road)
    for line, w, m in lines:
        if not m:
            continue
        for seg in sh.get_parts(line):
            if seg.length < 10:
                continue
            for k in range(3, int(seg.length - 4), 8):
                a, b = seg.interpolate(k), seg.interpolate(k + 3.6)
                if road.contains(LineString([a, b])):
                    marks.append([round(n, 3) for n in (a.x, a.y, b.x, b.y)])
                for side in (-1, 1):
                    pt = Point(
                        a.x + side * (b.y - a.y) * (w / 2 + 1.52) / 3.6,
                        a.y - side * (b.x - a.x) * (w / 2 + 1.52) / 3.6,
                    )
                    cell = round(pt.x / 6), round(pt.y / 6)
                    if cell not in occupied and not nogo.intersects(pt):
                        trees.append([round(pt.x, 2), round(pt.y, 2)])
                        occupied.add(cell)
    yards = (
        clean(built.buffer(3.4, quad_segs=2))
        .difference(mask)
        .difference(walk)
        .difference(road)
        .difference(water)
    )
    out = {
        "yards": triangles(yards),
        "source": "© OpenStreetMap contributors | https://www.openstreetmap.org/copyright | ODbL 1.0",
        "snapshot": "2023-08-20",
        "buildings": buildings,
        "media": centres,
        "road": triangles(road),
        "sidewalk": triangles(walk),
        "water": triangles(water),
        "markings": marks,
        "trees": trees,
    }
    print(
        {k: len(v) for k, v in out.items()},
        "road m²",
        round(road.area),
        "overlap",
        road.intersection(mask).area,
    )
    validate_plan(out, campus, keep)
    target.write_text(
        json.dumps(out, ensure_ascii=False, separators=(",", ":"))
        .replace("]],[[", "]],\n[[")
        .replace("]]],[", "]]],\n[")
        + "\n",
        encoding="utf8",
        newline="\n",
    )


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: prepare_city.py OSM_RESPONSE.json OUTPUT.json")
    prepare(*map(Path, sys.argv[1:]))
