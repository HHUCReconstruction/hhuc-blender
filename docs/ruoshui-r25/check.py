"""Recompute R25 measurements without Blender, raw photographs or a point cloud."""
import csv
import json
import math
from collections import Counter
from pathlib import Path
from statistics import median

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE.parents[1] / "areas" / "avenues" / "inputs"
HELD = {"024", "025", "051"}
OFFSETS = {"009": -.23, "011": -.27, "012": -.39, "038": .47}


def read(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def rows(name):
    with (HERE / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def mapping():
    table = rows("stations.csv")
    by_slot = {q["slot"]: q for q in table}
    assert len(table) == len(by_slot) == len({q["experiment"] for q in table}) == 66
    assert Counter(q["status"] for q in table) == {
        "fitted": 31, "extended": 31, "retained": 3, "excluded": 1
    }
    assert set(by_slot) == {f"{i:03}" for i in range(1, 66)} | {"038B"}
    growth = read("growth.json")
    fitted, east = [growth[name]["stations"] for name in ("plane", "eastern")]
    assert len(fitted) == 32 and len(east) == 34
    assert set(fitted).isdisjoint(east)
    assert set(fitted) | set(east) == {q["experiment"] for q in table}
    assert set(growth["eastern"]["held"]) == {"S24", "S25", "N51"}
    excluded = by_slot.pop("038B")
    assert excluded["status"] == "excluded" and excluded["experiment"] == "N7"
    assert not any(excluded[k] for k in ("x", "y", "shoots_pr", "scale_z_pr", "fork_dy"))
    assert int(excluded["supports"]) == fitted["N7"]["supports"]
    for slot, q in by_slot.items():
        i = int(slot)
        # Only the early northern series counts the unconfirmed N7.
        n = i if i <= 32 or i >= 48 else i - (32 if i <= 38 else 31)
        label = ("S" if i <= 32 else "N") + str(n)
        assert q["experiment"] == label, slot
        status = "fitted" if i <= 16 or 33 <= i <= 47 else "retained" if slot in HELD else "extended"
        assert q["status"] == status
        assert float(q["fork_dy"]) == OFFSETS.get(slot, 0)
        x, y = float(q["x"]), float(q["y"])
        assert abs(y - 63 + .0165 * (x - 159) - (-7.48 if i <= 32 else 7.48)) < .24
        if status == "fitted":
            record = fitted[label]
            assert int(q["supports"]) == record["supports"] and not q["local_support"]
            assert int(q["shoots_pr"]) == record["sprays"][1] and float(q["scale_z_pr"]) == 1
        else:
            record = east[label]
            assert float(q["x"]) == record["x"] and not q["supports"]
            assert int(q["local_support"]) == record["local_support"]
            assert (record["samples"] < 55 or record["local_support"] < 160) == (slot in HELD)
            assert bool(record.get("hold")) == (slot in HELD)
            assert int(q["shoots_base"]) == record["before"][0]
            assert int(q["shoots_pr"]) == record["after"][0]
            if slot in HELD:
                assert not q["cloud_p88"] and q["top_base"] == q["top_pr"]
            else:
                assert float(q["cloud_p88"]) == record["cloud_p88"]
        assert int(q["leaders"]) == record["leaders"]
    for tag, total, top in (("base", 29105, 10.667), ("pr", 31382, 16.474)):
        assert sum(int(q["shoots_" + tag]) for q in by_slot.values()) == total
        assert median(float(q["top_" + tag]) for q in by_slot.values()) == top
        print(tag, total, "sprays, median highest attachment (m)", top)
    native_count = sum(t["sprays"][1] for t in fitted.values()) + sum(t["after"][0] for t in east.values())
    assert native_count == 31750 and native_count - fitted["N7"]["sprays"][1] == 31382
    return by_slot


def check_projections(lookup):
    early = read("forks.json")
    r2 = read("r2.json")
    assert len(early) == 20 and len(r2["controls"]) == 32
    for name, t in r2["controls"].items():
        assert t["label"] == name and len(t["photos"]) == 3
        if name == "N7":
            assert t["slot"] == 0
        else:
            assert lookup[f"{t['slot']:03}"]["experiment"] == name
    errors = []
    for name, t in early.items():
        assert all(t[key] == r2["controls"][name][key] for key in ("id", "slot", "photos", "fit"))
        photos = np.array(t["projection"])
        picks = np.array(t["picks"]).reshape(7, 2)
        assert photos.shape == (3, 3, 4)
        ends = photos[::2]
        a = (ends[:, :2] - picks[[0, 2], :, None] * ends[:, 2:3]).reshape(4, 4)
        xyz, _, rank, _ = np.linalg.lstsq(a[:, :3], -a[:, 3], rcond=None)
        assert rank == 3 and np.allclose(xyz, t["fit"], atol=.000051, rtol=0), name
        uvw = photos[1] @ np.r_[xyz, 1.]
        err = math.dist(uvw[:2] / uvw[2], picks[1])
        assert abs(err - t["middle_px"]) < .01, (name, err)
        errors.append(err)
    assert round(median(errors), 3) == 1.395
    print("Early series:", len(errors), "forks, median middle-frame error (px)", round(median(errors), 3))

    # Point-to-polyline distance in the full 1200-wide R2 frame, reported at 1080.
    assert set(r2["P1804579"]) == {"S15", "N14"}
    for name, row in r2["P1804579"].items():
        axis = np.array(row["r2"])
        segment = np.diff(axis, axis=0)
        lengths2 = (segment**2).sum(axis=1)
        assert (lengths2 > 0).all()
        errors = []
        for point in row["points"]:
            delta = point - axis[:-1]
            t = np.clip((delta * segment).sum(axis=1) / lengths2, 0, 1)
            errors.append(np.linalg.norm(delta - t[:, None] * segment, axis=1).min())
        error = round(median(errors) * 1080 / 1200, 1)
        assert error == row["r2e"], name
        print("R2 P1804579", name, "median at 1080 px", error)


def check_sections():
    table = rows("sections.csv")
    assert len(table) == 74
    for source, start, stop in (("gs", 160, 435), ("model", 185, 280)):
        assert [int(t["x"]) for t in table if t["source"] == source] == list(range(start, stop, 5))
    for q in table:
        for key in ("south", "north", "middle"):
            n = int(q[key + "_cells"])
            z = q[key + "_p90"]
            assert n >= 0 and bool(z) == (n >= 6)
            if z:
                assert 3 <= float(z) < 22
        assert 0 <= int(q["middle_below_10"]) <= int(q["middle_cells"])
    data = read("calibration.json")
    solar = data["solar-check08"]
    assert set(solar["values"]) == {"10:00", "12:00", "14:28", "16:00"}
    assert (solar["start"], solar["end"], solar["cells_per_m"]) == (180, 420, 4)
    for states in solar["values"].values():
        assert set(states) == {"r23", "r25"}
        for state in states.values():
            lanes = np.array(state["lane_percent"]) / 100
            assert lanes.shape == (3, 240) and np.all((lanes >= 0) & (lanes <= 1))
            assert abs(lanes[:, 6:231].mean() - state["estimated_through"]) < .00051
            for key, averages in state["section"].items():
                lo, hi = (int(k) - 180 for k in key.split("-"))
                assert np.allclose(lanes[:, lo:hi].mean(axis=1), averages, atol=.00056, rtol=0)
    lawn = data["continuity08"]
    assert lawn["total"]["pixels"] == lawn["extra"]["pixels"] + lawn["retained"]["pixels"]
    print("Sections: 55 reference, 19 paired. Solar: 4 times, 3 lanes.")


def check_models(lookup, campus):
    seen = set()
    parts = {"south": set(range(1, 17)), "north": set(range(33, 48))}
    parts["east"] = set(range(1, 66)) - parts["south"] - parts["north"] - set(map(int, HELD))
    for part, indices in parts.items():
        slots = {f"{i:03}" for i in indices}
        with np.load(DATA / f"plane_{part}.npz", allow_pickle=False) as archive:
            assert set(archive.files) == {f"{slot}_{kind}" for slot in slots
                                          for kind in ("xyz", "loops", "sizes", "slots", "tips")}
            for slot in sorted(slots):
                q = lookup[slot]
                tips = archive[slot + "_tips"]
                assert tips.shape == (int(q["shoots_pr"]), 10) and np.isfinite(tips).all()
                assert np.isin(tips[:, 9], np.arange(8)).all() and (tips[:, 6:9] > 0).all()
                assert abs(float(tips[:, 2].max()) * float(q["scale_z_pr"]) - float(q["top_pr"])) < .0006
                seen.add(slot)
                if slot not in OFFSETS:
                    continue
                assert tips[:, 2].min() >= 4
                x, y, z = np.cumsum(archive[slot + "_xyz"], axis=0).T / 50000
                cross = y + float(q["y"]) - 63 + (x + float(q["x"]) - 159) * .0165
                t = np.clip((z-.25)/1.35, 0, 1) * np.clip((4-z)/1.6, 0, 1)
                dy = OFFSETS[slot] * t**2 * (3-2*t)
                before, after = (z[np.abs(a) < 6.49].min() + .174 - .149 for a in (cross, cross+dy))
                assert abs(after - campus["fork_height_m"][slot]) < .001, slot
                print(f"Fork {slot} (m above slab): {before:.3f} -> {after:.3f}")
    assert seen == lookup.keys() - HELD
    count = sum(int(lookup[k]["shoots_pr"]) for k in seen)
    assert [count, len(seen)] == campus["postcheck"]["verify_avenue_planes"] == [30010, 62]
    print(len(seen), "verified inputs,", count, "sprays")


def check():
    if not __debug__:
        raise RuntimeError("Run without -O to enable consistency checks")
    lookup = mapping()
    check_projections(lookup)
    check_sections()
    evidence = read("checks.json")
    assert evidence["native02"]["sprays"] == 31750
    for tag in ("S6", "N4"):
        measured = evidence["lateral_fit"][tag]
        assert {k for k, v in measured.items() if not v["used_in_lateral_fit"]} == {"4519"}
    for panel in ("upper", "lower"):
        assert evidence["screenshot"][panel]["translations"] == [[0, 0]] * 9
    campus = evidence["campus"]
    assert sum(campus["types"].values()) == campus["objects"] == 18670
    assert not (campus["unpacked"] or campus["unpacked_fonts"] or campus["libraries"])
    assert campus["layout_digest"] != campus["baseline_digest"]
    assert campus["differences"] == ["layout_digest"]
    merged = evidence["merged_snapshot"]
    assert not merged["verified_by_this_build"]
    assert merged["baseline"]["objects"] == sum(merged["baseline"]["types"].values()) == 18678
    assert merged["baseline"]["layout_digest"] not in (campus["baseline_digest"], campus["layout_digest"])
    check_models(lookup, campus)


if __name__ == "__main__":
    check()
