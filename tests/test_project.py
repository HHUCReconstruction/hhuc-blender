"""Fast tests for the assembler and area boundaries. No Blender is needed."""

import contextlib
import io
import json
import math
import symtable
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import build
from tools.layout import AREAS, NAMES, ROOT, STEPS, check_code, layout, read_json


class ProjectTests(unittest.TestCase):
    def test_library_exhibition(self):
        manifest = read_json("areas/library/area.json")
        prints = {name for name in manifest["inputs"] if name.startswith("rooms/inputs/prints/")}
        self.assertEqual(prints, {f"rooms/inputs/prints/{i:02}.jpg" for i in range(1, 25)})
        self.assertEqual(len({manifest["inputs"][p] for p in prints}), 24)
        index = layout("library")
        self.assertTrue(all(Path("library_rooms/prints", Path(p).name) in index for p in prints))
        self.assertFalse(any("demo" in src.relative_to(ROOT).parts for src in index.values()))

    def test_baseline(self):
        self.assertEqual(len(NAMES), len(set(NAMES)))
        self.assertEqual(NAMES[0], "foundation")
        self.assertEqual(NAMES[-1], "boundary")
        baseline = read_json("assembly/baseline.json")
        self.assertEqual(sum(s["object_delta"] for s in STEPS), baseline["objects"])

    def test_area_contracts(self):
        self.assertEqual(AREAS, {p.parent.name for p in (ROOT / "areas").glob("*/area.json")})
        index = layout()
        for stage in NAMES:
            name = "campus20" if stage == "boundary" else "run"
            self.assertIn(Path(stage, name + ".py"), index)
        for zone in sorted(AREAS):
            self.assertTrue(read_json(f"areas/{zone}/area.json")["parts"])

    def test_photo_review_shared_names(self):
        # All run_part calls share a namespace. A module-level loop variable
        # can replace a helper that a completely different area needs later.
        index = layout()
        helpers = {name for name in dir(math) if not name.startswith("_")}
        geometry = index[Path("core/geometry.py")]
        symbols = symtable.symtable(geometry.read_text("utf8"), str(geometry), "exec")
        helpers.update(s.get_name() for s in symbols.get_symbols() if s.is_namespace())
        for dest, src in index.items():
            if dest.parts[0] != "photo_review" or dest.suffix != ".py":
                continue
            with self.subTest(module=src.name):
                symbols = symtable.symtable(src.read_text("utf8"), str(src), "exec")
                bound = {s.get_name() for s in symbols.get_symbols() if s.is_assigned()}
                self.assertEqual(helpers & bound, set())

    def test_illegal_dependencies(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "foreign.py"
            component = Path("core/east_gate/gate_drainage.py")
            for code in ('component("east_gate/gate_drainage")', 'exec("a=1")', 'component("missing")'):
                source.write_text(code, "utf8")
                with self.assertRaises(ValueError):
                    check_code(source, Path("academic/foreign.py"), {component: source})

    def test_interruption_and_resume(self):
        # Simulate the process boundary. Validate the previous file at every step.
        counts = {}
        count = 0
        for spec in STEPS:
            count += spec["object_delta"]
            counts[spec["name"]] = count
        executed = []

        def fake_blender(binary, stage, mode, env, threads, logs):
            i = NAMES.index(stage.name)
            if i:
                self.assertTrue((stage.parent / NAMES[i - 1] / "checkpoint.blend").exists())
            executed.append(stage.name)
            if len(executed) == 4:
                raise RuntimeError("simulated failure")
            proof = stage / "proof"
            result = {"objects": counts[stage.name]}
            (proof / f"{mode}-stats.json").write_text(json.dumps(result), "utf8")
            if mode == "make":
                (proof / "changes.json").write_text("{}", "utf8")
                (stage / "HHUC.blend").touch()
            elif mode == "save":
                (stage / "checkpoint.blend").touch()
            return result

        with (
            tempfile.TemporaryDirectory() as tmp,
            patch.object(build, "check", return_value={}),
            patch.object(build, "setup_env", return_value={}),
            patch.object(build, "execute", side_effect=fake_blender),
            patch.object(sys, "argv", ["build", "--output", tmp, "--blender", sys.executable]),
            contextlib.redirect_stdout(io.StringIO()),
        ):
            with self.assertRaisesRegex(RuntimeError, "simulated failure"):
                build.main()
            self.assertTrue((Path(tmp) / ".progress.json").exists())
            sys.argv.append("--resume")
            build.main()
            self.assertEqual(executed, NAMES[:4] + NAMES[3:] + ["boundary"])
            self.assertEqual([p.name for p in Path(tmp).rglob("*.blend")], ["HHUC.blend"])
            self.assertFalse((Path(tmp) / ".progress.json").exists())


if __name__ == "__main__":
    unittest.main()
