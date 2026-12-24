import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from tools.references.editor import merge
from tools.references.intake import public
from tools.references.media import Files, key
from tools.references.places import locate, select, validate
from tools.references.query import check, search, ROOT, PUBLIC


class Interface(unittest.TestCase):
    def test_cli(self):
        def run(*args):
            p = subprocess.run(
                [sys.executable, "-m", "tools.references", *args],
                cwd=ROOT,
                capture_output=True,
            )
            self.assertEqual(p.returncode, 0, p.stderr)
            return json.loads(p.stdout)

        self.assertTrue(run("check")["ok"])
        self.assertEqual(run("locate", "海苑池塘")["id"], "pond")
        self.assertTrue(run("search", "--subject", "宿舍群", "--json"))

    def test_preserve_aliases(self):
        old = check(PUBLIC)
        validate(old, old)
        for word in ("文学楼", "南翼"):
            data = copy.deepcopy(old)
            f = next(f for f in data["features"] if word in f.get("aliases", []))
            f["aliases"].remove(word)
            with self.assertRaisesRegex(ValueError, "历史别名"):
                validate(data, old)

    def test_evolve(self):
        old = check(PUBLIC)
        data = copy.deepcopy(old)
        features = {f["id"]: f for f in data["features"] + data["places"]}
        f = features["weixue"]
        f["name"] = "新名称"
        self.assertRaises(ValueError, validate, data, old)
        f["aliases"].append("为学楼")
        child = dict(
            id="wx.test",
            name="细分院落",
            parent="weixue",
            kind="building",
            area="weixue",
            xy=[[1, 2], [2, 3], [3, 2]],
        )
        data["features"].append(child)
        features[child["id"]] = child
        self.assertEqual(validate(data, old)["added"], ["wx.test"])
        self.assertEqual(locate(data, "为学楼")["id"], "weixue")
        self.assertIn("wx.test", select(features, "为学楼"))
        self.assertEqual(old["media"], data["media"])
        f["parent"] = "wx.test"
        self.assertRaises(ValueError, validate, data, old)
        del f["parent"]
        data["features"].remove(child)
        self.assertRaises(
            ValueError, validate, data, dict(old, features=old["features"] + [child])
        )


class MapTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "source.json"
        self.data = dict(
            schema="ruoshui-structure-2",
            frame=dict(size=[1600, 1000], campus_jpg_sha256="test"),
            poses=[dict(id="shared", x=0.5, y=0.5, angle=0, direction=[9, 9])],
            media=[
                dict(
                    file=f,
                    asset=dict(path=f),
                    note="",
                    pose="shared",
                    camera_ref="weixue",
                    subject_refs=["hd.lobby"],
                    precision="tentative",
                )
                for f in ("a.jpg", "b.jpg")
            ],
        )
        self.save()
        self.patch = dict(
            schema="hhuc-reference-review-1",
            version=hashlib.sha256(self.path.read_bytes()).hexdigest(),
            base=dict(sha256="test"),
            rows=[dict(path="a.jpg", x=0.5, y=0.5, angle=90, note="east")],
        )

    def save(self):
        self.path.write_text(json.dumps(self.data), encoding="utf8")

    def test_cross_platform(self):
        self.assertEqual(
            key(r"D:\Downloads\校 园\É.JPG"), key("/Volumes/素材/E\u0301.jpg")
        )
        root = self.path.parent.resolve()
        sub = root / "中文 目录"
        sub.mkdir()
        (sub / "A.JPG").write_bytes(b"image")
        (root / "a.raw").write_bytes(b"raw")
        index = Files(root)
        self.assertEqual(
            index.find({"path": "other/a.jpg"})["path"], str(sub / "A.JPG")
        )
        self.assertEqual(index.find({"path": "a.jpeg"})["status"], "missing")
        (root / "a.jpg").write_bytes(b"wrong")
        index = Files(root)
        self.assertEqual(index.find({"path": "a.jpg"})["status"], "ambiguous")
        match = index.find(
            {"path": "a.jpg", "sha256": hashlib.sha256(b"image").hexdigest()}
        )
        self.assertEqual(match["path"], str(sub / "A.JPG"))
        self.assertEqual(match["status"], "verified")

    def test_public(self):
        data = check(PUBLIC)
        self.assertEqual(public(data), json.loads(PUBLIC.read_bytes()))
        self.assertTrue(search(data, "houde", "subject"))
        self.data["media"][0].update(
            note="private", asset={"path": "private/a.jpg", "sha256": "private"}
        )
        self.save()
        self.assertNotIn("private", json.dumps(public(check(self.path))))

    def test_aliases_and_relations(self):
        data = check(PUBLIC)
        for canonical, other in [
            ("pond", "海苑门口的池塘"),
            ("pond", "海苑池塘"),
            ("pond", "池塘"),
            ("houde", "厚德楼"),
            ("housing", "宿舍群"),
            ("d11", "１１ 号楼"),
            ("ruoshui", "若水路"),
        ]:
            self.assertEqual(search(data, canonical), search(data, other))
        self.assertFalse(search(data, "厚德楼", "subject", "6209"))
        self.assertTrue(search(data, "houde.back", "subject", "6209"))
        self.assertTrue(search(data, "厚德楼", text="6209"))
        self.assertFalse(search(data, "卓越楼", "camera", "6209"))
        self.assertTrue(search(data, "卓越楼", text="6209"))
        self.assertTrue(search(data, "若水路东门段", "subject", "水泥"))
        self.assertFalse(search(data, "若水路东门段", "subject", "5112"))
        self.assertTrue(search(data, "海苑池塘", "subject", "6053"))
        self.assertTrue(search(data, text="鸡爪枫"))
        self.assertTrue(search(data, "宿舍群", "subject", "6185"))
        self.assertFalse(search(data, "14号楼", "subject", "6061"))
        self.assertTrue(search(data, "14号楼", "candidate", "6061"))

    def test_precise_and_context(self):
        data = check(PUBLIC)
        rows = search(data, area="东门", text="090347")
        self.assertEqual(rows[0]["matches"], {"context": ["ruoshui.east"]})
        self.assertFalse(search(data, subject="东门", text="090347"))
        self.assertFalse(search(data, area="东门", role="subject", text="090347"))
        self.assertTrue(search(data, subject="若水路", text="090347"))
        self.assertTrue(search(data, subject="东门", text="2047"))
        self.data["media"][0]["camera_ref"] = "ruoshui.east"
        self.save()
        self.assertFalse(search(check(self.path), camera="东门"))
        self.assertTrue(search(check(self.path), camera="若水路"))

    def test_direction(self):
        data = check(PUBLIC)
        rows = search(data, camera="海苑池塘", subject="宿舍群", facing=315)
        self.assertIn("P1046066.jpg", [r["media"]["file"] for r in rows])
        self.assertFalse(search(data, text="6066", facing=90))
        self.assertTrue(search(check(self.path), facing=359, tolerance=2))
        self.assertFalse(search(data, text="090347", facing=0, tolerance=180))

    def test_search(self):
        data = check(self.path)
        self.assertFalse(search(data, "厚德楼", "camera"))
        rows = search(data, "houde", "subject")
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["media"]["precision"], "tentative")
        self.assertEqual(rows[0]["pose"]["direction"], [0, -1])

    def test_split(self):
        self.data = merge(self.path, self.patch)
        self.assertNotIn("features", self.data)
        self.save()
        a, b = search(check(self.path))
        self.assertEqual(a["pose"]["direction"], [1, 0])
        self.assertEqual(b["pose"]["direction"], [0, -1])
        self.assertRaises(ValueError, merge, self.path, self.patch)

    def test_missing_direction(self):
        self.patch["rows"][0]["angle"] = None
        self.data = merge(self.path, self.patch)
        self.save()
        self.assertNotIn("direction", search(check(self.path))[0]["pose"])

    def test_position_without_heading(self):
        self.data["poses"][0].update(x=0.43165, y=0.25669, angle=None)
        self.save()
        data = check(self.path)
        p = search(data, "河苑餐厅", "inside")[0]["pose"]
        for k in ("nearby", "nearest_roads", "blender_xy_est"):
            self.assertTrue(p[k])
        for k in (
            "axis_intersections",
            "off_axis",
            "direction",
            "blender_direction_est",
        ):
            self.assertNotIn(k, p)
        self.assertFalse(search(data, facing=0, tolerance=180))

    def test_invalid(self):
        self.patch["rows"][0]["angle"] = 360
        self.assertRaises(ValueError, merge, self.path, self.patch)
        self.data["media"][0]["asset"]["path"] = "../out"
        self.save()
        self.assertRaises(ValueError, check, self.path)
