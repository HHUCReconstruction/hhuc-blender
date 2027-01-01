"""Check replacement data rather than trusting filenames or where an image was found."""

import hashlib
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import zipfile

from tools.verify_photo_inputs import (
    GEOMETRY_ONLY, PRINTS, RASTERS, ROOT, active, digest, inventory, pending_prints,
    portable, retired_views, verify_media_paths, verify_packed, views,
)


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

    def test_packed_inventory(self):
        def packed(name, content):
            part = SimpleNamespace(filepath="//" + name, packed_file=SimpleNamespace(data=content))
            return SimpleNamespace(name=name, filepath_raw=part.filepath, source="FILE",
                                   packed_file=part.packed_file, packed_files=[part])

        inputs = active(inventory()).keys() | pending_prints().keys()
        images = [packed(p.name, p.read_bytes()) for p in sorted(inputs)
                  if p.suffix in RASTERS and p not in GEOMETRY_ONLY]
        data = SimpleNamespace(images=images, fonts=[], texts={}, libraries=[], scenes=[],
                               movieclips=[], screens=[], user_map=lambda: {})
        with self.assertRaisesRegex(AssertionError, "Missing pending print notice"):
            verify_packed(data)
        note = SimpleNamespace(as_string=lambda: "24 幅摄影展板待本人确认，暂缓分发。")
        data.texts["00 阅读 | 校园模型"] = note
        verify_packed(data)
        images.append(next(image for image in images if image.name == "01.jpg"))
        with self.assertRaisesRegex(AssertionError, "Duplicate campus image"):
            verify_packed(data)
        images.pop()
        output = SimpleNamespace(source="GENERATED", filepath_raw="/example/output.png", packed_file=None)
        images.append(output)
        with self.assertRaisesRegex(AssertionError, "Local image output"):
            verify_packed(data)
        images.pop()
        for source in ("MOVIE", "TILED", "SEQUENCE"):
            images.append(SimpleNamespace(name="external", source=source, packed_file=None))
            with self.assertRaisesRegex(AssertionError, "External image"):
                verify_packed(data)
            images.pop()
        saved = images.pop()
        with self.assertRaisesRegex(AssertionError, "missing packed"):
            verify_packed(data)
        images.append(packed(saved.name, b"replaced"))
        with self.assertRaisesRegex(AssertionError, "Unexpected packed data"):
            verify_packed(data)
        images[-1] = saved
        with self.assertRaisesRegex(AssertionError, "Nonportable embedded"):
            saved.packed_files[0].filepath = "//directory/" + saved.name
            verify_packed(data)
        saved.packed_files[0].filepath = saved.filepath_raw
        images.append(packed("extra.jpg", b"unreviewed"))
        with self.assertRaisesRegex(AssertionError, "unclassified"):
            verify_packed(data)
        # A previously published preview must not pass as a generated texture after a rename.
        preview = b"\x89PNG\r\n\x1a\nfixture"
        images[-1] = packed("DN_panels_D.png", preview)
        with patch("tools.verify_photo_inputs.retired_views",
                   return_value={hashlib.sha256(preview).hexdigest(): len(preview)}):
            with self.assertRaisesRegex(AssertionError, "Retired image"):
                verify_packed(data)
        for path in GEOMETRY_ONLY:
            images[-1] = packed("renamed.png", path.read_bytes())
            with self.assertRaisesRegex(AssertionError, "construction mask"):
                verify_packed(data)

    def test_media_outside_image_blocks(self):
        params = SimpleNamespace(directory=b"/example/project/")
        browser = SimpleNamespace(type="FILE_BROWSER", params=params)
        screen = SimpleNamespace(areas=[SimpleNamespace(spaces=[browser])])
        data = SimpleNamespace(libraries=[], scenes=[], movieclips=["clip"], screens=[screen])
        with self.assertRaisesRegex(AssertionError, "video footage"):
            verify_media_paths(data)
        data.movieclips.clear()
        with self.assertRaisesRegex(AssertionError, "file browser directory"):
            verify_media_paths(data)
        params.directory = b"//"
        verify_media_paths(data)
        data.libraries.append("external.blend")
        with self.assertRaisesRegex(AssertionError, "External Blender library"):
            verify_media_paths(data)

    def test_sequencer_footage(self):
        editor = SimpleNamespace(strips_all=[SimpleNamespace(type="META")])
        data = SimpleNamespace(libraries=[], movieclips=[], screens=[],
                               scenes=[SimpleNamespace(sequence_editor=None), SimpleNamespace(sequence_editor=editor)])
        verify_media_paths(data)
        for kind in ("IMAGE", "MOVIE", "MOVIECLIP"):
            editor.strips_all.append(SimpleNamespace(type=kind))
            with self.assertRaisesRegex(AssertionError, "sequencer footage"):
                verify_media_paths(data)
            editor.strips_all.pop()

    def test_no_retired_images_or_extra_copies_of_pending_prints(self):
        retired = {row["retired_sha256"]: int(row["retired_bytes"])
                   for row in inventory() if row["retired_sha256"]}
        retired.update(retired_views())
        for sha in retired:
            self.assertRegex(sha, r"^[0-9a-f]{64}$")
        pending = pending_prints()
        originals = {sha: p for p, sha in pending.items()}
        sizes = set(retired.values()) | {p.stat().st_size for p in pending}
        for folder in ("areas", "shared", "assets", "docs", "demo"):
            for p in (ROOT / folder).rglob("*"):
                if p.is_file() and p.stat().st_size in sizes:
                    sha = digest(p)
                    self.assertNotIn(sha, retired, p.relative_to(ROOT))
                    if sha in originals:
                        self.assertEqual(p, originals[sha], "Extra copy of a pending library print")

    def test_documentation_views(self):
        docs = ROOT / "docs"
        seen = set()
        for row in views():
            render = Path(row["render"])
            self.assertEqual(render.name, row["render"])
            self.assertNotIn(render, seen)
            seen.add(render)
            self.assertTrue(row["method"] and row["surface"])
            self.assertNotEqual(digest(docs / "renders" / render), row["retired_render_sha256"], render)
            thumb = docs / "thumbs" / render.with_suffix(".jpg")
            if row["thumb"] == "-":
                self.assertEqual(row["retired_thumb_sha256"], "-")
                self.assertFalse(thumb.exists(), thumb)
            else:
                self.assertEqual(row["thumb"], thumb.name)
                self.assertNotEqual(digest(thumb), row["retired_thumb_sha256"], thumb)
        self.assertTrue(seen)

    def test_replacement_metadata(self):
        sources = active(r for r in inventory() if r["status"] in {"重绘", "模型渲染"})
        targets = list(sources)
        for row in views():
            targets.append(ROOT / "docs/renders" / row["render"])
            if row["thumb"] != "-":
                targets.append(ROOT / "docs/thumbs" / row["thumb"])
        for path in targets:
            with self.subTest(path=path.relative_to(ROOT)):
                data = path.read_bytes()
                if path.suffix == ".jpg":
                    # APP1 (EXIF/XMP), APP13 (IPTC) and COM may also occur between scans.
                    self.assertTrue(data.startswith(b"\xff\xd8") and data.endswith(b"\xff\xd9"))
                    self.assertGreater(data.find(b"\xff\xda"), 0)
                    self.assertEqual(data.count(b"\xff\xd9"), 1)
                    self.assertFalse(any(tag in data for tag in (b"\xff\xe1", b"\xff\xed", b"\xff\xfe")))
                else:
                    self.assertTrue(data.startswith(b"\x89PNG\r\n\x1a\n"))
                    offset = 8
                    while offset < len(data):
                        name = data[offset + 4:offset + 8]
                        self.assertNotIn(name, (b"eXIf", b"tEXt", b"iTXt", b"zTXt"))
                        offset += int.from_bytes(data[offset:offset + 4], "big") + 12
                        if name == b"IEND":
                            break
                    self.assertEqual(offset, len(data))
                    self.assertTrue(data.endswith(b"IEND\xae\x42\x60\x82"))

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
