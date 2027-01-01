"""Walk the corrected campus connections and test their visible surfaces."""
import sys
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "demo"))
from cameras import WORLD

objects = bpy.context.scene.objects
garden = objects["卓越楼 · 停车场东口、林间小路及广场西阶接坡"]
lane = objects["工训 · 西侧校道与南门交叉口"]
roller = objects["工训 · 若水路绿带后北向卷帘门"]
shop = objects["工场 · 北侧窄跨低拱屋盖、高侧窗、卷帘门及落水管"]
stone = objects["乐水园 · 校友题名石"]
sign = objects["校道路牌 09 · 学海路"]
inv = WORLD.inverted()

# The pedestrian pier survives the later guardroom replacement. Keep both sign faces.
pier = objects["东门 · 十字顶梁、四根石柱和行人通道"].data
for panel, width, height in (("badge", .583, .397), ("street", .491, .709)):
    index = pier.materials.find("校门 · " + panel)
    faces = [face for face in pier.polygons if face.material_index == index]
    assert len(faces) == 1 and abs(faces[0].area - width * height) < .0001, panel

assert len(objects["工训西路尽端 · 疏浚工程中心卷帘门"].data.polygons)>300
assert (inv@stone.matrix_world.translation).x < 300.4 < 308 < sign["杆脚坐标"][0] < 308.8
assert 70.25 < sign["杆脚坐标"][1] < 72.25
assert (inv@objects["学海路口 · 白色横臂杆"].matrix_world.translation).y < sign["杆脚坐标"][1]
assert (inv@objects["东区 · 乔木.179"].matrix_world.translation).y > sign["杆脚坐标"][1]

def elevation(ob,x,y):
    matrix = ob.matrix_world.inverted() @ WORLD
    hit,p,*_ = ob.ray_cast(matrix@Vector((x,y,1.90)),matrix.to_3x3()@Vector((0,0,-1)))
    return (inv @ (ob.matrix_world @ p)).z if hit else -100.

def test_road(name,points,half_width,allowed,limits):
    # Walk both edges and centre at 10 cm intervals, testing the other meshes
    # at each point as well. Detect a grass gap, an old curb, or a parked car.
    line = np.array(points)
    segments = np.diff(line,axis=0)
    length = np.linalg.norm(segments,axis=1)
    tracks = []
    for offset in np.linspace(-half_width,half_width,5):
        tracks.append(np.vstack([np.linspace(a,a+step,max(2,int(dist*10)),endpoint=False)
                                 +np.array([-step[1],step[0]])*(offset/dist)
                                 for a,step,dist in zip(line,segments,length)]))
    pts = np.vstack(tracks)
    height = np.full(len(pts),-100.)
    surf = np.full(len(pts),"",dtype=object)
    x,y = pts.T
    for ob,lo,hi in bounds:
        if hi[0]<x.min() or lo[0]>x.max() or hi[1]<y.min() or lo[1]>y.max():
            continue
        if ob.data.users>3:
            # Probe through head height, even when a tree's origin sits well
            # outside the corridor. Work in local coordinates for scaled instances.
            if hi[2]<.23:
                continue
        k = np.flatnonzero((x>=lo[0])&(x<=hi[0])&(y>=lo[1])&(y<=hi[1]))
        if not len(k):
            continue
        xf = ob.matrix_world.inverted()@WORLD
        back = inv@ob.matrix_world
        down = xf.to_3x3()@Vector((0,0,-1))
        for j in k:
            hit,p,*_ = ob.ray_cast(xf@Vector((x[j],y[j],1.90)),down)
            if hit:
                z = (back@p).z
                if z>height[j]:
                    height[j],surf[j] = z,ob.name
    ok = np.array([label.startswith(allowed) for label in surf])
    failed = np.flatnonzero(~ok | (height<limits[0]) | (height>limits[1]))
    errors = {}
    for j in failed:
        errors.setdefault(surf[j],(*np.round(pts[j],2),round(height[j],3)))
    print("SURFACE",name,len(pts),len(failed),errors,flush=True)
    return len(pts),len(failed)

bounds = []
for ob in objects:
    if ob.type!='MESH' or ob.hide_render or not len(ob.data.polygons):
        continue
    xf = inv@ob.matrix_world
    bb = np.array([xf@Vector(v) for v in ob.bound_box])
    lo,hi = bb.min(0),bb.max(0)
    if lo[2]<1.90 and hi[2]>.006 and lo[0]<365 and hi[0]>-75 and lo[1]<123 and hi[1]>-70:
        bounds.append((ob,lo,hi))

for ob,coord,level in [(sign,sign["杆脚坐标"][:2],sign["杆脚坐标"][2]),
                       (objects["学海路口 · 白色横臂杆"],(308.84,68.44),.213)]:
    z = max(elevation(objects[label],*coord) for label in
            ("学海路 · 卓越楼至北二门水泥板路","两侧路缘 · 入口处留空"))
    assert abs(z-level)<.019,(ob.name,z,level)

runs = [
    ("西侧校道直行",[(173.51,-4.0),(173.51,-17.25),(173.61,-40.1)],1.94,
     (lane.name,"校道 · 广场南缘","工训 · 场边树床","工训门外 · 树干","工训 · 校道边树池"),(.077,.089)),
    ("南门支路",[(173.57,-11.41),(181.31,-11.41)],2.34,
     (lane.name,"工训 · 场边树床","工训门外 · 树干","工训 · 校道边树池"),(.077,.137)),
    ("蓝字门接坡",[(173.61,-40.1),(175.6,-47.85),(175.8,-49.8)],1.26,
     (lane.name,),(.077,.103)),
    ("工训",[(173.68,23.3),(173.62,31.0),(174.10,41.87),(177.58,48.4),(178,60.91)],
     .82,("若水广场 · 旗台南口","校道 · 广场南缘","工训门外 · 树干石灰","两条校道 ·","书山路 · 旗台至"),(.035,.16)),
    ("广场南段",[(62.02,24.38),(171.32,24.38)],2.17,("校道 · 广场南缘","英才北门 ·"),(.06,.122)),
    ("工训路口",[(171.32,24.2),(173.33,24.2)],1.50,("校道 · 广场南缘",),(.06,.122)),
    ("西端转弯",[(64.11,23.38),(64.11,37.78)],1.96,
     ("校道 · 广场南缘","校道与楼群外缘","若水广场 · 南北沿街"),(.043,.079)),
    ("南沿人行道",[(69.60,29.47),(169.37,29.47)],.76,
     ("若水广场 · 南北沿街",),(.102,.165)),
    ("西侧步道",[(69.57,29.42),(69.57,37.95)],.78,
     ("若水广场 · 南北沿街",),(.102,.165)),
    ("车场",[(307.7,-66.2),(307.75,-19.1),(306.7,-11.29)],1.40,
     (garden.name,"学海路 · 卓越楼","工训 · 保留北侧"),(.09,.162)),
    ("林径",[(303,-33.64)]+[tuple(p[:2]) for p in garden["林间路中心线"]]
     +[(350.912,-13.13),(354.81,-13.02),(357.84,-12.93)],.50,
     (garden.name,"卓越楼 · 双开门","实训场 · 现浇"),(.022,.166)),
    ("为学", [(-70.24,20.04),(-67.56,20.04),(-65.42,20.50),(-63.28,21.44),(-61.18,22.76),
              (-59.16,23.96),(-57.87,24.74),(-57.04,25.01)],.39,
     ("为学楼 · 西园横径","路网 · 林缘支路","西园 · 青砖两侧"),(.044,.181)),
    ("北沿",[(69.08,112.18),(77,112.18),(174.89,112.18)],.62,
     ("若水广场 · 南北沿街","外围人行道","书山路 · 旗台至"),(.019,.142)),
    ("宿舍支路",[(115,115.05),(115,120.0)],1.5,
     ("若水广场 · 南北沿街","外围人行道","公寓区 · 楼间"),(.026,.123)),
]
samples,errors = np.sum([test_road(*r) for r in runs],axis=0)
assert not errors,errors
# A clear centreline missed the 61 mm ledge on the left side of the
# southbound drive. Scan *across* the apron, including the joins at both
# ends. Check the old mesh too, so an overlapping pad cannot pass this test.
old_gate = objects["工场 · 南通道、两扇菱格铁门与门垛"]
yard = objects["校道 · 广场南缘道路、为学楼东侧路口与西门铺地"]
walk = objects["若水广场 · 南北沿街树池与步道接头"]
# A centreline alone cannot detect a kerb facing the wrong way. Probe
# both sides of the kerb and the continuous clear strip behind the wells.
for x in np.linspace(68.60,169.35,505):
    asphalt = elevation(yard,x,26.50)
    slab = elevation(walk,x,28.70)
    # The 6 mm joints intentionally expose a bed 5 mm below the tile.
    assert .073<asphalt<.079 and .068<slab-asphalt<.081,(x,asphalt,slab)
    assert .104<elevation(walk,x,30.37)<.111,x
    assert elevation(walk,x,26.50)<0,x
for x in (88.5,91.2,117.9,129.3,140.7,165.2):
    assert abs(elevation(walk,x,26.82)-.166)<.001,x
for name in ("红砖园路 · 竹林与多处分岔","卵石园路 · 绕树环道","沿路红砖侧石"):
    ob = objects[name]
    xf = inv@ob.matrix_world
    x,y,z = np.array([xf@v.co for v in ob.data.vertices]).T
    assert x.min()>79.149 and y.min()>30.374 and y.max()<110.801,name
    for mask,level in ((y<30.376,.110),(y>110.799,.030),(x<79.151,.030)):
        assert mask.any() and np.max(np.abs(z[mask]-level))<.0005,(name,level)
    # The western entrance is brick throughout. Pebbles first appear
    # inside the garden, 79 cm beyond this particular joint.
    mouths = [(117,121),(139,143)]
    if name.startswith("卵石"):
        assert abs(y[(x>89)&(x<95)].min()-31.166)<.002
    else:
        mouths.append((89,95))
    for lo,hi in mouths:
        assert np.any((x>lo)&(x<hi)&(y<30.376)),(name,lo)
approach = objects["若水广场 · 旗台南口与工训门廊接坡"]
for y in np.linspace(28.74,30.36,17):
    x = 171.38+.26*(y-28.73)/4.34
    assert abs(elevation(approach,x+.01,y)-elevation(walk,x-.01,y))<.001,y
print("SQUARE WALKS VERIFIED 505 road sections, 3 surfaces, 17 return joints",flush=True)

# Check real geometry rather than the pivot. On the old north-wing trees
# the very lowest tip touched grass while the flat scan base was visible.
cedars = [ob for ob in objects if ob.name.startswith(("英才 · 雪松","英才北门 · 雪松"))]
assert len(cedars)==15
for ob in cedars:
    xf = inv@ob.matrix_world
    x,y,_ = xf.translation
    grass = elevation(yard,x,y)
    assert abs(grass-.044)<.001,(ob.name,grass)
    low = min((xf@Vector(v)).z for v in ob.bound_box)
    assert .17<grass-low<.50,(ob.name,grass,low)
    assert 9<ob.dimensions.z<23,ob.name
street = ["英才楼 · tree_small树冠.%03d"%n for n in range(22,33)]
street.extend(("tree_small_02.134","树冠 146 · 东侧校道"))
# The bark coating and groundcover share this batch. Select the actual
# soil tops so that a ray down the centre cannot hit paint or a leaf.
soil_id = walk.data.materials.find("校道 · 林下腐殖土")
assert soil_id>=0
soil_xf = inv@walk.matrix_world
beds = [soil_xf@f.center for f in walk.data.polygons if f.material_index==soil_id and f.normal.z>.99]
for name in street:
    ob = objects[name]
    xf = inv@ob.matrix_world
    x,y,_ = xf.translation
    soil, = [v.z for v in beds if abs(v.x-x)<.01 and abs(v.y-y)<.01]
    low = min((xf@Vector(v)).z for v in ob.bound_box)
    assert .16<soil<.18 and .062<soil-low<.15,(name,soil,low)
    assert 66.70<x and y>26.90 and elevation(yard,x,y)<.05,name
    for dx,dy in ((-.69,0),(.69,0),(0,-.69),(0,.69)):
        assert abs(elevation(walk,x+dx,y+dy)-soil-.071)<.002,(name,dx,dy)
assert elevation(yard,60.4,25.2)<.04
print("YINGCAI VERIFIED",len(cedars),"cedar roots and",len(street),"street tree wells",flush=True)
for y in (-7.76,-7.84,-8.13,-9.86,-11.60,-12.8,-14.96,-15.08):
    xs = np.linspace(171.41,181.33,249)
    heights = np.array([max(elevation(ob,x,y) for ob in (lane,old_gate,yard)) for x in xs])
    expected = .079+.052*np.maximum(xs-175.641,0.)/(181.646-175.641)
    assert np.max(np.abs(heights-expected))<.001,(y,heights.min(),heights.max())
    assert np.max(np.abs(np.diff(heights)))<.0005,y
print("SOUTH GATE VERIFIED",8*len(xs),"grade samples",flush=True)

# The unlettered door faces north. No former sill, bars, or continuous
# dado may intersect the shutter, even off the centre of the opening.
for x in (209.51,210.04,210.69,211.33,211.85):
    for z in (.46,1.09,1.36,2.23,3.19):
        for ob in (roller,shop):
            local = ob.matrix_world.inverted() @ WORLD
            hit,pt,*_ = ob.ray_cast(local@Vector((x,42.35,z)),local.to_3x3()@Vector((0,-1,0)))
            if ob==roller:
                assert hit and 41.80<(inv@ob.matrix_world@pt).y<41.84,(x,z)
            else:
                assert not hit or (inv@ob.matrix_world@pt).y<41.79,(x,z)
print("NORTH SHUTTER VERIFIED 25 opening probes",flush=True)
print("CAMPUS EDGES VERIFIED",samples,"surface samples",flush=True)
