"""Compare the blossom windows used by the Blender and Unreal assemblies."""
import ast
from pathlib import Path
import runpy
import sys
import unittest
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "areas/sakura/photo"


def tables():
    tree = ast.parse((SOURCE / "grove_trees.py").read_text("utf8"))
    return {node.targets[0].id:ast.literal_eval(node.value)
            for node in tree.body if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name)}


class SakuraTest(unittest.TestCase):
    def test_survey(self):
        survey = runpy.run_path(str(SOURCE / "grove_register.py"))
        inner = survey["GROVE_INNER"]
        edge = [r for _, sector in survey["GROVE_EDGE"] for r in sector]
        self.assertEqual([r[0] for r in (*inner,*edge)], list(range(1,134)))
        self.assertFalse({25,29}.intersection(survey["GROVE_ROOTS"]))
        second = tables()["GROVE_SECOND"]
        habits = {r[0]:r[1] for r in inner}
        self.assertEqual(set(second),{i for i,h in habits.items() if h not in "WH"})
        for slot, target in second.items():
            self.assertEqual(habits[target], "W" if slot<=40 else "H")
        for _,_,h,x,y,fork,*_,refs in inner:
            self.assertGreater(h,fork)
            self.assertGreater(min(x,y),0)
            self.assertGreaterEqual(len(refs.split()),3)

    def test_blossom_shadows(self):
        lod = runpy.run_path(str(ROOT / "demo/unreal/blossom_lod.py"))
        cast = lod["cast_sprig_shadow"]
        def projects(name, group="prototype"):
            return cast({"instances":[{"group":group, "name":name}]})
        for species,count in (("早樱",8),("海棠",5)):
            self.assertEqual(sum(projects(f"{species} · 花枝 {i:02d}盛花") for i in range(count)),1)
            sprays = [{"instances":[{"group":"prototype","name":f"{species} · 花枝 {i:02d}盛花"}]}
                      for i in range(count)]
            distant = [s for s in sprays if lod["keep_petal_area"](s)]
            self.assertEqual(len(distant),count//2)
            self.assertFalse(any(cast(s) for s in distant))
        self.assertTrue(projects("醉花樱 · 早樱 29 主干","150"))
        self.assertTrue(projects("西园 · 海棠花枝"))

    def test_cycle(self):
        with patch.dict(sys.modules, {"unreal":object()}):
            module = runpy.run_path(str(ROOT / "demo/unreal/roam/hhuc_roam.py"))
        controller = module["SquareSeasons"](None)
        self.assertEqual(controller.grove_windows,tables()["GROVE_WINDOWS"])
        actors = {k:Mock() for k in controller.grove_windows}
        controller.grove = {k:[actor] for k,actor in actors.items()}
        controller.overrides = {key:Mock() for key in ("J0","J1","B0","B1","Q1","C0")}
        for season, expected in [
            (.06, {"White","WhiteLate","Violets"}),
            (.12, set(actors)),
            (.17, {"Pink","PinkLate","WhiteLate","Violets","Litter"}),
            (.42, {"Violets"}), (1.,set()), (2.38,set()), (3.,set()), (3.82,set())
        ]:
            controller.apply(season)
            visible = {k for k,a in actors.items() if not a.set_actor_hidden_in_game.call_args.args[0]}
            self.assertEqual(visible,expected)
            level = {k:m.set_scalar_parameter_value.call_args.args[1] for k,m in controller.overrides.items()}
            if season==.06:
                self.assertEqual(level["J1"],0.)
                self.assertGreater(level["Q1"],level["B1"])
            if season==.12:
                self.assertLess(max(level["B0"],level["B1"]),.255)
            if season==.17:
                self.assertLess(level["B0"],.255)
                self.assertGreater(level["B1"],.255)
            if season==1.:
                self.assertEqual(set(level.values()),{1.})
            if season==3.:
                self.assertEqual({k for k,v in level.items() if v},{"C0"})
