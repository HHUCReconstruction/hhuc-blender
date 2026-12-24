"""Keep the campus bookmarks, launcher and comparison gallery in sync."""
import math
import os
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parents[1] / "demo/unreal"
GALLERY = runpy.run_path(str(HERE / "campus_gallery.py"))
VIEWS = GALLERY["VIEWS"]
DAYLIGHT = runpy.run_path(str(HERE / "daylight.py"))
BLOSSOMS = runpy.run_path(str(HERE / "blossom_lod.py"))
FILTER = runpy.run_path(str(HERE / "surface_filter.py"))


class CampusTourTests(unittest.TestCase):
    def test_sprig_materials_are_local(self):
        def slot(group, label, material):
            mesh = {"instances": [{"group": group, "name": label}]}
            species = BLOSSOMS["sprig_species"](mesh)
            return BLOSSOMS["slot_key"](species, "M_test", {"name": material})

        for support in ("醉花樱 · 紫褐嫩枝", "醉花樱 · 花萼"):
            self.assertEqual(slot("prototype", "早樱 · 花枝 00盛花", support), "M_test_Cherry")
            self.assertEqual(slot("prototype", "海棠 · 花枝 04盛花", support), "M_test_Crabapple")
            self.assertEqual(slot("123", "醉花樱 · 早樱 03 主干", support), "M_test")
            self.assertEqual(slot("prototype", "西园 · 海棠花枝", support), "M_test")
        self.assertEqual(slot("prototype", "早樱 · 花枝 01盛花", "醉花樱 · 早樱花瓣 0"), "M_test")

    def test_surface_filter_inputs(self):
        self.assertEqual(FILTER["PAIRS"].keys(), FILTER["CODE"].keys())
        for family, materials in FILTER["PAIRS"].items():
            self.assertEqual(len(set(materials)), 2)
            for name in materials:
                self.assertEqual(FILTER["FAMILIES"][name], family)
        for low, high, frequency in FILTER["TOWER"].values():
            self.assertGreater(frequency, 0)
            self.assertTrue(all(0 < a < b <= 1 for a, b in
                                zip(FILTER["linear"](low), FILTER["linear"](high))))

    def test_daylight_zones(self):
        sunlight=DAYLIGHT["OUTDOOR"]
        self.assertLess(sunlight["auto_exposure_min_brightness"],sunlight["auto_exposure_max_brightness"])
        self.assertGreater(sunlight["auto_exposure_speed_up"],sunlight["auto_exposure_speed_down"])
        zones=DAYLIGHT["rooms"](True)
        self.assertEqual(len({room[0] for room in zones}),len(zones))
        for name,box,blend,minimum,angle in zones:
            self.assertTrue(all(a<b for a,b in zip(box[::2],box[1::2])),name)
            self.assertTrue(0<blend<4 and minimum<sunlight["auto_exposure_min_brightness"],name)

        def inside(key,rooms,margin=False):
            x,y,z=VIEWS[key]["pose"][:3]
            for _,(a,b,c,d,e,f),blend,_,angle in rooms:
                cx,cy=(a+b)/2,(c+d)/2
                t=math.radians(angle)
                dx,dy=x/100-cx,-y/100-cy
                u=dx*math.cos(t)+dy*math.sin(t)+cx
                v=dy*math.cos(t)-dx*math.sin(t)+cy
                r=blend if margin else 0.
                if a-r<=u<=b+r and c-r<=v<=d+r and e-r<=z/100<=f+r:
                    return True
            return False

        for key in ("library-atrium","library-stair","library-desks"):
            self.assertTrue(inside(key,DAYLIGHT["rooms"](False)),key)
        for key in ("hall","dining","dorm-room","corridor","houde-stair","weixue-lobby","weixue-hhu","weixue-southhall","weixue-stairs","weixue-business"):
            self.assertTrue(inside(key,zones),key)
        for key in ("ruoshui-road","ruoshui-square","west-avenue","east-gate","library","library-gallery","houde-glass","weixue-rear","weixue-bridge","weixue-walk"):
            self.assertFalse(inside(key,zones,True),key)

    def test_bookmarks(self):
        self.assertEqual(len(VIEWS), 83)
        self.assertLess(VIEWS["weixue-glassmark-angle"]["pose"][-1], VIEWS["weixue-glassmark"]["pose"][-1])
        self.assertEqual(VIEWS["yingcai-sign"]["pose"][3:5], [0, 0])
        self.assertEqual(VIEWS["weixue-rocks"]["pose"][:3], VIEWS["weixue-bed"]["pose"][:3])
        self.assertLess(VIEWS["weixue-bed"]["pose"][0], 0)
        self.assertGreater(VIEWS["weixue-flowers"]["pose"][0], 0)
        self.assertEqual(len({v["label"] for v in VIEWS.values()}), len(VIEWS))
        for key, entry in VIEWS.items():
            self.assertRegex(key, r"^[a-z0-9-]+$")
            x, y, z, pitch, yaw, fov = entry["pose"]
            self.assertTrue(all(map(math.isfinite, (x, y, z, pitch, yaw, fov))))
            self.assertLess(abs(pitch), 90)
            self.assertTrue(15 < fov < 125)
        self.assertGreater(VIEWS["hall"]["pose"][2], 525)
        self.assertLess(VIEWS["dorm-room"]["pose"][2], 0)

    def test_gallery(self):
        keys = [k for _, group in GALLERY["SECTIONS"] for k in group.split()]
        self.assertCountEqual(keys, VIEWS)
        self.assertCountEqual(keys, GALLERY["REFS"])
        self.assertTrue(GALLERY["NOTES"].keys() <= VIEWS.keys())
        self.assertIn("<!--sections-->", (HERE / "campus_gallery.html").read_text("utf8"))

    def test_gallery_with_nested_panorama_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "Blender").mkdir()
            for key in VIEWS:
                (folder / (key + ".png")).touch()
                (folder / "Blender" / (key + ".jpg")).touch()
            for key in ("evening--east-gate", "evening--library", "night--library",
                        "night--library-atrium", "night--dining", "night--hall"):
                (folder / (key + ".png")).touch()
            panoramas = folder / "panoramas"
            original = panoramas / "74_为学楼1后门/cube_faces/face_r.jpg"
            original.parent.mkdir(parents=True)
            original.touch()
            with patch.dict(os.environ, {"HHUC_PANORAMA_ROOT": str(panoramas)}):
                GALLERY["build"](folder, folder)
            html = (folder / "index.html").read_text("utf8")
            self.assertIn(original.as_uri(), html)
            self.assertEqual(html.count("<article "), len(VIEWS))
            self.assertIn(f"共 {len(VIEWS)} 个地点", html)
            self.assertIn('id="weixue-hhu"', html)
            self.assertIn('id="weixue-rocks"', html)

    def test_launchers(self):
        for name, mode in [("日景","Day"),("暮景","Evening"),("夜景","Night"),("编辑器","Editor")]:
            command = (HERE / ("全校" + name + ".cmd")).read_text("ascii")
            self.assertIn("-Campus -Mode " + mode, command)
        config = (HERE / "Config/DefaultInput.ini").read_text("utf8")
        for key in ("Tab", "F8", "F9", "F10"):
            self.assertIn("+DebugExecBindings=(Key=" + key + ",", config)
