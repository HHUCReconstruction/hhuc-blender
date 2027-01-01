"""Keep the game presets in step with the Blender leaf cohorts."""
import ast
import hashlib
import runpy
import sys
import unittest
from unittest.mock import patch
from types import SimpleNamespace

from tools.layout import ROOT


class Slot(dict):
    def set_scalar_parameter_value(self, key, value):
        self[key] = value


class AvenueSeasons(unittest.TestCase):
    def setUp(self):
        with patch.dict(sys.modules, {"unreal": object()}):
            self.controller = runpy.run_path(str(ROOT / "demo/unreal/roam/hhuc_roam.py"))["SquareSeasons"](None)

    def test_blender_timings_and_ue_presets(self):
        source = (ROOT / "areas/avenues/photo/plane_seasons.py").read_text("utf8")
        assignment = next(n for n in ast.parse(source).body if isinstance(n,ast.Assign)
                          and n.targets[0].id == "PLANE_PHASES")
        c = self.controller
        timings = tuple(row[:3] for row in ast.literal_eval(assignment.value))
        self.assertEqual(c.plane_phases, timings)
        c.overrides["Q0"] = Slot()
        c.planes = {i:Slot() for i in range(8)}
        self.assertIn(2.68, dict(c.choices))
        for s, expected in ((1.,8),(2.08,8),(2.38,8),(2.68,3),(3.,0),(3.82,0),(0.,0),
                            (.06,2),(.12,4),(.17,6),(.42,8),(4.,0),(1.,8)):
            c.apply(s)
            self.assertEqual(sum(x['LeafCoverage'] for x in c.planes.values()), expected)
            for i,(bud,onset,drop) in enumerate(timings):
                values = c.planes[i]
                self.assertEqual(values['LeafCoverage'],float(bud <= s <= drop))
                self.assertAlmostEqual(values['LeafTurn'],max(0.,min(1.,(s-onset)*3.52)))
                self.assertAlmostEqual(values['LeafBud'],max(0.,min(1.,(.60-s)*2.65)))
                if s == 1.:
                    self.assertAlmostEqual(values['LeafBackWeight'],.47)

    def test_bind_only_instance_leaf_slots_and_share_across_crowns(self):
        def asset(name):
            key = "MI_" + hashlib.sha1(name.encode("utf8")).hexdigest()[:14]
            return SimpleNamespace(get_name=lambda: key)

        class Component:
            def __init__(self):
                self.materials = [wood, asset("若水路 · 梧桐叶色 00"), west]

            def get_materials(self):
                return self.materials

            def create_dynamic_material_instance(self, idx, parent):
                self.materials[idx] = Slot()
                return self.materials[idx]

            def set_material(self, idx, material):
                self.materials[idx] = material

            def get_component_by_class(self, cls):
                return self

        wood, west = asset("枝干"), asset("行道 · 盛夏叶色 00")
        first, second = Component(), Component()
        def query(pc, tag):
            self.assertEqual(tag, "HHUC_AvenueCrown")
            return [first, second]
        fake = SimpleNamespace(GameplayStatics=SimpleNamespace(get_all_actors_with_tag=query),
                               InstancedStaticMeshComponent=Component,log=lambda message: None)
        c = self.controller
        with patch.dict(c.bind_planes.__globals__, {"u":fake}):
            c.bind_planes()
        for comp in (first, second):
            self.assertIs(comp.materials[0], wood)
            self.assertIs(comp.materials[1], c.planes[0])
            self.assertIs(comp.materials[2], west)
