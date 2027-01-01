"""Check final road clearance in campus metres, independently of object pivots."""
import sys
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"demo"))
from cameras import WORLD

scene = bpy.context.scene
inv = WORLD.inverted()
objects_near_ground = []
for ob in scene.objects:
    if ob.type!="MESH" or ob.hide_render or not ob.data.polygons:
        continue
    mat = inv @ ob.matrix_world
    bb = np.array([mat@Vector(v) for v in ob.bound_box])
    lo,hi = bb.min(0),bb.max(0)
    if lo[2]<1.90 and hi[2]>.024:
        objects_near_ground.append((ob,lo,hi))

routes = [
    ("操场东南入口",[(-139.8,74.7),(-138.57,79.95),(-136.64,81.65),(-134.56,84.24)],1.30),
    ("跑道东侧",[(-134.56,84.24),(-134.56,176.8),(-136.37,181.2),(-136.37,226.5)],1.57),
    ("球场横路",[(-136.3,182.52),(-40.43,182.52)],1.49),
    ("泳池侧门",[(-47.11,182.46),(-47.11,191.74)],.68),
    ("球场东侧",[(-40.60,86.2),(-40.60,182.51)],1.30),
    # The bath and laundry steps face the road in panorama 41. Follow
    # the actual kerbs through this section, then the canteen frontage.
    ("浴室至河苑",[(-40.63,180.35),(2.9,180.35),(10.4,179.30),(61.74,179.30)],1.62),
    ("西园灰砖路",[(-69.075,55.83),(-69.075,-49.34)],1.32),
    ("礼堂东门",[(24.4,138.61),(62.2,138.61)],2.62),
    ("求是路",[(62.04,123.56),(62.04,181.39)],3.24),
    ("北区路口",[(61.89,149.46),(301.42,149.46)],1.55),
    # The closed gate in panorama 53 divides this lane. Inspect both sides.
    ("北区横道西段",[(61.89,183.32),(182.98,183.58)],1.46),
    ("北区横道东段",[(183.74,183.58),(300.79,183.58)],1.57),
    ("公寓北侧",[(61.89,215.30),(233.91,215.30)],1.50),
    # Go between the pair of removable bollards in panorama 54.
    ("宿舍间南北路",[(177.64,119.4),(177.64,235.2)],1.19),
    ("宿舍西支路南段",[(114.94,125.02),(114.94,176.48)],1.25),
    ("三号楼北口闸机",[(114.94,176.48),(114.94,177.76)],.32),
    ("宿舍西支路北段",[(114.94,177.76),(114.94,207.6)],1.25),
    # Walk between the turnstiles rather than through the reader pedestals.
    ("二号管理站闸机",[(115.37,207.6),(115.37,210.7)],.285),
    ("管理站北段",[(114.94,210.7),(114.94,233.80)],1.25),
    ("宿舍东支路",[(238.60,126.99),(238.60,209.93)],1.21),
    ("工训南侧",[(70.04,-66.62),(194.9,-66.62)],1.54),
    ("南侧花廊",[(-131.4,-49.36),(56.6,-49.36)],.65),
]
def check(name,points,width):
    samples = []
    for a,b in zip(points,points[1:]):
        delta = np.subtract(b,a)
        dist = np.linalg.norm(delta)
        shift = np.array([-delta[1],delta[0]])/dist
        for off in np.linspace(-width,width,5):
            samples.append(np.linspace(a,b,max(2,round(dist*10)))+shift*off)
    xy = np.vstack(samples)
    x,y = xy.T
    h = np.full(len(x),-1.)
    found = np.full(len(x),"",dtype=object)
    for ob,lo,hi in objects_near_ground:
        if hi[0]<x.min() or hi[1]<y.min() or lo[0]>x.max() or lo[1]>y.max():
            continue
        ids = np.flatnonzero((x>=lo[0])&(x<=hi[0])&(y>=lo[1])&(y<=hi[1]))
        mat = ob.matrix_world.inverted() @ WORLD
        back = inv @ ob.matrix_world
        down = mat.to_3x3()@Vector((0,0,-1))
        for j in ids:
            hit,point,_,index = ob.ray_cast(mat@Vector((x[j],y[j],1.9)),down)
            if hit:
                z = (back@point).z
                if z>h[j]:
                    h[j]=z
                    mat_id=ob.data.polygons[index].material_index if 0<=index<len(ob.data.polygons) else -1
                    found[j]=(ob.name,ob.data.materials[mat_id].name if 0<=mat_id<len(ob.data.materials) else "")
    problems = {}
    count = 0
    for j,(pt,k) in enumerate(zip(xy,found)):
        # The canteen also uses the soil material on its individual fallen
        # leaves. Canopy tips above 1.8 m and these leaves are not roadblocks.
        if k and (h[j]>1.8 and "leaves" in k[1] or k[0].startswith("河苑 · 入口道路") and
                  k[1]=="绿地 | 裸土" and .114<h[j]<.125 and pt[1]<183):
            continue
        if k and .024<h[j]<.161 and not any(t in k[1] for t in ("草地","草皮","土壤","干草","树干","裸土","夏草")):
            continue
        count += 1
        problems.setdefault(str(k),(*[round(float(v),2) for v in pt],round(float(h[j]),3)))
    print("CLEARANCE",name,len(x),count,problems,flush=True)
    return len(x),count

# Use the material assigned to the face, including object-level overrides.
# Verify that the rotated porch did not replace the side walk's finish.
side = scene.objects["林带 · 路口树池和停车标线"]
xf = side.matrix_world.inverted() @ WORLD
hit,_,_,face = side.ray_cast(xf@Vector((70.35,43.7,1.)),xf.to_3x3()@Vector((0,0,-1)))
assert hit and side.material_slots[side.data.polygons[face].material_index].name=="铺地 | 刷面"
# A clear centre line is insufficient: test both returns and the entire
# height profile across each of the photographed interfaces.
def profile(labels, points):
    data = []
    for label in labels:
        ob = scene.objects[label]
        mat = ob.matrix_world.inverted() @ WORLD
        data.append((ob,mat,inv @ ob.matrix_world,mat.to_3x3()@Vector((0,0,-1))))
    heights = []
    for x,y in points:
        best = -1.
        for ob,mat,back,down in data:
            hit,p,_,_ = ob.ray_cast(mat@Vector((x,y,.36)),down)
            if hit:
                best = max(best,(back@p).z)
        heights.append(best)
    return np.asarray(heights)


def check_raised_beds():
    # The trees precede the boundary geometry in the assembly order. Compare
    # their roots against the finished beds, not the lower grass beneath.
    for bed, grade, ids in (
        ("西看台临街 · 树池、盲道及人行铺装", .144, (159, 161, 162, 163, 164, 165, 170, 171)),
        ("北二门 · 接坡、过街白线与监控杆", .139, (86,)),
    ):
        for i in ids:
            tree = scene.objects["北区 · 行道树.%03d" % i]
            x, y, z = (inv @ tree.matrix_world).translation
            surface = profile([bed], [(x, y)])[0]
            assert abs(surface - grade) < .002, (tree.name, surface)
            assert 0 < surface - z < .065, (tree.name, z, surface)


def check_returns():
    gate = ["活动中心 · 林荫路沥青、黄网格与嵌平检修井","河苑 · 入口道路、公告栏、落叶与单车"]
    turn = ["北区 · 窄路、泳池周界、后勤院车位和排水","活动中心 · 林荫路、门前网格线与长廊下的排水井"]
    walk = ["南区 · 后巷、小路、屋后围墙和分段压顶","校道与楼群外缘",
            "路网 · 西侧灰砖路","路网 · 西侧灰砖路 · 收边","外缘草地"]
    samples = 0
    for y,sign in ((135.531,-1),(141.689,1)):
        path = [(x,y) for x in np.linspace(56.82,57.50,70)]
        path += [(57.5,y+sign*t) for t in np.linspace(0,.9,91)]
        z = profile(gate,path)
        assert np.max(np.abs(z-.184))<.0003,(y,z.min(),z.max())
        samples += len(z)
    # Probe the junction in both directions, including the former notch.
    cases = [(turn,[(x,y) for x in np.linspace(-47.05,-39.3,389)])
             for y in (180.81,181.57,181.74,182.52,183.5,184.21)]
    cases.extend((turn,[(x,y) for y in np.linspace(176.25,183.5,364)])
                 for x in (-43.37,-42.99,-42.69,-42.52,-41.82))
    cases.extend((walk,[(x,y) for x in np.linspace(-99,-64,1751)])
                 for y in (-50.44,-49.43,-48.37))
    cases.extend((walk,[(x,y) for x in np.linspace(-98,-71,1351)])
                 for y in (-48.12,-47.42,-46.27))
    cases.extend((walk,[(x,y) for y in np.linspace(-51.89,-49.5,121)])
                 for x in (-87.56,-82.58,-76.53,-69.53,-68.02))
    cases.append((walk,[(-69.,y) for y in np.linspace(-49.85,-47.36,126)]))
    for objects,points in cases:
        z = profile(objects,points)
        jump = np.abs(np.diff(z))
        assert z.min()>.024 and jump.max()<.006, (points[jump.argmax()],z.min(),jump.max())
        samples += len(z)
    # Test both grass layers as well as the paving along the entire garden.
    for x in (-70.56,-70.13,-69.51,-68.21,-67.60):
        pts = [(x,y) for y in np.linspace(-48.20,55.89,1042)]
        garden = ["西园 · 池岸与林下连坡","水园 · 林地草坡与花田地表"]
        paving = profile(walk[2:4],pts)
        grass = profile(garden,pts)
        assert np.min(paving)>.070 and np.max(grass-paving)<-.003,(x,np.max(grass-paving))
        samples += len(pts)
    print("VERGE PROFILES",samples,flush=True)


check_raised_beds()
check_returns()
scores = [check(*cfg) for cfg in routes]
print("NETWORK PROBES",np.sum(scores,axis=0).tolist(),flush=True)
assert not sum(n for _,n in scores)
print("ROAD NETWORK VERIFIED",flush=True)
