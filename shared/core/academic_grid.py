component("materials")
component("geometry")
M = {m.name: m for m in bpy.data.materials}
P = pose(0, 13.78, 0, -0.123).inverted() @ pose(89.5, -71.3, 0, atan2(0.844, 0.536))
W = P @ pose(-63, 159, 0, -pi / 2)
F = W @ pose(42.75, 35.7, 0, pi - atan2(98, 167))
random.seed(207)
R = random.uniform
choice = random.choice
C = {}
T = W
component("plant_catalog")
