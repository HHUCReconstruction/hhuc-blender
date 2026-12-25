"""Check the public Yingcai gallery without Blender or a local photo archive."""

import ast
import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
GALLERY = DOCS / "yingcai.md"
IMAGE_LINK = re.compile(r"\[!\[[^\]]*\]\(([^)]+)\)\]\(([^)]+)\)")


class YingcaiGalleryTests(unittest.TestCase):
    def test_full_gallery(self):
        files = {p.name for p in (DOCS / "renders").glob("yingcai*") if p.is_file()}
        links = IMAGE_LINK.findall(GALLERY.read_text("utf8"))
        self.assertTrue(files)
        self.assertEqual({f"renders/{name}" for name in files}, {url for _, url in links})

    def test_previews_link_to_originals(self):
        for page in (ROOT / "README.md", DOCS / "campus.md", GALLERY):
            links = IMAGE_LINK.findall(page.read_text("utf8"))
            self.assertTrue(links, page)
            for preview, original in links:
                with self.subTest(page=page.name, image=preview):
                    full = page.parent / original
                    self.assertTrue(full.is_file(), original)
                    if "thumbs/" in preview:
                        thumb = page.parent / preview
                        self.assertEqual(thumb.stem, full.stem)
                        with thumb.open("rb") as stream:
                            self.assertEqual(stream.read(3), b"\xff\xd8\xff")

    def test_engine_pairs_use_campus_views(self):
        cameras = json.loads((ROOT / "demo/unreal/roam/CampusViews.json").read_bytes())
        seen = set()
        for row in GALLERY.read_text("utf8").splitlines():
            if "-day-ue.jpg" not in row:
                continue
            left, right = [Path(url).stem for _, url in IMAGE_LINK.findall(row)]
            key = right.removesuffix("-day-ue")
            self.assertIn(key, cameras)
            # The right-hand stone portrait is also shown in the outdoor gallery.
            self.assertEqual(left, "yingcai-stone-side" if key == "yingcai-stone" else key)
            self.assertNotIn(key, seen)
            seen.add(key)
        self.assertTrue(seen)
        self.assertEqual(
            seen,
            {p.name.removesuffix("-day-ue.jpg")
             for p in (DOCS / "renders").glob("yingcai-*-day-ue.jpg")},
        )

    def test_section_presets(self):
        # Only keys are literals. Values include Blender camera rotations.
        tree = ast.parse((ROOT / "demo/yingcai_sections.py").read_text("utf8"))
        cuts = next(node.value for node in tree.body if isinstance(node, ast.Assign)
                    and isinstance(node.targets[0], ast.Name) and node.targets[0].id == "CUTS")
        self.assertTrue(cuts.keys)
        for key in cuts.keys:
            name = ast.literal_eval(key)
            self.assertTrue((DOCS / "renders" / f"yingcai-{name}.jpg").is_file(), name)
