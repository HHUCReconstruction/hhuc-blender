import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from tools.references.__main__ import main
from tools.references import changes, intake
from tools.references.editor import generate, merge
from tools.references.intake import public, scan, update
from tools.references.places import locate
from tools.references.query import check, load, MAP, PUBLIC
from tools.references.media import asset_id, digest, Files


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.library = self.root / "raw"
        self.library.mkdir()
        self.index = self.root / changes.INDEX
        self.index.parent.mkdir()
        (self.root / changes.MAP).write_bytes(MAP.read_bytes())
        self.data = json.loads(PUBLIC.read_bytes())
        self.data.update(media=[], poses=[])
        self.save()
        replacement = patch.object(changes, "ROOT", self.root)
        replacement.start()
        self.addCleanup(replacement.stop)
        changes.at.cache_clear()
        self.addCleanup(changes.at.cache_clear)

    def save(self):
        self.index.write_text(json.dumps(self.data), encoding="utf8")

    def commit(self):
        self.save()
        changes.git("add", "references")
        changes.git("commit", "-qm", "fixture")
        return changes.revision("HEAD")

    def test_cli_batch_roundtrip(self):
        batch = self.root / "batch"
        (self.library / "west.jpg").write_bytes(b"fixture")
        with patch.object(intake, "PUBLIC", self.index):
            self.assertEqual(
                main(["import", str(self.library), "--out", str(batch)]), 0
            )
            self.assertTrue((batch / "index.html").is_file())
            delta = self.root / "delta.json"
            delta.write_text(
                json.dumps(
                    dict(
                        schema="hhuc-reference-review-1",
                        version=digest(batch / "incoming.json"),
                        base={"sha256": self.data["frame"]["campus_jpg_sha256"]},
                        rows=[
                            dict(
                                path="west.jpg", x=0.1, y=0.4, angle=90, note="private"
                            )
                        ],
                    )
                ),
                encoding="utf8",
            )
            self.assertEqual(
                main(["import", "--finish", str(delta), "--out", str(batch)]), 0
            )
            raw = self.index.read_text(encoding="utf8")
            self.assertNotIn("private", raw)
            self.assertEqual(json.loads(raw)["media"][0]["asset"]["path"], "west.jpg")
            self.assertEqual(json.loads(raw)["poses"][0]["angle"], 90)

    def test_incremental(self):
        changes.git("init", "-q")
        changes.git("config", "user.name", "Fixture")
        changes.git("config", "user.email", "test@example.invalid")
        changes.git("config", "commit.gpgsign", "false")
        initial = self.commit()
        m = dict(
            asset_id="test1",
            asset=dict(path="a.jpg"),
            pose=None,
            camera_ref=None,
            subject_refs=["east"],
            basis="reviewed",
        )
        self.data["media"].append(m)
        first = self.commit()
        self.assertEqual(
            changes.queue(area="east_gate")["pending"][0]["action"], "added"
        )
        changes.mark("east_gate", first)
        self.commit()
        self.assertFalse(changes.queue(area="east_gate")["pending"])
        m["subject_refs"] = ["houde"]
        second = self.commit()
        change = changes.queue(area="east_gate")["pending"][0]
        self.assertEqual(change["areas"], ["east_gate", "houde"])
        self.assertEqual(change["before"]["subject"], ["east"])
        self.assertEqual(change["after"]["subject"], ["houde"])
        self.assertRaises(ValueError, changes.mark, "east_gate", first)
        changes.mark("houde", second)
        self.commit()
        self.assertTrue(changes.queue(area="east_gate")["pending"])
        self.assertFalse(changes.queue(area="houde")["pending"])
        m["details"] = ["玻璃"]
        self.commit()
        self.assertEqual(
            changes.queue(area="houde")["pending"][0]["fields"], ["details"]
        )
        self.data["media"] = []
        self.commit()
        self.assertEqual(changes.queue(area="houde")["pending"][0]["action"], "removed")
        self.assertFalse(changes.queue(since=initial)["pending"])

    def test_unreviewed_moves(self):
        changes.git("init", "-q")
        for k, v in (
            ("user.name", "Fixture"),
            ("user.email", "test@example.invalid"),
            ("commit.gpgsign", "false"),
        ):
            changes.git("config", k, v)
        self.commit()
        m = dict(
            asset_id="a-1",
            asset=dict(path="x.jpg"),
            pose=None,
            camera_ref=None,
            subject_refs=["east"],
            basis="reviewed",
        )
        self.data["media"].append(m)
        self.commit()
        m["subject_refs"] = ["houde"]
        self.commit()
        for area in ("east_gate", "houde"):
            (e,) = changes.queue(area=area)["pending"]
            self.assertEqual(
                (e["action"], e["before"]["subject"], e["after"]["subject"]),
                ("changed", ["east"], ["houde"]),
            )
        m["subject_refs"] = ["weixue"]
        self.commit()
        m["details"] = ["楼梯"]
        self.commit()
        for area, before in (("east_gate", "east"), ("houde", "houde")):
            (e,) = changes.queue(area=area)["pending"]
            self.assertEqual(e["before"]["subject"], [before])
            self.assertEqual(e["after"]["subject"], ["weixue"])
        self.data["media"].clear()
        self.commit()
        for area in ("east_gate", "houde", "weixue"):
            (e,) = changes.queue(area=area)["pending"]
            self.assertEqual(e["action"], "removed")

    def test_dedup_and_replacement(self):
        a = self.library / "a.jpg"
        a.write_bytes(b"one")
        b = self.library / "copy.jpg"
        b.write_bytes(a.read_bytes())
        self.data, report = scan(self.library, self.index)
        self.assertEqual(sorted(r[0] for r in report), ["duplicate", "new"])
        self.save()
        uid = self.data["media"][0]["asset_id"]
        self.assertEqual(uid, asset_id(digest(b)))
        a.write_bytes(b"two")
        self.assertEqual(
            Files(self.library).find(dict(path="a.jpg"), uid)["status"], "mismatch"
        )
        self.assertIn(("conflict", "a.jpg"), scan(self.library, self.index)[1])
        b.unlink()
        a.rename(self.library / "b.jpg")
        self.assertEqual(len(scan(self.library, self.index)[0]["media"]), 2)

    def test_patch_and_private_fields(self):
        (self.library / "图片.jpg").write_bytes(b"file")
        incoming, _ = scan(self.library, self.index)
        path = self.root / "incoming.json"
        path.write_text(json.dumps(incoming), encoding="utf8")
        self.assertFalse(public(check(path))["media"])
        row = dict(
            path="图片.jpg",
            camera_ref="pond",
            subject_refs=["housing"],
            candidate_refs=["d15"],
            details=["阳台"],
            x=None,
            y=None,
            angle=None,
            note="secret",
        )
        patch_data = dict(
            version=digest(path),
            schema="hhuc-reference-review-1",
            base=dict(sha256=incoming["frame"]["campus_jpg_sha256"]),
            rows=[row],
        )
        data = merge(path, patch_data)
        output = public(load(json.loads(MAP.read_bytes()), data))
        self.assertNotIn("secret", json.dumps(output))
        self.assertEqual(output["media"][0]["candidate_refs"], ["d15"])
        row["subject_refs"] = ["d15"]
        self.assertRaises(ValueError, merge, path, patch_data)
        row["subject_refs"] = ["bad-id"]
        self.assertRaises(ValueError, merge, path, patch_data)

    def test_stale_and_minimal_diff(self):
        self.assertEqual(
            json.dumps(public(check(PUBLIC)), ensure_ascii=False, indent=2) + "\n",
            PUBLIC.read_text(encoding="utf8"),
        )
        candidate = self.root / "candidate.json"
        candidate.write_text(json.dumps(dict(source_digest=digest(self.index))))
        self.index.write_bytes(self.index.read_bytes() + b" ")
        with patch.object(intake, "PUBLIC", self.index):
            self.assertRaises(ValueError, update, candidate, self.data)

    def test_locations(self):
        data = check()
        for f in data["features"] + data["places"]:
            record = locate(data, f["name"])
            self.assertEqual(record["id"], f["id"])
            self.assertEqual(len(record["bounds"]), 4)
        self.assertRaises(ValueError, locate, data, "南翼")
        self.assertEqual(locate(data, "文学楼")["name"], "为学楼")
        self.assertEqual(locate(data, "若水路东门段")["folder"], "areas/avenues/")

    def test_same_area_and_pose_change(self):
        old = json.loads(PUBLIC.read_bytes())

        def snapshot():
            return changes.snapshot(
                load(json.loads(MAP.read_bytes()), json.loads(json.dumps(old)))
            )

        before = snapshot()
        m = next(m for m in old["media"] if m["asset"]["path"] == "P1046066.jpg")
        m["subject_refs"] = ["d11"]
        m["candidate_refs"] = []
        pose = next(p for p in old["poses"] if p["id"] == m["pose"])
        pose["angle"] = (pose["angle"] + 90) % 360
        events = list(changes.compare(before, snapshot()))
        event = next(e for e in events if e["asset_id"] == m["asset_id"])
        self.assertTrue({"subject", "candidate", "pose"}.issubset(event["fields"]))
        self.assertIn("housing", event["areas"])
        self.assertTrue(any(e["file"] == "P1046069.mov" for e in events))


@unittest.skipUnless(
    os.getenv("HHUC_BROWSER_TEST") == "1", "optional Chromium smoke test"
)
class Editor(unittest.TestCase):
    def test_storage_fallback(self):
        from playwright.sync_api import sync_playwright

        with tempfile.TemporaryDirectory() as folder, sync_playwright() as pw:
            root = Path(folder).resolve()
            media = root / "example.jpg"
            media.write_bytes(b"fixture")
            catalog = json.loads(PUBLIC.read_bytes())
            row = next(m for m in catalog["media"] if m["pose"] and m["subject_refs"])
            row.update(asset={"path": media.name}, asset_id=asset_id(digest(media)))
            catalog["media"] = [row]
            src = root / "incoming.json"
            src.write_text(json.dumps(catalog), encoding="utf8")
            page_path = root / "editor.html"
            generate(root, page_path, src)
            browser = pw.chromium.launch(executable_path=os.getenv("HHUC_CHROMIUM"))
            try:
                for init in [
                    "Object.defineProperty(window,'localStorage',{get(){throw Error('disabled')}})",
                    "Storage.prototype.getItem=()=>'{broken'",
                ]:
                    page = browser.new_page()
                    errors = []
                    page.on("pageerror", lambda e: errors.append(str(e)))
                    page.add_init_script(init)
                    page.goto(page_path.as_uri())
                    self.assertEqual(page.evaluate("exportData().rows"), [])
                    page.fill("#note", "offline")
                    with page.expect_download() as saved:
                        page.click("#save")
                    patch = json.loads(saved.value.path().read_bytes())
                    (changed,) = patch["rows"]
                    self.assertEqual(changed["note"], "offline")
                    self.assertEqual(changed["subject_refs"], row["subject_refs"])
                    self.assertEqual(errors, [])
                    page.close()
            finally:
                browser.close()
