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

    def test_exterior_bonds(self):
        family=FILTER['exterior_kind']
        shift=FILTER['bond_shift']
        brick={'name':'若水园路 · 红灰双砖编织'}
        self.assertEqual(family(brick),'basketWeave')
        self.assertTrue(all((10*d)%2==0 for d in shift(brick)))
        for w,h,nx,ny in ((.049,.098,32,18),(.218,.075,8,23),(.64,.32,3,5)):
            wall={'name':'英才 | 米白竖条面砖 · V6','tile':[w,h],
                  'textures':{'W':'wear'},'repeat':[1/(w*nx),1/(h*ny)]}
            self.assertEqual(family(wall),'facadeTile')
            for offset,count in zip(shift(wall),(nx,ny)):
                self.assertAlmostEqual(offset*count,round(offset*count))
                self.assertTrue(0<offset<1)
            for name in ('泳池 · 旧蓝面砖','英才内装 · 暖白粉刷','馆 | 老屋面砖','外墙玻璃'):
                self.assertIsNone(family(dict(wall,name=name)))
        self.assertEqual(family({'name':'广场西路 · 补面沥青'}),'asphalt')
        self.assertEqual(family({'name':'若水路 · 风化混凝土'}),'pavingStone')
        self.assertEqual(family({'name':'若水旱喷 · 浅灰火烧麻石'}),'sprayDeck')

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

        for key in ("yingcai-entry","yingcai-lobby","yingcai-corridor","yingcai-stairs",
                    "yingcai-landing","yingcai-turn","yingcai-south","yingcai-flight","yingcai-kexie","yingcai-upper",
                    "yingcai-215","yingcai-rise","yingcai-lift","yingcai-lift-west",
                    "yingcai-ec","yingcai-ec-sign","yingcai-ec-lab","yingcai-ec-desk",
                    "yingcai-center","yingcai-studio","yingcai-meeting","yingcai-plaza",
                    "yingcai-215-door","yingcai-workbench","yingcai-passage","yingcai-215-n5",
                    "yingcai-ec-exit","yingcai-window-walk","yingcai-coffee","yingcai-cane"):
            self.assertTrue(inside(key,zones),key)
        # Check the actual room for each side of the 2F corner. Overlap with
        # the long general corridor must not be enough to pass this check.
        for label,keys in (
            ("英才二层南向窗廊",("yingcai-loop-turn",)),
            ("英才二层南楼横廊",("yingcai-loop-south",)),
            ("英才二层天井连桥",("yingcai-loop-bridge",)),
            ("英才二层北梯过厅",("yingcai-loop-north",)),
            ("英才二层大创基地",("yingcai-215","yingcai-215-n5")),
            ("英才二层科协与215门前",("yingcai-215-door","yingcai-loop-west","yingcai-loop-wall",
                                     "yingcai-plaza","yingcai-esta","yingcai-kexie")),
            ("英才二层科协前厅西段",("yingcai-center","yingcai-kexie-out")),
            ("英才二层科协工作室",("yingcai-studio","yingcai-departments")),
            ("英才二层工作室北窗",("yingcai-workbench","yingcai-microscope")),
            ("卓越楼天井底部",("zhuoyue-up",)),
            ("卓越楼门厅及内廊",("zhuoyue-lobby","zhuoyue-court","zhuoyue-return","zhuoyue-close","zhuoyue-ding","zhuoyue-name")),
            ("卓越楼天井回廊",("zhuoyue-ring","zhuoyue-down","zhuoyue-stair","zhuoyue-wing")),
            ("厚德楼主楼",("houde-well","houde-skylight","houde-lecture","houde-lectern","houde-whiteboard","houde-classroom")),
            ("厚德楼椭圆附楼",("houde-stage","houde-m112","houde-window-m112","houde-meeting")),
            ("厚德楼门厅",("houde-lobby","houde-lobby-stair","houde-bridge","houde-crest")),
            ("英才二层电梯厅",("yingcai-lift","yingcai-lift-west","yingcai-ec")),
        ):
            room=[z for z in zones if z[0]==label]
            for key in keys:
                self.assertTrue(inside(key,room),key)
        for key in ("yingcai-north","yingcai-west","yingcai-garden"):
            self.assertFalse(inside(key,zones,True),key)
        for key in ("library-atrium","library-stair","library-desks"):
            self.assertTrue(inside(key,DAYLIGHT["rooms"](False)),key)
        for key in ("engineering-hall","engineering-stairs","engineering-upstairs","hall","dining","he-one","he-entry","he-minzu-room","he-bench","he-booth","he-fish","hai-arc","hai-mural","hai-wood","hai-stair-east","hai-stair-west","dorm-room","corridor","houde-stair","weixue-lobby","weixue-hhu","weixue-southhall","weixue-stairs","weixue-business"):
            self.assertTrue(inside(key,zones),key)
        for key in ("houde-north-steps","houde-forecourt","ruoshui-road","ruoshui-square","west-avenue","east-gate","library","library-gallery","houde-glass","weixue-rear","weixue-bridge","weixue-walk"):
            self.assertFalse(inside(key,zones,True),key)

    def test_bookmarks(self):
        self.assertEqual(len(VIEWS), 245)
        groups=dict(GALLERY["SECTIONS"])
        meals=set((groups["河苑餐厅"]+" "+groups["海苑餐厅"]).split())
        self.assertEqual(len(meals),28)
        self.assertTrue({"he-minzu","he-south-arches","he-minzu-room","he-yellow","he-bench","hai-mint","hai-round","hai-wood",
                         "hai-stair-east","hai-stair-west","he-fish","he-booth","hai-arc","hai-mural"} <= meals)
        self.assertEqual(GALLERY["REFS"]["he-south-arches"],"e/90_一食堂入口/cube_faces/face_r")
        self.assertTrue(meals <= GALLERY["NOTES"].keys())
        zhuoyue={k for k in VIEWS if k.startswith("zhuoyue")}
        self.assertEqual(len(zhuoyue),19)
        self.assertEqual(set(dict(GALLERY["SECTIONS"])["卓越楼"].split()),zhuoyue)
        self.assertTrue(zhuoyue <= GALLERY["NOTES"].keys())
        houde = {key for key in VIEWS if key.startswith('houde')}
        self.assertEqual(len(houde),30)
        self.assertEqual(set(dict(GALLERY['SECTIONS'])['厚德楼'].split()),houde)
        self.assertTrue(houde <= GALLERY['NOTES'].keys())
        perimeter = set(dict(GALLERY["SECTIONS"])["外围与北二门"].split())
        self.assertEqual(len(perimeter), 10)
        self.assertTrue({"north-two", "perimeter-stand", "perimeter-yard"} <= perimeter)
        engineering = {key for key in VIEWS if key.startswith("engineering-")}
        self.assertEqual(len(engineering), 16)
        self.assertTrue(engineering <= GALLERY['NOTES'].keys())
        self.assertEqual(set(dict(GALLERY['SECTIONS'])['工程训练中心'].split()),
                         engineering | {'engineering', 'sakura'})
        plaza = {'ruoshui-' + k for k in ('plaza','square','axes','bird','drain','flag','brick','ground','look',
                                            'stone','garden','fountain','curtain')}
        self.assertEqual(set(dict(GALLERY['SECTIONS'])['若水广场'].split()), plaza)
        self.assertTrue((plaza - {'ruoshui-plaza'}) <= GALLERY['NOTES'].keys())
        self.assertLess(VIEWS['ruoshui-drain']['pose'][2], 100)
        self.assertGreater(VIEWS['ruoshui-flag']['pose'][2], 1500)
        yingcai = {key for key in VIEWS if key.startswith("yingcai")}
        self.assertEqual(len(yingcai), 58)
        # The front elevation looks along the same axis as the ESTA sign.
        _,camera_y,_,pitch,yaw,_=VIEWS["yingcai-esta"]["pose"]
        self.assertEqual((pitch,yaw),(0,180))
        self.assertAlmostEqual(9.925-camera_y/100,(5.16+8.94)/2)
        self.assertEqual(GALLERY["REFS"]["yingcai-turn"], "association/科协")
        self.assertLess(VIEWS["yingcai-kexie"]["pose"][1],VIEWS["yingcai-turn"]["pose"][1])
        self.assertTrue(yingcai <= GALLERY["NOTES"].keys())
        self.assertIn("93_英才楼入口1", GALLERY["REFS"]["yingcai-west"])
        self.assertIn("94_英才楼入口2", GALLERY["REFS"]["yingcai-north"])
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
            entrance=panoramas/"94_英才楼入口2/cube_faces/face_b.jpg"
            entrance.parent.mkdir(parents=True)
            entrance.touch()
            with patch.dict(os.environ, {"HHUC_PANORAMA_ROOT": str(panoramas)}):
                GALLERY["build"](folder, folder)
            html = (folder / "index.html").read_text("utf8")
            self.assertIn(original.as_uri(), html)
            self.assertEqual(html.count("<article "), len(VIEWS))
            self.assertIn(f"共 {len(VIEWS)} 个地点", html)
            self.assertIn('id="weixue-hhu"', html)
            self.assertIn('id="weixue-rocks"', html)
            self.assertIn('href="yingcai.html"',html)
            route=(folder/'yingcai.html').read_text('utf8')
            self.assertNotIn('/*view-data*/',route)
            self.assertIn('yingcai-stairs',route)
            self.assertIn('yingcai-corridor',route)
            self.assertIn('仅供外部定位',html)

    def test_launchers(self):
        for name, mode in [("日景","Day"),("暮景","Evening"),("夜景","Night"),("编辑器","Editor")]:
            command = (HERE / ("全校" + name + ".cmd")).read_text("ascii")
            self.assertIn("-Campus -Mode " + mode, command)
        config = (HERE / "Config/DefaultInput.ini").read_text("utf8")
        for key in ("Tab", "F8", "F9", "F10"):
            self.assertIn("+DebugExecBindings=(Key=" + key + ",", config)
