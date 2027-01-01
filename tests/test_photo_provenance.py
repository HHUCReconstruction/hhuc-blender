"""Check replacement data rather than trusting filenames or where an image was found."""

import hashlib
import unittest
import zipfile

from tools.verify_photo_inputs import ROOT, PRINTS, RASTERS, active, digest, inventory, pending_prints, portable


class PhotoProvenanceTests(unittest.TestCase):
    def test_audited_inputs(self):
        rows = inventory()
        self.assertEqual(len(rows), len({row["baseline"] for row in rows}))
        expected = active(rows)
        self.assertEqual(len(expected), sum(row["status"] != "移除" for row in rows))
        self.assertEqual(set(row["status"] for row in rows), {"移除", "保留图稿", "保留几何", "重绘", "模型渲染"})
        for row in rows:
            original = ROOT / row["baseline"]
            if row["renamed_to"] or row["status"] == "移除":
                self.assertFalse(original.exists(), row["baseline"])
            if row["status"] != "保留图稿":
                self.assertTrue(row["retired_bytes"] and row["retired_sha256"], row["baseline"])
        actual = {
            p for folder in ("areas", "shared") for p in (ROOT / folder).rglob("*")
            if p.suffix.lower() in RASTERS and p.is_file()
        }
        self.assertEqual(actual, {p for p in expected if p.suffix in RASTERS} | pending_prints().keys())
        for p, sha in expected.items():
            self.assertEqual(digest(p), sha, p.relative_to(ROOT))
        with zipfile.ZipFile(ROOT / "areas/sakura/inputs/proof/inscription.npz") as stone:
            self.assertEqual(stone.namelist(), ["depth.npy"])

    def test_retired_bytes_not_reintroduced(self):
        retired = {row["retired_sha256"]: int(row["retired_bytes"])
                   for row in inventory() if row["retired_sha256"]}
        sizes = set(retired.values())
        for folder in ("areas", "shared", "assets", "docs", "demo"):
            for p in (ROOT / folder).rglob("*"):
                if p.is_file() and p.stat().st_size in sizes:
                    self.assertNotIn(digest(p), retired, p.relative_to(ROOT))

    def test_packed_paths(self):
        self.assertTrue(portable("//clockpanel.jpg"))
        for path in ("", "//", "//..", "a.jpg", "/tmp/a.jpg", "//a/b.jpg", r"//a\b.jpg", "//D:foo.jpg"):
            self.assertFalse(portable(path), path)

    def test_library_pending_review(self):
        prints = pending_prints()
        self.assertEqual(set(prints), {PRINTS / f"{i:02}.jpg" for i in range(1, 25)})
        self.assertEqual(prints, {p: digest(p) for p in prints})
        checksums = "".join(prints[p] for p in sorted(prints))
        self.assertEqual(
            hashlib.sha256(checksums.encode("ascii")).hexdigest(),
            "2b6eb7a802e18a84b4099484860a63f11e5a044c8a6f710fb03867e8226aadaa",
            "4195533 prints are pending photographer confirmation and full pedestrian masking",
        )
