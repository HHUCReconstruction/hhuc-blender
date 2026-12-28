"""Bridge inscription visible from the crane pond in DJI_0153 at 17.6 s."""
from pathlib import Path
from mathutils.geometry import tessellate_polygon
component("survey_detail")


def buyun():
    global T,collection
    collection = s.objects["西园石桥 · 方望柱与压顶"].users_collection[0]
    T = W @ pose(-124.3222,9.8336,0,-.004)
    granite,cut = "步雲橋 · 浅麻石","步雲橋 · 字底"
    for label,low,high in [(granite,"848381","bdbcb7"),(cut,"575953","92918a")]:
        grain(label,low,high,.78,24,.00072)
        M[label]["园林表面"] = "cut"
        M[label]["中间色"] = [(a+b)/2 for a,b in zip(rgb(low)[:3],rgb(high)[:3])]
    glyphs = json.loads((Path(__file__).parent/"buyun.json").read_text("utf8"))
    outline = [(-.615,1.455),(.615,1.455),(.615,2.108),(-.615,2.108)]
    paths = []
    for i,glyph in enumerate(glyphs):
        pts = np.concatenate(glyph)
        center = (pts.min(0)+pts.max(0))*.5
        size = np.ptp(pts,axis=0)
        for ring in glyph:
            paths.append([((x-center[0])*.242/size[0]+(i-1)*.388,
                           (y-center[1])*.192/size[1]+1.828) for x,y in ring])

    def skin(x,rings,paint,reverse=False):
        loops = [[Vector((a,b,0)) for a,b in ring] for ring in rings]
        coords = [(x,a,b) for ring in rings for a,b in ring]
        tris = []
        for a,b,c in tessellate_polygon(loops):
            normal = (Vector(coords[b])-Vector(coords[a])).cross(Vector(coords[c])-Vector(coords[a])).x
            if abs(normal)>1e-10:
                tris.append((a,c,b) if (normal<0)!=reverse else (a,b,c))
        build(coords,tris,paint)

    def sides(ring,x0,x1):
        n = len(ring)
        build([(x,a,b) for x in (x0,x1) for a,b in ring],
              [(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)],granite)

    # Tessellate the entire stone face with actual holes, then recess each
    # letter into that face. There is no floating ink or coplanar decal.
    skin(.87,[outline]+paths,granite)
    skin(.727,[outline],granite,True)
    skin(.860,paths,cut)
    sides(outline,.727,.87)
    for ring in paths:
        sides(ring,.87,.86)
    ob = survey_batch("西园 · 步雲橋阴刻题名栏板","DJI_0153 17.6 秒和 0154 19.7 秒。隶书字形、10 mm 阴刻深度推定。")
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=.000032)
    bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
    bm.to_mesh(ob.data)
    bm.free()
    ob.data.update()
    ob["题字"] = "步雲橋"
    ob["刻深 mm"] = 10
    T = W


buyun()
