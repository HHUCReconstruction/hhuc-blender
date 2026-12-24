"""The public gallery must be reproducible without the private photo archive."""

import ast
from html.parser import HTMLParser
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class Gallery(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = set()
        self.links = set()
        self.anchors = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.anchors.add("#" + attrs["id"])
        if tag == "img":
            self.images.add(attrs["src"])
        if tag == "a":
            self.links.add(attrs["href"])


class LibraryGalleryTests(unittest.TestCase):
    def test_gallery_matches_renderer(self):
        # Read the presets without importing Blender into ordinary Python.
        tree = ast.parse((ROOT / "demo/library.py").read_text("utf8"))
        presets = {
            node.targets[0].id: ast.literal_eval(node.value)
            for node in tree.body
            if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)
            and node.targets[0].id in {"VIEWS", "COMPARISONS"}
        }
        views, pairs = presets["VIEWS"], presets["COMPARISONS"]
        self.assertLessEqual(pairs.keys(), views.keys())
        expected = {f"renders/library-{key}.jpg" for key in views}
        expected.update(f"renders/library-comparison/library-{key}.jpg" for key in pairs)
        gallery = Gallery()
        gallery.feed((ROOT / "docs/library.html").read_text("utf8"))
        self.assertEqual(gallery.images, expected)
        self.assertLessEqual(gallery.images, gallery.links)
        for url in gallery.links:
            if url.startswith("#"):
                self.assertIn(url, gallery.anchors)
            else:
                path = (ROOT / "docs" / url).resolve()
                self.assertTrue(path.is_relative_to(ROOT) and path.is_file(), url)
