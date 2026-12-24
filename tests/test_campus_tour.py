"""Keep the campus bookmarks, launcher and comparison gallery in sync."""
import math
import unittest
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parents[1] / "demo/unreal"
GALLERY = runpy.run_path(str(HERE / "campus_gallery.py"))
VIEWS = GALLERY["VIEWS"]
DAYLIGHT = runpy.run_path(str(HERE / "daylight.py"))


class CampusTourTests(unittest.TestCase):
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
        for key in ("hall","dining","dorm-room","corridor","houde-stair"):
            self.assertTrue(inside(key,zones),key)
        for key in ("ruoshui-road","ruoshui-square","west-avenue","east-gate","library","library-gallery","houde-glass"):
            self.assertFalse(inside(key,zones,True),key)

    def test_bookmarks(self):
        self.assertEqual(len(VIEWS), 54)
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

    def test_launchers(self):
        for name, mode in [("日景","Day"),("暮景","Evening"),("夜景","Night"),("编辑器","Editor")]:
            command = (HERE / ("全校" + name + ".cmd")).read_text("ascii")
            self.assertIn("-Campus -Mode " + mode, command)
        config = (HERE / "Config/DefaultInput.ini").read_text("utf8")
        for key in ("Tab", "F8", "F9", "F10"):
            self.assertIn("+DebugExecBindings=(Key=" + key + ",", config)
