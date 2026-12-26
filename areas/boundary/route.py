"""Clockwise campus survey in metres. Segments share their end points.

'front' and 'old' are occupied by other parts of the model. 'gate' spans
include the gatehouses. Only the four labelled entrances interrupt the line.
The number of bays and coordinates between visible landmarks are estimates.
"""
from math import dist


def campus_route():
    start = (-234.686, 77.41)
    cursor = start
    runs = []

    def trace(label, kind, *ends):
        nonlocal cursor
        for end in ends:
            length = dist(cursor, end)
            assert length > 0.01
            pitch = {"iron": 3.02, "pale": 3.32, "white": 3.85,
                     "wall": 3.94, "yard": 4.48, "join": 1.0}.get(kind)
            bays = max(1, round(length / pitch)) if pitch else 0
            runs.append(dict(label=label, kind=kind, a=cursor, b=end,
                             length=round(length, 4), bays=bays))
            cursor = end

    # The western stand extends beyond the west gate alignment. Turn before
    # the south end of the concrete terraces, not through the first block.
    trace("西门北翼", "iron", (-234.686, 94.65), (-252.02, 94.65))
    trace("西看台南端回栏", "iron", (-252.02, 100.61), (-249.63, 100.61))
    trace("西看台临街门面", "front", (-249.63, 230.83))
    trace("西看台北端回栏", "iron", (-252.02, 230.83), (-252.02, 246.7))
    trace("西北转角", "iron", (-249.85, 251.15), (-245.45, 254.02))
    trace("田径场北缘", "iron", (-136.5, 254.02))
    trace("泳池及后勤院", "iron", (-5.0, 254.02), (-5.0, 246.15), (15.1, 246.15))
    # Street shops are themselves the frontage. Do not run bars over windows.
    trace("北门西临街楼", "front", (51.24, 246.15))
    trace("北门", "gate", (68.15, 244.38))
    trace("至正楼", "front", (110.55, 244.38))
    trace("至正楼东山墙", "white", (110.55, 242.70), (118.1, 242.70))
    trace("北排临街楼", "front", (173.37, 242.70))
    trace("九号楼西院口", "white", (173.37, 241.46), (186.22, 241.46))
    trace("九号楼服务用房", "front", (234.06, 241.46))
    # Panorama 86 shows full white panels, charcoal uprights and a dark coping.
    trace("研究生楼北墙", "white", (237.6, 241.46), (237.6, 244.44), (305.3, 244.44))
    trace("北二门", "gate", (311.48, 244.44))
    trace("海苑北侧", "pale", (374.4, 244.44))
    trace("东北临街段", "iron", (421.9, 244.44))
    # Short chords follow the splayed bend visible in DJI_0418 (flight 2).
    trace("东北弧角", "iron", (427.25, 243.5), (432.03, 240.72),
          (435.32, 236.42), (436.73, 231.03))
    trace("晋陵北路北段", "iron", (436.73, 177.9))
    trace("花田东侧", "iron", (436.73, 112.0))
    trace("东门北翼", "iron", (435.10, 87.1), (435.10, 76.79))
    trace("东门", "gate", (434.57, 39.95))
    trace("东门南翼", "iron", (434.57, 9.3))
    trace("厚德楼及卓越楼东侧", "iron", (434.57, -71.2), (428.8, -76.95))
    trace("卓越楼南墙", "wall", (319.25, -76.95), (313.781, -76.95), (313.781, -79.771))
    trace("训练场东墙", "old", (234.559, -79.771))
    # A blue arched shed stands on the inside of the wall, not a driveway.
    trace("驾校弧棚后墙", "yard", (220.872, -79.771))
    trace("训练场西墙", "old", (173.44, -79.771))
    trace("英才楼南墙", "wall", (166.2, -79.771), (166.2, -76.62), (58.019, -76.62),
          (58.019, -67.14))
    # Three short returns close the actual offsets between older wall panels.
    trace("为学南巷东段", "old", (32.675, -67.14))
    trace("南巷东错台", "join", (32.675, -66.434))
    trace("为学南巷中段", "old", (-67.481, -66.434))
    trace("南巷中错台", "join", (-67.481, -66.261))
    trace("为学南巷西段", "old", (-149.027, -66.261))
    trace("南巷西错台", "join", (-149.027, -65.67))
    trace("文体馆南墙", "old", (-239.472, -65.67))
    trace("西南院墙", "wall", (-239.472, -31.40))
    trace("文体馆西侧", "iron", (-239.472, 9.5), (-233.306, 15.66), (-233.306, 46.61))
    trace("西门", "gate", start)
    return runs


def check_route(runs):
    assert runs and all(a["b"] == b["a"] for a, b in zip(runs, runs[1:] + runs[:1]))
    gates = [r["label"] for r in runs if r["kind"] == "gate"]
    assert gates == ["北门", "北二门", "东门", "西门"]
    assert all(r["bays"] > 0 or r["kind"] in ("front", "old", "gate") for r in runs)
    assert all(r["kind"] != "gate" for r in runs if min(r["a"][1], r["b"][1]) < 0)
    return {k: round(sum(r["length"] for r in runs if r["kind"] == k), 3)
            for k in sorted({r["kind"] for r in runs})}
