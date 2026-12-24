"""Tie all three public entrances to the galleries in the measured local frame."""
collection=wx_core_collection
T=W

def wx_local(ob,base):
    global inv
    saved=inv
    inv=base.inverted()
    try:
        lo,hi,idx,slots=wx_arrays(ob)
        return lo,hi,(lo+hi)*.5,np.array(slots)[idx]
    finally:
        inv=saved

def wx_entrance(base,x,y,z,half,height):
    global T
    # Keep the original outer fixed lights, turn the centre pair into the hall.
    for sg in (-1,1):
        T=base@pose(x+sg*half,y,z,-sg*1.492)
        xc=-sg*half*.5
        box(xc,0,0,half-.01,.018,height,'大厅玻璃')
        for dz in (0,height-.052):box(xc,0,dz,half,.057,.052,wx_steel)
        box(xc,0,.937,half-.027,.029,.086,'防撞条 | 蓝')
        for side in (-1,1):
            u=-sg*(half-.127)
            cyl(u,side*.089,.679,.017,.708,wx_steel,10)
            for dz in (.777,1.298):
                rod((u,0,dz),(u,side*.089,dz),.015,wx_steel,8)
    T=W

# Ground level, panorama 71. Clear transoms face north, barred classroom
# windows opposite. Do not place the North wing's green film here.
for x in (-5.029,-2.056):wx_sliding_window(x,2.07,-34.688,1.366,3.076,False)
wx_wall(-10.37,.39,-34.802,.392,.528,wx_base,[(-8.99,-6.49,.32,.56)],.034)
# The 62/63 galleries have exposed aggregate, not large diagonal joints.
box(-54.97+16.85,10.479,.383,33.70,2.06,.016,'工训 · 水磨石')
box(-38.12,9.54,.395,33.70,.195,.006,'为学 | 灰白石材')
for j in range(23):box(-54.94+1.47*j,10.569,.399,.004,1.861,.0018,wx_base)
flush('为学衔接 · 北楼磨石与南院上亮推拉窗')
ob=s.objects['正厅 · 落地玻璃与不锈钢拉手']
lo,hi,mid,ms=wx_local(ob,wx_frame)
wx_crop(ob,(abs(mid[:,0]-2.165)<1.079)&(hi[:,2]<3.037))
wx_entrance(wx_frame,2.165,0,.665,1.085,2.36)
ob=s.objects['两翼 · 门洞及走廊']
lo,hi,mid,ms=wx_local(ob,wx_frame)
wx_crop(ob,(abs(mid[:,0])>5.09)&(abs(mid[:,0])<8.6)&(hi[:,1]>7.0))
T=wx_frame
for sg in (-1,1):
    x=sg*6.418
    # The entrance landing is higher than the original outer corridors.
    for j in range(2):
        box(x,7.84+j*1.04,.233,2.42,1.043,.421-.131*(j+1),'内厅 | 磨光花岗岩')
        box(x,7.367+j*1.04,.653-.131*(j+1),2.409,.053,.004,wx_base)
    box(x,8.4,3.804,2.56,2.72,.36,wx_coat)
    for j in (-1,1):
        box(x+j*1.19,7.848,.392,.174,1.335,3.415,wx_coat)
        box(x+j*1.19,7.848,.392,.205,1.335,.186,wx_base)
    cyl(x,8.,3.745,.146,.061,wx_fixture,18)
T=W
# Fill only the irregular gap between the diagonal foyer and the two orthogonal wings.
for a,b,c,d in ((27.65,34.,30.65,36.18),(37.08,49.47,21.4,26.1)):
    box((a+b)/2,(c+d)/2,.211,b-a,d-c,.179,wx_floor_mat)
    box((a+b)/2,(c+d)/2,3.714,b-a,d-c,.117,wx_coat)
    wx_lamp((a+b)/2,(c+d)/2,3.615,2.61,1.23,86,'门厅灯')
for x,y in [(32.68,34.86),(40.24,23.46),(46.14,23.46),(49.37,23.46)]:
    box(x,y,.39,.467,.467,3.334,wx_coat)
    box(x,y,.39,.507,.507,.226,wx_base)
box(30.67,38.636,.2,5.19,5.04,.192,wx_floor_mat)
box(30.69,36.185,.392,5.255,.134,3.45,wx_coat)
box(30.69,36.09,.392,5.241,.081,.952,wx_skirt)
flush('为学衔接 · 正厅两侧柱廊与门扇')

ob=s.objects['为学后厅 · 台阶、三扇窄窗、落地门和棋格地面']
lo,hi,mid,ms=wx_local(ob,W)
solid=(np.char.find(ms,'白釉条砖')>=0)&(hi[:,0]<17.70)&(lo[:,1]>-42.43)&(lo[:,2]<3.718)
glass=(abs(mid[:,0]-19.485)<.681)&(abs(mid[:,1]+42.45)<.136)&(hi[:,2]<2.848)&(lo[:,2]>.49)
wx_crop(ob,solid|glass)
wx_entrance(W,19.485,-42.45,.503,.69,2.34)
# Panorama 74, front & left. One continuous installation wall. Turn
# through the perpendicular glazed return and pass behind its short end.
lo,hi,mid,ms=wx_local(ob,W)
wx_crop(ob,(abs(mid[:,0]-17.69)<.1)&(abs(mid[:,1]+38.86)<3.555)&(lo[:,2]>.44)&(hi[:,2]<3.73))
box(17.681,-39.65,.392,.119,5.54,3.31,wx_coat)
box(17.681,-39.65,.392,.148,5.54,.213,wx_base)
box(17.68,-36.14,.247,.35,1.497,.148,wx_floor_mat)
box(20.05,-35.504,.257,2.12,.51,.136,wx_floor_mat)
# Inspect the face from the entrance. Portal on the left, matte glass
# on a low plinth at right, not a void behind the English lettering.
wx_wall(17.677,22.77,-36.92,.39,3.647,wx_coat,
        [(17.74,19.87,.365,3.149),(20.203,22.567,.97,3.182)],.152)
frame(21.385,-36.92,.965,2.374,2.225,.044,.112,wx_al)
# rear_glass supplies the complete pane, including the unetched lettering.
box(21.385,-36.928,.938,2.41,.192,.039,wx_base)
box(21.305,-37.006,.482,2.868,.035,.132,wx_base)
box(22.66,-37.31,.485,.036,.693,.13,wx_base)
box(20.039,-37.006,1.95,.278,.023,.124,wx_sign)
flush('为学衔接 · 青年之家过厅与南院')

ob=s.objects['商院北门 · 玻璃入口、棋盘地面、灯盘和梯段']
lo,hi,mid,ms=wx_local(ob,W)
cut=(abs(mid[:,0]+17.694)<.902)&(abs(mid[:,1]-39.91)<.148)&(hi[:,2]<3.115)&(lo[:,2]>.616)
cut|=(lo[:,1]<32.058)&(hi[:,1]<32.16)&(mid[:,0]<-19.87)
cut|=(abs(mid[:,0]+15.11)<.29)&(hi[:,1]<=39.89)&(lo[:,1]>31.85)&(hi[:,2]<7.97)
# Second-storey infill, separate from the projecting roof and existing sashes.
cut|=(lo[:,0]>=-25.28)&(hi[:,0]<=-14.98)&(lo[:,1]>=32.08)&(hi[:,1]<=39.89)&(lo[:,2]>=4.15)&(hi[:,2]<8.022)&((hi[:,0]-lo[:,0]>9.9)|(hi[:,1]-lo[:,1]>7.75))
wx_crop(ob,cut)
wx_entrance(W,-17.694,39.91,.622,.905,2.474)
# The former outer jamb projected into the central passage after recutting.
lo,hi,mid,ms=wx_local(ob,W)
wx_crop(ob,(abs(mid[:,0]+18.196)<.111)&(abs(mid[:,1]-31.772)<.134)&(hi[:,2]<3.75))
# Set the joint pattern on the checkerboard itself, without the rotated
# world-space tile shader crossing the board. Only the upper faces are inset.
for tile_name,low,high in [('商院米白花岗岩','bab7a9','e3e1d5'),('商院浅灰花岗岩','737974','acada2')]:
    m=M[tile_name]
    nodes(m)
    surf=N.get('Principled BSDF')
    for tex in list(N):
        if tex.type=='TEX_BRICK':N.remove(tex)
    v=node('TexCoord',-1300,340).outputs['Object']
    chips=noise(v,162,-980,30,2)
    pale=ramp(chips,low,high,-700,130,.354,.636)
    link(mult(pale,ramp(noise(v,520,-960,-340,2),'605f58','ffffff',-624,-221,.32,.58),.37),surf.inputs['Base Color'])
    bump(surf,chips,.00038,.32)
    surf.inputs['Roughness'].default_value=.382
    surf.inputs['Specular IOR Level'].default_value=.338
    m.diffuse_color=rgb('d1cfc0' if '米白' in tile_name else '92968f')
# Return wall at the east edge, with a single doorway into the side gallery.
box(-15.336,32.259,.391,.511,.382,3.434,'为学 | 灰白石材')
box(-16.538,32.458,1.145,2.039,.089,.068,'为学 | 灰白石材')
# 4 by 4 stacked lockers by the central stair. Narrow toe plinth, folded
# steel faces, inset label holders, locks and three stamped vent slots.
box(-23.991,32.676,.614,1.82,.389,.095,wx_trim)
for i in range(4):
    x=-24.656+.442*i
    for j in range(4):
        z=.709+.419*j
        box(x,32.676,z,.441,.38,.418,wx_trim)
        box(x,32.876,z+.008,.432,.026,.406,wx_al)
        box(x,32.893,z+.258,.159,.011,.083,wx_chalk)
        box(x,32.9,z+.274,.107,.005,.034,wx_trim)
        rod((x+.156,32.889,z+.204),(x+.156,32.917,z+.204),.019,wx_steel,10)
        for k in range(3):box(x,32.892,z+.053+.022*k,.117,.009,.006,wx_trim)
# Landing on the courtyard side. The return flight lies west of the direct passage.
for k in range(2):
    z=wx_floor[k]
    for l,r,u,v in wx_pieces(-25.26,-17.01,27.44,32.14,
                                  [(-24.74,-20.10,28.92,32.361)] if k else []):
        box((l+r)/2,(u+v)/2,z-.183,r-l,v-u,.183,wx_floor_mat)
    if k:
        box(-20.171,36.15,4.014,9.76,7.41,.018,wx_floor_mat)
        wx_wall(-25.123,-15.056,39.787,4.03,8.022,wx_coat,
                [(x-1.44,x+1.44,5.086,7.033) for x in (-22.4,-17.86)],.173)
        box(-19.938,35.924,7.83,9.85,7.66,.172,wx_coat)
        box(-21.02,29.54,7.377,8.44,2.302,.188,wx_coat)
        box(-18.55,31.336,7.377,3.086,1.51,.188,wx_coat)
        box(-24.12,31.336,7.377,2.28,1.51,.188,wx_coat)
        for x in (-23.87,-20.73,-17.71):
            box(x,32.081,4.03,.28,.319,3.791,wx_coat)
    else:
        box(-15.35,33.285,.213,1.25,2.25,.226,wx_floor_mat)
        box(-18.56,32.18,.388,2.59,.58,.122,wx_floor_mat)
    wx_lamp(-21.8,29.43,z+2.96,3.19,.86,55,'门厅灯')
T=W@pose(0,0,0,pi/2)
wx_wall(32.066,39.88,15.086,.023,7.948,wx_coat,[(32.18,34.51,z-.05,z+2.86) for z in wx_floor[:2]],.186)
T=W
# Bridge across the turn of the two transverse passages. Keep the first two
# floors accessible from both the business hall and the north teaching block.
for k in range(2):
    z=wx_floor[k]
    box(-15.005,33.31,z-.161,.363,2.217,.161,wx_floor_mat)
    box(-22.83,17.584,z-.14,2.22,.083,.139,wx_floor_mat)
    box(-56.3,-25.51,z-.14,2.23,.146,.139,wx_floor_mat)
    box(20.2,-20.7,z-.14,2.23,.071,.139,wx_floor_mat)
    box(20.2,-35.284,z-.14,2.23,.084,.139,wx_floor_mat)
    box(7.907,16.32,z-.14,.072,2.25,.139,wx_floor_mat)
    if k:
        for x,y,length,ang in [(-25.19,30.214,3.54,pi/2),(-17.094,30.214,3.51,pi/2),(-19.36,27.54,4.52,0)]:
            T=W@pose(x,y,z,ang)
            box(0,0,.01,length,.135,.586,wx_coat)
            box(0,0,.993,length,.16,.128,wx_base)
            for j in range(int(length/.154)):
                box(-length/2+.07+j*.154,0,.591,.028,.032,.417,wx_steel)
        T=W
flush('为学衔接 · 商院门厅与北横廊')
T=W
wx_stair('商院北梯 1',W@pose(-20.14,28.95,wx_floor[0],pi/2),3.64)
T=W
bpy.context.view_layer.update()
# Retain tree roots and linked crown meshes. Narrow only crowns entering the
# south gallery, using the corresponding setback of each roof segment.
for tree in s.objects:
    if tree.type!='MESH' or not tree.name.startswith('复冠 · 南小院'):continue
    xf=inv@tree.matrix_world
    p=np.empty((len(tree.data.vertices),3),np.float32)
    tree.data.vertices.foreach_get('co',p.ravel())
    points=p@np.asarray(xf.to_3x3()).T
    x,y,z=xf.translation
    limit=1.
    for name in wx_south:
        a,b,c,d,n,top,walk=wx_blocks[name]
        if y<=d:continue
        v=points[(points[:,2]+z<top)&(points[:,2]+z>.2)]
        towards=v[(v[:,0]+x>a-.16)&(v[:,0]+x<b+.16),1]
        if len(towards) and towards.min()<0:
            limit=min(limit,(y-d-.18)/(-towards.min()))
    if limit<1:
        tree.scale.x*=limit
        tree.scale.y*=limit
        tree['为学树冠避让']=float(limit)
bpy.context.view_layer.update()
# The pre-move north-court photograph shows shrub-height foliage below the
# transoms. Keep roots in the planting bed, out of the wall and the camera.
for name,high,spread in [
        ('树冠 046 · 北小院',10.5,.544),('复冠 · 北小院',8.5,.72),
        ('树冠 048 · 北小院',4.17,.55),('复冠 · 北小院.002',4.18,.69),
        ('树冠 049 · 北小院',6.65,.825),('复冠 · 北小院.003',6.48,.93),
        ('复冠 · 北小院.001',10.9,.78),('树冠 050 · 北小院',10.21,.78)]:
    tree=s.objects[name]
    xf=inv@tree.matrix_world
    old=max((xf@Vector(p)).z for p in tree.bound_box)
    tree.scale.z*=min(1.,(high-xf.translation.z)/(old-xf.translation.z))
    tree.scale.x*=spread
    tree.scale.y*=spread
    tree['为学树冠避让']=spread
bpy.context.view_layer.update()
wx_real_windows()
print('Weixue modified',len(set(wx_changed)),'new lights',len(wx_lamps),flush=True)
