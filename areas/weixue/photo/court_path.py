"""65 D and R show a dark flower in the pebble fork and brick around the planter."""
T = W
collection = s.objects["路网 · 中西天井卵石路"].users_collection[0]


def bend_court_path(o):
    # Move both sides of each strip by the same offset. No displacement at
    # the gallery, the western junction or the edge of the brick apron.
    xf=inv@o.matrix_world
    back=xf.inverted()
    for v in o.data.vertices:
        p=xf@v.co
        if -22.5<p.x<-7.5 and -12.9<p.y<-.45:
            weight=min(1.,(p.x+22.5)/5.5,(-7.5-p.x)/3.35)
            dx=np.interp(-p.y,[.45,1,1.8,2.7,3.8,5.3,6.7,8.7,10.2,11.7,12.9],
                         [0,.73,2.13,3.15,3.79,3.51,2.56,.75,-.29,-.18,0.])
            p.x-=weight*dx
            v.co=back@p
    if not o.name.endswith("收边"):
        # Reproject the UVs in metres so the pebbles stay round on bends.
        me=o.data
        layer=me.uv_layers.active
        for lp in me.loops:
            point=xf@me.vertices[lp.vertex_index].co
            layer.data[lp.index].uv=point.xy
    o.data.update()


for suffix in (""," · 收边"):
    bend_court_path(s.objects["路网 · 中西天井卵石路"+suffix])
pebble=M["园路 | 深色卵石"].copy()
pebble.name="为学中庭 · 嵌卵石"
M[pebble.name]=pebble
s.objects["路网 · 中西天井卵石路"].data.materials[0]=pebble
brick=M["园路 | 红灰交错路砖"].copy()
brick.name="为学中庭 · 旧红灰砖"
M[brick.name]=brick
for shader in brick.node_tree.nodes:
    if shader.type=='TEX_BRICK':
        for port,c in zip(('Color1','Color2','Mortar'),('765451','9a7970','443c37')):
            shader.inputs[port].default_value=rgb(c)
s.objects["路网 · 花池环路"].data.materials[0]=brick

# Concentric, edge-set cobbles form the rosette. Each has a shallow convex
# surface and rests just below the paving. Preserve the mortar between them.
def flower_inlay():
    rng=Random(6504)
    for i,color in enumerate(('37373b','42444b','aea595','d1c6b0','846562')):
        mat("为学中庭 · 拼花卵石"+str(i),color,.75)
    for j in range(18):
        r=.014+j*.026
        n=max(1,round(tau*r/.041))
        for k in range(n):
            a=(k+.45*(j%2))*tau/n
            flower=.394+.056*cos(5*a+.6)
            if r>flower: continue
            x,y=-13.56+r*cos(a),.57+r*sin(a)
            tang=Vector((-sin(a),cos(a),0))*rng.uniform(.017,.020)
            radial=Vector((cos(a),sin(a),0))*rng.uniform(.010,.013)
            shade=4 if j==0 else rng.choice((0,1) if 4<=j<=9 or flower-r<.031 else (2,3))
            centre=Vector((x,y,.057))
            ring=[centre+sin(i*tau/8)*tang+cos(i*tau/8)*radial for i in range(8)]
            steps=ring+[centre+(p-centre)*.75+Vector((0,0,.007)) for p in ring]
            steps.append(centre+Vector((0,0,rng.uniform(.009,.013))))
            build(steps,[(i,(i+1)%8,8+(i+1)%8,8+i) for i in range(8)]+
                  [(8+i,8+(i+1)%8,16) for i in range(8)],"为学中庭 · 拼花卵石"+str(shade))
    flush("为学中庭 · 卵石路口五瓣拼花")


flower_inlay()
