component("materials")
component("geometry")
M = {m.name: m for m in bpy.data.materials}
G = pose(0, 13.78, 0, -0.123)
P = G.inverted() @ pose(89.5, -71.3, 0, atan2(0.844, 0.536))
W = P @ pose(-63, 159, 0, -pi / 2)
inv = W.inverted()
