changed = []
group("88 | 景石 · 若水广场与心系河海")


def remove9(o):
    changed.append(o.name)
    bpy.data.objects.remove(o, do_unlink=True)


def rs_inscribed_rock(rr):
    """Keep the traced lettering in one plane. Reconstruct the obscured foot
    from the unobstructed lawn view, not the outline of the foreground rock.
    """
    a, b = rr["pos"].T
    ed = rr["ed"]

    def smooth(t):
        t = np.clip(t, 0, 1)
        return t*t*(3 - 2*t)

    # The close-up is oblique. Above the signature the visible right edge
    # belongs to the main stone, below it the smaller stone hides the toe.
    x = (a - 251)*.00472 - .35*np.exp(-(a - 16)/31)
    x += .074*smooth((a-20)/58)*(1-smooth((a-365)/150))
    x -= .134*np.exp(-((a-58)/54)**2-((b-73)/47)**2)
    x -= .16*(1 - smooth((b - 48)/77))*np.exp(-((a - 100)/108)**2)
    x -= .18*smooth((b - 208)/103)*np.exp(-((a - 19)/32)**2)
    level = [185,205,226,246,266,281,294,309,324,342,351]
    visible = np.interp(b, level, [562,573,567,557,545,528,508,490,472,457,437])
    full = np.interp(b, level, [1.466,1.493,1.502,1.495,1.479,1.457,1.439,1.413,1.384,1.342,1.292])
    x += (full-(visible-251)*.00472)*smooth((a-390)/(visible-390))
    z = (356-b)*.0051 + .107*np.exp(-((b-45)/54)**2)
    z += .049*np.exp(-((a-61)/51)**2-((b-69)/32)**2)
    z -= .132*smooth((a-420)/150) + .146*smooth((b-290)/65)

    # A shallow, irregular front, a blunt left arris and a longer right shoulder.
    # Low-amplitude nonperiodic relief keeps the reading plane continuous.
    u = x/1.48
    h = (z-.74)/.95
    y = -.347 + .043*x + .046*h + .27*u**4 + .21*h**6
    y += .163*np.maximum(0., .80*u+.96*h-.56)**2
    rng = np.random.default_rng(1949)
    for pitch, depth in ((.52,.033),(.24,.014),(.102,.005),(.043,.0017)):
        i, j = (x+2)/pitch, (z+1)/pitch
        ix, iz = i.astype(int), j.astype(int)
        dx, dz = smooth(i-ix), smooth(j-iz)
        noise = rng.uniform(-1,1,(iz.max()+2, ix.max()+2))
        y += depth*sum(noise[iz+l,ix+k]*(dx if k else 1-dx)*(dz if l else 1-dz)
                       for k in (0,1) for l in (0,1))
    y += .0061*(1 - np.exp(-np.maximum(0, rr["dist"])/1.18))
    vertices = [np.column_stack((x,y,z))]
    # Cross sections first turn the edge, then taper into the buried back.
    sections = [ (1.016,1.012,.102), (1.022,1.005,.238), (1.010,.956,.410),
                 (.960,.89,.620), (.847,.783,.806), (.666,.622,.968),
                 (.423,.418,1.089), (.171,.164,1.168) ]
    # Filter the sampled outline around the perimeter. Extruding each
    # pixel step would leave ribs all the way down both sides.
    ring = np.column_stack((x[ed],z[ed],y[ed]))
    for j, (w, height, depth) in enumerate(sections):
        kernel = np.arange(-16,17)
        weights = np.exp(-.5*(kernel/(3.2 if j==0 else 4.7))**2)
        ring = sum(np.roll(ring,k,axis=0)*weight for k,weight in zip(kernel,weights/weights.sum()))
        a, b, face_depth = ring.T
        wear = w*(.017*np.exp(-((a+.88)**2+(b-.71)**2)/.33)
                  - .026*np.exp(-((a-.93)**2+(b-.27)**2)/.19))
        xx = a*(w+wear) - .083*(1-w)
        zz = (b-.56)*(height+wear) + .56 - .071*(1-height)
        yy = -.136 + depth + (face_depth+.136)*w + wear*.86
        vertices.append(np.column_stack((xx,yy,zz)))
    vertices.append([[-.083,1.075,.489]])
    return np.vstack(vertices)


def rs_flanking_stones():
    # Unlike the high central slab, the left rock has a short broken crest,
    # and the right outcrop slopes down almost to the grass at its far end.
    left = [(1,.32),(.96,.53),(.78,.886),(.69,.98),(.54,1),(.33,.947),
            (.14,.808),(.036,.539),(0,.305),(.094,.076),(.42,0),(.854,.03)]
    right = [(1,.25),(.93,.466),(.76,.724),(.54,.913),(.35,.988),(.221,.971),
             (.102,.886),(.032,.72),(.003,.376),(.052,.12),(.236,.013),(.742,0)]
    for profile, placement, size in [
        (left, (-2.136,.131,-.262,.122), (1.007,.896,.919)),
        (right, (2.102,.212,-.314,-.167), (1.485,1.031,1.084)),
        (left, (-1.721,.201,-.181,-.288), (.411,.338,.282)),
    ]:
        border = np.asarray(profile + [profile[0]])
        length = np.r_[0.,np.cumsum(np.linalg.norm(np.diff(border,axis=0),axis=1))]
        ticks = np.arange(29)*length[-1]/29
        outline = np.column_stack([np.interp(ticks,length,col) for col in border.T])
        yield placement, size, outline


# The Yingcai inscription and shoulder are built together in monuments/rock.py.
og = tree0("若水广场 · 不规则赭色主石")
BR = P @ pose(6.4, 46.5, -0.054, radians(-3)) @ Matrix.Rotation(-0.103, 4, "X")
print("Check Ruoshui frame", list(BR.inverted() @ og.matrix_world.translation), flush=True)
assert (BR.inverted() @ og.matrix_world.translation).length < 2
for ob in list(s.objects):
    if ob.name.startswith(("石刻 · ", "若水广场 · 不规则赭色主石", "题名石 · 左右两块配石")):
        remove9(ob)
T = BR
rr = np.load(D / "proof/ruoshui.npz")
v = rs_inscribed_rock(rr).tolist()
ed = rr["ed"]
ff = rr["f"].tolist()
mm = np.where(rr["gold"], "碑文 | 描金", "花岗岩 | 赭色题名石").tolist()
last = ed.tolist()
m = len(last)
for j in range(8):
    begin = len(rr["pos"]) + m*j
    idx = list(range(begin, begin+m))
    for k in range(m):
        t = (k + 1) % m
        ff.append((last[k], last[t], idx[t], idx[k]))
        mm.append("花岗岩 | 赭色题名石")
    last = idx
for j in range(m):
    ff.append((last[j], last[(j + 1) % m], len(v) - 1))
    mm.append("花岗岩 | 赭色题名石")
ob = mesh("若水广场 · 原笔阴刻与圆拱石背", v, ff, mm, True)
ob["题字来源"] = "V2 近照原笔轮廓，保留署名与题记，重算曲面刻槽"
ob["正面三角面数"] = len(rr["f"])
ob["刻金面数"] = int(rr["gold"].sum())
ob["外包尺寸 m"] = np.ptp(np.array(v), axis=0).tolist()
print("Ruoshui", ob["刻金面数"], list(ob["外包尺寸 m"]), flush=True)
for placement, size, outline in rs_flanking_stones():
    boulder("若水广场 · 入土配石", BR @ pose(*placement), outline, *size, "花岗岩 | 园石", power=.36)
T = BR
for i in range(25):
    x = R(-2.63, 2.508)
    plant(
        x, R(-0.586, -0.33), R(0.097, 0.188), R(0.235, 0.445), 0.039, tree0("麦冬 · 林缘"), "石根 · 麦冬"
    )
T = HD
