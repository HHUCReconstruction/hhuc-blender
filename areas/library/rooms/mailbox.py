"""East-facing post box on the tiled ledge, from the 24 August 2023 detail."""
group("206 | 图书馆 · 东侧橱窗与室内展墙")
mail_station = W @ pose(55.532,98.426,0,pi/2)
T = mail_station
void = "馆外 | 信箱暗腔"
rim_paint = "馆外 | 信箱窗框"

# A single pedestal carries the case from below. The plate bears on the
# same tile top as the adjacent display uprights.
box(0,0,0.273,0.181,0.193,0.015,mail_post)
cyl(0,0,0.288,0.068,0.417,mail_post,36)
rod((0,0,0.645),(0,0,0.712),0.069,mail_post,36,0.105)
box(0,0,0.710,0.286,0.332,0.018,mail_post)
for u in (-0.067,0.067):
    for v in (-0.073,0.073):
        cyl(u,v,0.288,0.008,0.006,case_trim,6)

# Model the folded sides around the actual slot. Local negative Y faces
# the pavement. A small radius on the rear and front bends catches light.
for x in (-0.161,0.161):
    box(x,0,0.728,0.012,0.402,0.637,mail_paint)
box(0,0.195,0.728,0.311,0.012,0.636,mail_paint)
box(0,0,0.728,0.312,0.39,0.014,mail_paint)
box(0,-0.191,0.74,0.312,0.011,0.478,void)
box(0,-0.201,0.746,0.304,0.015,0.469,mail_paint)
for sign in (-1,1):
    box(0.136*sign,-0.194,1.217,0.039,0.014,0.137,mail_paint)
box(0,-0.194,1.309,0.234,0.014,0.045,mail_paint)
box(0,-0.159,1.215,0.24,0.006,0.102,void)
box(0,-0.186,1.217,0.235,0.067,0.01,rim_paint)
box(0,-0.21,1.303,0.247,0.029,0.008,mail_paint)
box(0,-0.194,1.354,0.312,0.014,0.011,mail_paint)
box(0,0,1.362,0.34,0.407,0.023,mail_paint)
for x in (-0.154,0.154):
    rod((x,-0.201,1.365),(x,0.201,1.365),0.016,mail_paint,16)
for z in (0.799,1.125):
    cyl(-0.154,-0.207,z,0.005,0.051,rim_paint,12)
# Small lock, pull, and a glazed card recess. No legible wording survives
# in the available close-up, so the card carries no invented inscription.
rod((0.067,-0.21,1.118),(0.067,-0.224,1.118),0.016,case_trim,20)
box(0.067,-0.225,1.111,0.003,0.003,0.014,void)
for z in (1.097,1.146):
    rod((-0.046,-0.205,z),(-0.046,-0.228,z),0.006,rim_paint,12)
cyl(-0.046,-0.228,1.097,0.006,0.049,rim_paint,12)
box(0,-0.211,0.829,0.161,0.008,0.124,void)
frame(0,-0.218,0.826,0.165,0.132,0.013,0.014,rim_paint)
box(0,-0.217,0.841,0.134,0.003,0.102,"馆内 | 书页")
box(0,-0.22,0.84,0.137,0.002,0.104,cabinet)
mail_object = flush("东廊 · 黄色信箱与独立底座",0.0017)
mail_object["参考"] = "2023-08-24 展廊近照、图书馆东边大路全景 60，尺寸由图估算"
T = W
