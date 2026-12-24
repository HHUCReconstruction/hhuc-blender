"""Two-storey public hall. Heights are finished walking levels in metres."""
group("201 | 图书馆 · 门厅、回廊与两跑楼梯")
T = W
F0, F1 = 0.711, 3.665
ivory = "馆内 | 搪瓷白"
skirting = "馆内 | 深踢脚"
ink = "馆内 | 藏青门扇"


def block(x1, x2, y1, y2, z1, z2, material):
    assert x2 > x1 and y2 > y1 and z2 > z1
    box((x1+x2)/2, (y1+y2)/2, z1, x2-x1, y2-y1, z2-z1, material)


def span(a, b, base, width, height, material):
    v = Vector(b) - Vector(a)
    n = Vector((-v.y, v.x)).normalized() * (width * 0.5)
    poly([tuple(Vector(p) + n * k) for p, k in ((a,-1),(b,-1),(b,1),(a,1))],
         base, height, material)


def balustrade(a, b, z, pitch=1.39):
    a, b = Vector(a), Vector(b)
    v = (b-a).normalized()
    count = ceil((b-a).length / pitch)
    for j in range(count+1):
        q = a.lerp(b, j/count)
        cyl(*q, z, 0.021, 0.917, stainless, 12)
        cyl(*q, z, 0.044, 0.039, stainless, 16)
        if j:
            span(prev+v*0.035, q-v*0.035, z+0.127, 0.012, 0.624, clear)
            for t in (0.185, 0.699):
                for u in (prev+v*0.035, q-v*0.035):
                    box(*u, z+t, 0.065, 0.058, 0.034, stainless)
        prev = q
    for dz, radius in ((0.103, 0.014), (0.789, 0.017), (0.925, 0.032)):
        rod((*a,z+dz), (*b,z+dz), radius, stainless, 16)


def stairs(x, y, low, high, name, run=0.275, landing=1.24):
    # Two parallel 1.33 m flights with a true half landing. Access at the south end.
    delta = (high - low) / 18
    mid = low + 9*delta
    block(x, x+2.84, y+9*run, y+9*run+landing, mid-0.17, mid, stonewall)
    for flight in (0, 1):
        cx = x + 0.69 + 1.46*flight
        for j in range(9):
            z = low+(j+1)*delta if not flight else high-j*delta
            cy = y+(j+0.5)*run
            box(cx, cy, z-0.265, 1.38, run+0.005, 0.235, stonewall)
            box(cx, cy, z-0.032, 1.395, run+0.024, 0.032, floor)
            box(cx, cy+(-1 if not flight else 1)*0.11, z, 1.34, 0.017, 0.003, skirting)
            if j%2 == 0:
                for side0 in (-0.64, 0.64):
                    cyl(cx+side0, cy, z, 0.018, 0.886, stainless, 10)
        for dx in (-0.64, 0.64):
            rod((cx+dx, y+run*0.5, (low+delta if not flight else high)+0.88),
                (cx+dx, y+8.5*run, (mid if not flight else mid+delta)+0.88),
                0.031, stainless, 14)
    rail_y = y+9*run+landing-0.06
    balustrade((x+0.05, rail_y), (x+2.79, rail_y), mid)
    flush(name, 0.004)


def door(x, y, z, label, width=0.99):
    box(x, y, z, width+0.14, 0.12, 2.21, ink)
    frame(x, y-0.073, z, width+0.13, 2.21, 0.05, 0.068, stainless)
    box(x, y-0.069, z+0.026, width, 0.038, 2.1, ink)
    box(x, y-0.095, z+1.1, 0.21, 0.02, 0.79, skirting)
    frame(x, y-0.111, z+1.08, 0.25, 0.83, 0.014, 0.026, stainless)
    rod((x+0.37, y-0.14, z+1.03), (x+0.23, y-0.14, z+1.03), 0.018, stainless)
    box(x+0.84, y-0.043, z+1.48, 0.43, 0.055, 0.148, ink)
    box(x+0.84, y-0.074, z+1.522, 0.315, 0.008, 0.027, ivory)


hall = [(23.42,90.85), (34.10,90.85), (44.75,98.47), (43.31,100.15),
        (43.31,105.97), (23.42,105.97)]
poly(hall, F0-0.27, 0.27, floor)
for z in (F0, F1):
    block(21.74,23.54,92.34,94.96,z-0.18,z,floor)
    block(43.18,44.38,102.09,104.61,z-0.18,z,floor)
    for x in (21.9, 23.43, 43.26, 44.26):
        a, b = (92.35,94.95) if x < 30 else (102.1,104.6)
        for y in (a,b):
            box(x, y, z, 0.14, 0.107, 2.29, stainless)
        box(x, (a+b)/2, z+2.29, 0.146, b-a+0.12, 0.073, stainless)
    block(23.48,33.97,90.88,91.04,z,z+2.84,plaster)
    block(23.48,33.97,91.04,91.067,z,z+0.148,skirting)
    block(23.38,23.58,100.09,105.92,z,z+2.86,plaster)
    block(23.45,43.21,105.68,105.87,z,z+2.7,plaster)
    block(23.46,43.18,105.652,105.68,z,z+0.148,skirting)
    for x in (27.89, 34.91, 40.94):
        door(x,105.62,z,"后廊")
    for x in (30.8,37.68):
        box(x,105.659,z+2.08,1.21,0.05,0.37,ink)
        for j in range(12):
            box(x-0.55+j*0.1,105.622,z+2.086,0.021,0.043,0.353,stainless)

# 96.jpg: the curved stair head breaks the west rail; lockers stand behind it.
opening = [(26.49,94.15),(34.85,94.15),(41.28,98.84),(41.28,103.86),(26.49,103.86)]
south = [(23.44,90.93),(33.91,90.93),(44.58,98.59),(43.23,100.46),
         (41.28,100.46),(41.28,98.84),(34.85,94.15),(23.44,94.15)]
poly(south,F1-0.34,0.34,floor)
for x1,x2,y1,y2 in [
    (23.43,26.49,94.15,96.60), (23.43,26.49,100.20,103.86),
    (23.43,43.24,103.86,105.9), (41.28,43.24,100.46,103.86)
]:
    block(x1,x2,y1,y2,F1-0.34,F1,floor)
# The south end of the rail meets the curved half-wall at its tangent.
# The opposite rail goes straight to the return above the framed picture.
flare = [(26.49,94.15),(27.52,96.54),(27.52,96.60),(26.49,96.60)]
poly(flare,F1-0.34,0.34,floor)
edges = list(zip(opening, opening[1:])) + [
    ((26.49,103.86),(26.49,100.20)), ((27.52,96.54),(26.49,94.15))]
for a,b in edges:
    span(a,b,F1-0.55,0.182,0.55,plaster)
    span(a,b,F1-0.015,0.20,0.027,stonewall)
    balustrade(a,b,F1+0.012)
flush("中庭 · 双层回廊、石材腰梁及夹玻栏板", 0.0025)
run_part("stairwell")
for x,y in [(26.14,93.73),(30.92,93.73),(34.76,93.59),(38.17,96.08),(41.77,98.75),
            (41.77,104.23),(35.47,104.23),(26.17,104.23)]:
    for z in (F0,F1):
        if z == F0 and (x,y) not in [(26.14,93.73),(41.77,104.23),(26.17,104.23)]:
            continue
        box(x,y,z,0.387,0.387,2.725,plaster)
        box(x,y,z,0.403,0.403,0.128,skirting)
flush("中庭 · 石材方柱和深色踢脚",0.005)
# The diagonal front has a sheltered glass lobby and a stainless-steel door surround.
T = FR
box(-0.02,2.89,0.53,9.3,1.36,0.069,stone)
box(-0.99,2.51,0.599,3.93,0.555,0.009,"馆内 | 红管椅")
box(-0.03,3.28,2.58,9.35,0.295,2.802,plaster)
for x in (-3.98, -3.07, 1.65, 2.51, 3.37):
    box(x,3.05,0.612,0.023,0.106,1.93,stainless)
T = W
flush("门厅 · 入口门槛、地垫及内侧封檐",0.003)
