"""Cross-check spring plant visibility in Blender and UE without loading either editor."""
import ast
from pathlib import Path
import runpy
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


def literal(path, name):
    nodes = ast.parse((ROOT/path).read_text(encoding='utf8')).body
    return next(ast.literal_eval(n.value) for n in nodes if isinstance(n,ast.Assign)
                and isinstance(n.targets[0],ast.Name) and n.targets[0].id==name)


class Slot(dict):
    def set_scalar_parameter_value(self, name, value):
        self[name] = value


class QiushiSeasonTest(unittest.TestCase):
    def setUp(self):
        with patch.dict(sys.modules, {"unreal": object()}):
            module=runpy.run_path(str(ROOT/"demo/unreal/roam/hhuc_roam.py"))
        self.seasons=module["SquareSeasons"](None)
        self.seasons.overrides={k:Slot() for k in ("Q0","Q1","Y0","Y1","E0")}
        self.seasons.herbs={key+'0':Slot() for key in "RWFSI"}

    def test_spring(self):
        curves=literal("areas/ruoshui/photo/square_meadow.py","RS_HERB_CURVES")
        for s,expected in ((3.,''),(3.82,'R'),(.17,'WFS'),(.42,'FSI'),(1.,'F'),(4.,'RS')):
            self.seasons.apply(s)
            active=set()
            for key,slot in self.seasons.herbs.items():
                # These numeric expressions are the Blender Alpha drivers.
                expr=curves[key[0]]
                v=s if s<3. else s-4.
                coverage=eval(expr,{"__builtins__":{}},{"min":min,"s":s,"v":v})
                self.assertAlmostEqual(max(0,min(1,coverage)),slot['FlowerCoverage'])
                if coverage>.255:
                    active.add(key[0])
            self.assertEqual(active,set(expected))

    def test_road(self):
        leaves=self.seasons.overrides
        for s in (1.,2.38,3.,1.):
            self.seasons.apply(s)
            visible={k for k in leaves if leaves[k]["LeafCoverage"]>.255}
            self.assertEqual(visible, {1.:set(leaves),2.38:{"E0","Q1","Y0","Y1"},3.:{"E0"}}[s])

    def test_all_wells(self):
        path="areas/weixue/photo/qiushi.py"
        tags=[v[0] for v in literal(path,"QS_EXISTING").values()]
        tags.extend(v[2] for v in literal(path,"QS_NEW"))
        self.assertEqual(len(tags),len(set(tags)))
        for group,count in (('Q',6),('东',9),('西',9)):
            self.assertEqual(sorted(t for t in tags if t.startswith(group)),
                             [group+'%02d'%i for i in range(1,count+1)])
