"""Validate the R25 branch survey, or compare its origins with a built campus in Blender."""
import csv
import json
import math
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def rows(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def check_transfer(trees, counts):
    """Compare two archived versions, never assign transforms to a scene."""
    transfer = rows("transfer.csv")
    assert [q["tree"] for q in transfer] == [q["tree"] for q in trees]
    registered, shifted = {}, set()
    for t, q in zip(trees, transfer, strict=True):
        name = t["tree"]
        x, y = float(q["campus_x"]), float(q["campus_y"])
        gap = math.hypot(x - float(t["x"]), y - float(t["y"]))
        # Coordinates and the independently computed gap rounded to 5 decimals.
        assert abs(gap - float(q["delta_xy"])) < .00002, name
        if gap > .10:
            shifted.add(name)
        if q["register_id"]:
            registered[name] = int(q["register_id"])
            sx, sy = 159 - float(q["register_w"]), 63 + float(q["register_n"])
            assert math.hypot(x - sx, y - sy) < .001, name
        else:
            assert q["register_n"] == q["register_w"] == ""
    assert registered == {"tree_small_02.117": 73, "tree_small_02.118": 74,
                          "宿舍 · 乔木.297": 146, "宿舍 · 乔木.464": 147}
    assert set(registered) <= shifted
    assert sum(counts[n] for n in registered) == 52
    assert set(counts) - shifted == {"tree_small_02.158", "tree_small_02.159"}
    assert sum(counts[n] for n in shifted) == 157
    print("dc3869a vs trial: 15 origins > 0.10 m (157 axes), 4 register matches (52 axes)")


def check():
    if not __debug__:
        raise RuntimeError("Run without -O to enable consistency checks")
    trees, axes, bank = rows("trees.csv"), rows("branches.csv"), rows("bank.csv")
    counts = Counter(q["tree"] for q in axes)
    assert len(trees) == len(bank) == len(counts) == 17
    assert len(axes) == len({(q["tree"], int(q["branch"])) for q in axes}) == 175
    assert len({(q["tree"], int(q["source_face"])) for q in axes}) == len(axes)
    assert [q["tree"] for q in bank] == [t["tree"] for t in trees]
    assert {t["tree"] for t in trees} == set(counts)
    assert sum(int(q["laterals"]) for q in bank) == 121
    assert sum(int(q["upper"]) for q in bank) == 54
    assert {q["tree"] for q in bank if int(q["above"])} == {
        f"宿舍 · 乔木.{n}" for n in (452, 359, 375, 342)
    }
    field = read("field.json")
    anchors = field["native_anchors"]
    assert anchors.keys() == counts.keys()
    conflicts = {}
    for t, params in zip(trees, bank, strict=True):
        name = t["tree"]
        assert counts[name] == int(t["branches"]) == int(params["laterals"]) + int(params["upper"])
        assert int(t["sprays"]) == 50 * counts[name]
        assert {int(q["branch"]) for q in axes if q["tree"] == name} == set(range(1, counts[name]+1))
        assert anchors[name]["anchors"] == counts[name] and 0 <= anchors[name]["max_dist"] < .00015
        x, y = float(t["x"]), float(t["y"])
        assert int(params["side"]) == (1 if x < 178 else -1)
        assert all(0 < float(params[k]) < 20 for k in ("reach", "height"))
        assert int(params["above"]) in (0, 1)
        assert float(t["road_wood_min"]) >= 3.95 and float(t["road_leaf_min"]) >= 3.72
        assert all(math.isfinite(float(v)) for k, v in t.items() if k != "tree")
        if params["plaza_x"] or params["plaza_y"]:
            delta = math.hypot(float(params["plaza_x"]) - x, float(params["plaza_y"]) - y)
            conflicts[name] = round(delta, 2)
    assert conflicts == {"tree_small_02.117": 8.93, "tree_small_02.118": 13.60}
    assert sum(counts[n] for n in conflicts) == 38
    check_transfer(trees, counts)
    for q in axes:
        def point(p):
            return [float(q[f"{p}_{c}"]) for c in "xyz"]

        anchor, start, end = map(point, ("anchor", "start", "end"))
        assert int(q["source_face"]) >= 0 and all(map(math.isfinite, anchor + start + end))
        assert abs(start[2] - anchor[2]) <= .000006
        assert 0 < math.dist(anchor, start) <= .03402
        # xyz is rounded to 5 decimals, end to 4 and the requested chord to 3.
        assert abs(math.dist(start, end) - float(q["extension"])) <= .0006
    assert sum(int(t["sprays"]) for t in trees) == 8750
    assert min(float(t["road_wood_min"]) for t in trees) == 4.1794
    assert min(float(t["road_leaf_min"]) for t in trees) == 4.2063

    boxes = field["coverage"]["crown"]
    assert [b["box"] for b in boxes] == [[x, y, x+3, y+5]
                                       for y in range(34, 94, 5) for x in (173, 176, 179, 182)]
    for box in boxes:
        for group in ("native", "green"):
            sample = box[group]
            assert ("z" in sample) == (sample["n"] >= 6)
            if "z" in sample:
                assert len(sample["z"]) == 3 and sorted(sample["z"]) == sample["z"]
    for name, expected in (("reach", 2777), ("native_reach", 25001)):
        record = field[name]
        assert record["below42"] == [expected, 0]
        assert record["min_lane_z"] == [3.30264, 4.82764]
    north = field["north"]
    collar, seedlings = north["collar"], north["seedlings"]
    assert len(collar["trunk_contact"]) == collar["trees"] == north["roots"] == 13
    assert len(collar["anchor_to_trunk"]) == collar["count"] == 74
    assert collar["measured"] + collar["outside"] == 74 * 9 * 7
    assert sum(collar["adjacent"].values()) == collar["outside"] and collar["unmeasured"] == 0
    assert sum(q[2] for q in seedlings["clump_sites"]) + seedlings["low"]["low"] == 2500
    assert seedlings["count"] == 2500 and seedlings["leaflets"] == 50262
    low = seedlings["low"]
    assert list(map(sum, zip(*low["rows"]))) == [low["low"], low["shoots"], low["straw"]]

    data = read("frames.json")
    assert data["frame"] == field["pose"]["resolution"] == [420, 630]
    assert len(data["areas"]) == 8
    for x0, y0, x1, y1 in data["areas"].values():
        assert 0 <= x0 < x1 <= 420 and 0 <= y0 < y1 <= 630
    assert set(data["values"]) == {"P1046030", *(f"shushan{i:02}" for i in (4, 5, 6, 8, 9, 10))}
    for frame in data["values"].values():
        assert frame.keys() == data["areas"].keys()
        for area in frame.values():
            assert all(0 <= area[k] <= 100 for k in ("green", "bright", "shadow"))
            assert 0 <= area["luma"] <= 255 and area["spread"] >= 0
            for key in ("median", "fol"):
                rgb = area[key]
                assert rgb is None or (len(rgb) == 3 and all(0 <= v <= 255 for v in rgb))
    photo, test = (data["values"][key] for key in ("P1046030", "shushan10"))
    for box, metric in (("upper", "bright"), ("west", "bright"), ("slit", "green"),
                        ("ahead", "green"), ("road", "luma")):
        print(f"{box}.{metric} (10 - photo) {test[box][metric] - photo[box][metric]:+.3f}")
    print("Two edge_place offsets in 4195533 (m):", conflicts)
    print("Archive OK: 17 trees, 175 axes, 8750 sprays, 7 frames x 8 regions")
    return trees


def compare(trees):
    import bpy
    sys.path.insert(0, str(ROOT.parents[1] / "demo"))
    from cameras import WORLD

    inv = WORLD.inverted()
    print("Tree | current X Y | delta to trial (m) | delta to dc3869a (m)")
    for t, q in zip(trees, rows("transfer.csv"), strict=True):
        name = t["tree"]
        obj = bpy.context.scene.objects.get(name)
        if obj is None:
            print(name, "| missing")
            continue
        x, y, _ = inv @ obj.matrix_world.translation
        delta = math.hypot(x - float(t["x"]), y - float(t["y"]))
        prior = math.hypot(x - float(q["campus_x"]), y - float(q["campus_y"]))
        print(f"{name} | {x:.5f} {y:.5f} | {delta:.5f} | {prior:.5f}")


if __name__ == "__main__":
    trees = check()
    if "--compare" in sys.argv:
        compare(trees)
