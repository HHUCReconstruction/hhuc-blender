"""Recess beside the seven-storey stack, visible in DJI_0279, 0280 and 0292."""
import bmesh

group("209 | 图书馆 · 门洞收口和雨水管")
T = W


def open_north_bay():
    # The facade generator builds four equal bays. On this elevation only
    # three contain windows. Remove the components of the innermost bay,
    # keeping the post on the edge of its neighbour and all the other sills.
    obj = s.objects["东阅览室 · 北窗"]
    xf = inv @ obj.matrix_world
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    limit = 23.067+(43.34-23.067)/4
    selected = {v for v in bm.verts if (xf @ v.co).x < limit-0.002}
    # The separate boards, mullions and panes have disjoint vertex sets.
    while True:
        adjacent = {u for v in selected for e in v.link_edges for u in e.verts}
        if not adjacent-selected:
            break
        selected.update(adjacent)
    assert selected and max((xf @ v.co).x for v in selected)<limit+0.01
    bmesh.ops.delete(bm,geom=list(selected),context="VERTS")
    bm.to_mesh(obj.data)
    bm.free()
    obj.data.update()

    # Set the core back for the loggia. The reading-room pass then replaces
    # the massing and window backing with floors and real glazing.
    core = s.objects["东阅览室 · 三开间和退台"]
    xf = inv @ core.matrix_world
    changed = 0
    for v in core.data.vertices:
        pt = xf @ v.co
        if abs(pt.y-116.361)<0.001 and 23.08<pt.x<43.24:
            pt.y = 114.24
            v.co = xf.inverted() @ pt
            changed += 1
    assert changed==4, changed
    core.data.update()
    return obj,core,limit


north_windows,north_core,bay_end = open_north_bay()
north_wall = "馆 | 釉面横砖"
north_step = 18.08/5
block(23.98,bay_end,114.24,114.36,0.05,17.90,north_wall)
block(bay_end-0.14,bay_end,114.36,117.311,0.05,17.90,north_wall)
for i in range(5):
    z = north_step*i
    # Each slab continues into its opaque fascia. A thin coping and a
    # recessed metal rail catch the light along the outer edge.
    block(23.98,bay_end-0.14,114.36,117.31,z-0.10,z+0.135,plaster)
    block(23.98,bay_end-0.14,114.36,117.20,z+0.135,z+0.154,"步廊 | 防滑面层")
    if i:
        block(23.98,bay_end-0.14,117.14,117.32,z+0.134,z+0.716,north_wall)
        block(23.98,bay_end-0.14,117.116,117.343,z+0.716,z+0.759,"石材 | 青灰")
        rod((23.98,117.19,z+0.921),(bay_end-0.14,117.19,z+0.921),0.021,stainless,10)
        for x in (24.04,26.01,bay_end-0.21):
            cyl(x,117.19,z+0.758,0.014,0.163,stainless,8)
    T = W @ pose(25.38,114.405,z+0.154,pi)
    frame(0,0,0,2.218,2.335,0.052,0.08,"馆 | 黑铝")
    for k in range(3):
        u = (k-1)*0.708
        box(u,0,0.046,0.675,0.045,2.24,ink)
        box(u,-0.026,0.097,0.623,0.008,2.139,tinted)
    box(0,-0.047,1.795,2.19,0.043,0.038,"馆 | 黑铝")
    T = W
block(23.98,bay_end-0.14,117.10,117.321,17.09,17.91,north_wall)
north_gallery = flush("东阅览室 · 北面退廊、层间矮墙与后排玻璃门",0.003)
north_gallery["校对依据"] = "第二组 DJI_0279、0280、0292。开口由实拍确认，进深与内侧门扇按开间估算"
