"""North-side stair and apron from DJI_0376, 0397, 0398 and 0399.
The later obliques supply hardscape alignment only, never a planting survey.
"""
T=HD
group("80 | 厚德楼 · 五层主翼与两侧教学楼")
# Discard the previous high grille, overlapping treads and four orphan piers.
hd_cut("北翼 · 首层内凹平台、双侧梯与顶层出檐",
       lambda x,y,z,w,d,h: (abs(x+22.8)<5.84 and abs(y+1.28)<.06 and z<2.5)
       or (abs(x+22.8)<5.84 and abs(y+.275)<.03 and z<1 and abs(d-2.02)<.02)
       or (abs(x+22.8)<.01 and abs(y-1.092)<.01 and abs(w-6.19)<.02))
hd_cut("厚德 · 南入口与校园道路接缝",
       lambda x,y,z,w,d,h: -29<x<-15 and -1.31<y<-1.19 and z<1.26)
# The whole slab upstand is closed. The ground-floor windows do not float
# on a projecting strip of floor, and the stair nosings stop at the plinth.
for a,b in [(-38.24,-26.08),(-19.52,-7.34)]:
    hd_span(a,b,-.249,.022,.442,.844,mid)
    hd_span(a,b,-.482,.061,.038,.192,slate)
    hd_span(a,b,-.25,.846,.493,.061,hd_ice)
    for x in np.arange(a+.96,b,.96):box(x,-.471,.263,.006,.008,.575,seam)
# The ends descend in opposite directions, parallel to the windows. The stone
# landing projects past the columns and meets the first inside riser at y=2.885.
cx=-22.8
z0=.062
box(cx,.081,.008,6.26,5.608,1.22,hd_floor)
for j in range(10):
    for k in range(9):
        box(cx-2.817+j*.626,-2.405+k*.622,1.228,.622,.618,.032,stone)
for side in (-1,1):
    box(cx+3.177*side,1.456,.06,.096,2.859,1.201,hd_floor)
    for i in range(8):
        x=cx+side*(3.13+(i+.5)*.317)
        h=1.26-(i+1)*(1.26-z0)/9
        box(x,-1.596,.014,.317,2.238,h-.049,hd_floor)
        box(x+.008*side,-1.596,h-.035,.331,2.239,.035,stone)
        for offset in (.092,.119):
            box(x+offset*side,-1.603,h,.01,2.102,.0016,dark)
    # Thin tube at the exposed edge. No grille across the landing.
    for j in range(4):
        u=j/3
        x=cx+side*(3.13+u*2.536)
        h=1.26-u*1.065
        cyl(x,-2.666,h-.152,.022,1.076,steel,12)
    for r,dz in [(.026,.916),(.011,.493),(.011,.13)]:
        rod((cx+side*3.13,-2.666,1.26+dz),(cx+side*5.666,-2.666,.195+dz),r,steel,14)
for u in [-2.086,-1.043,0,1.043,2.086]:
    cyl(cx+u,-2.666,1.257,.021,.919,steel,12)
    cyl(cx+u,-2.666,1.257,.057,.016,steel,14)
for r,dz in [(.026,.916),(.011,.493),(.011,.13)]:
    rod((cx-3.13,-2.666,1.26+dz),(cx+3.13,-2.666,1.26+dz),r,steel,14)
for i in range(11):
    box(cx-3.10+i*.62,-2.724,.084,.004,.005,1.137,seam)
box(cx,-2.724,.654,6.204,.005,.005,seam)
# Extend the inner stair to the deck instead of leaving a gap at the bottom.
box(cx,4.155,.35,4.942,.131,.266,hd_floor)
hd_batch("厚德 · 北翼双向梯与窗下基座","DJI_0376、0398 可见两端梯段、内凹平台和连续窗下基座。栏杆形式及踏步尺寸为推定。",.003)

group("83 | 厚德楼 · 海阔石、步道与校道绿化")
hd_cut("厚德楼 · 四层球灯花架",
       lambda x,y,z,w,d,h: (abs(x+28.81)<.2 and 12.84<w<13.64 and 2.95<d<3.7 and z<.1)
       or (abs(x+20.61)<.05 and abs(w-3.118)<.044)
       or (abs(x+22.21)<.04 and w<.16 and d>12)
       or (abs(x+28.805)<.1 and abs(y+3.642)<.07 and d<.13))
# The forecourt is broader than the feeder path. The three diagonals fan
# towards the east edge of the garden rather than running across one another.
box(-22.93,-4.734,.012,12.41,4.075,.083,pave)
box(-22.8,-1.587,.012,13.216,2.251,.046,pave)
box(-20.61,-14.067,-.04,3.118,14.636,.124,pave)
for a,b in [((-29.075,-5.784),(-36.24,-9.303)),
            ((-28.533,-6.524),(-36.39,-14.204)),
            ((-24.904,-6.534),(-34.061,-18.66))]:
    line9(a,b,1.244,.016,.077,pave)
for i in range(1,10):
    box(-29.133+i*1.241,-4.737,.095,.006,4.047,.0016,grid)
for i in range(1,4):
    box(-22.93,-6.771+i*1.019,.095,12.388,.006,.0016,grid)
hd_batch("厚德 · 北翼梯前石坪与三道斜园路","倾斜航拍中两侧楼梯前有共用石坪，三道斜路汇入。石坪尺度按窗轴折算。",.002)
T=HD

# Keep the existing shrubs on the verge, clear of the enlarged paved landing.
def hd_apron_plants():
    for c in bpy.data.collections:
        if not c.name.startswith('83 |'):continue
        for ob in c.objects:
            if ob.type!='MESH' or ob.parent:continue
            p=HD.inverted()@ob.matrix_world.translation
            if hypot(p.x+23.86,p.y+6.78)<.91:
                dx,dy=.31,-2.22
            elif ob.name.startswith('地被 · 鸢尾状叶丛') and -25.6<p.x<-22.23 and -7.72<p.y<-6.43:
                dx,dy=.63,-1.15
            elif ob.name.startswith('地被 · 鸢尾状叶丛') and -36.77<p.x<-33.68 and -9.71<p.y<-8.53:
                dx,dy=1.44,-.79
            else:continue
            hd_roots[ob.name]=(358.5-p.x,30.6-p.y,-dx,-dy)
            ob.location+=HD.to_3x3()@Vector((dx,dy,0))
    bpy.context.view_layer.update()


hd_apron_plants()
