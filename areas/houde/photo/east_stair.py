"""P1034213-frame: curved glass landing, offset column, steel rails and grey terrazzo."""
old=s.objects["东翼 · 四层教室与半圆玻璃楼梯间"]
collection=old.users_collection[0]
T=W@pose(410.48,26.38,0,pi)
# Remove the solid infill and the old spiral behind the glazed drum. Keep the
# curtain wall, its 18 radial bays, the return mullions and the roof.
bm=bmesh.new()
bm.from_mesh(old.data)
bm.faces.ensure_lookup_table()
assert len(bm.faces)==5320 and len(bm.faces[4386].verts)==56
xf=T.inverted()@old.matrix_world
drop=set()
visited=set()
for f in bm.faces:
    if f in visited:
        continue
    island=set()
    stack=[f]
    while stack:
        face=stack.pop()
        if face in island:
            continue
        island.add(face)
        stack.extend(q for e in face.edges for q in e.link_faces if q not in island)
    visited.update(island)
    pts={v for q in island for v in q.verts}
    c=xf@(sum((v.co for v in pts),Vector())/len(pts))
    i=f.index
    if (i<12 or 4386<=i<4676 or 4688<=i<5266 or
        (12<=i<2766 and abs(c.x)<2.95 and -.15<c.y<.95)):
        drop.update(pts)
assert len(drop)>1200
bmesh.ops.delete(bm,geom=list(drop),context='VERTS')
bm.to_mesh(old.data)
bm.free()
old.data.update()
# The photograph establishes the landing. Flight depth, rear doors and the
# repetition on other floors are inferred from the 4.02 m floor spacing.
paint="白漆"
edge="深灰包边"
railmat="拉丝不锈钢"
floor_mat="厚德东梯 · 水磨石"
grain(floor_mat,"787b75","c9cbc0",.34,156,.00024)
wall_mat="厚德 · 浅蓝氟碳板"
for x0,x1 in [(-6.12,-2.93),(2.93,13.58)]:
    box((x0+x1)/2,8.995,-.06,x1-x0,17.21,16.51,wall_mat)
box(0,11.55,-.06,5.86,12.1,16.51,wall_mat)
for sign in (-1,1):
    box(sign*2.88,2.97,.01,.12,5.1,16.37,paint)
box(0,1.59,16.17,5.85,7.79,.18,paint)
cyl(.73,-2.56,.03,.196,16.31,paint,36)
for level in range(5):
    z=.173+4.02*level
    outline=[(2.919,0.19),(-2.919,.19)]
    outline.extend((2.919*cos(pi+j*pi/36),3.116*sin(pi+j*pi/36)) for j in range(37))
    poly(outline,z-.174,.174,floor_mat)
    cyl(.73,-2.56,z,.21,.117,edge,32)
    if level==4:
        break
    def arc(j,r=0):
        a=pi+pi*j/36
        return ((2.823+r)*cos(a),(2.984+r)*sin(a))
    for j in range(36):
        a,b=arc(j),arc(j+1)
        for height,r in [(.275,.009),(.52,.009),(.765,.009),(1.045,.026)]:
            rod((*a,z+height),(*b,z+height),r,railmat,10)
        x,y=arc(j,.068)
        u,v=arc(j+1,.068)
        poly([(x,y),(u,v),arc(j+1,.103),arc(j,.103)],z,.086,edge)
    for j in range(0,37,4):
        x,y=arc(j)
        cyl(x,y,z,.019,1.042,railmat,12)
        cyl(x,y,z,.046,.031,railmat,12)
    box(0,4.502,z+1.867,5.74,1.932,.143,floor_mat)
    box(0,5.447,z+2.01,1.86,.063,2.01,edge)
    for side in (-1,1):
        y0=.19 if side==-1 else 3.536
        rise=z if side==-1 else z+2.01
        for step in range(12):
            y=y0-side*(step+.5)*.27883
            top=rise+(step+1)*.1675
            box(side*.829,y,top-.19,1.52,.279,.19,floor_mat)
            box(side*.829,y+side*.119,top+.0002,1.47,.023,.002,edge)
            if step%2==0:
                cyl(.106*side,y,top,.017,.952,railmat,10)
        for railz,r in ((.5,.012),(.96,.029)):
            rod((.106*side,y0,rise+railz+.084),(.106*side,y0-side*3.346,rise+2.01+railz+.084),r,railmat)
stair=flush("厚德东梯 · 弧窗平台与双跑梯")
stair["依据"]="P1034213-frame，楼层未核。背面梯段及平台进深按开间推定。"
# Retain the fitted wall's dimensions, but separate this window from the
# opaque classroom spandrels used elsewhere in the same building.
glazing="厚德东梯 · 青灰夹胶"
p=mat(glazing,"a2c5c2",.088)
p.inputs['Transmission Weight'].default_value=1
p.inputs['IOR'].default_value=1.47
clear=node('BsdfTransparent',-300,-240)
clear.inputs[0].default_value=(.79,.91,.89,1)
mix=node('MixShader',260,-74)
mix.inputs[0].default_value=.72
link(p.outputs[0],mix.inputs[1])
link(clear.outputs[0],mix.inputs[2])
link(mix.outputs[0],N.get('Material Output').inputs[0])
slot=next(x for x in old.material_slots if x.material and '蓝绿幕墙' in x.material.name)
slot.material=M[glazing]
