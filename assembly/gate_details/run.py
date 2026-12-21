component("gate_context")
for f in ["west", "east", "booth", "finish"]:
    T = W
    run_part(f)
    assert not verts, f

tolerance = 0.00003
component("verify_neighbors")
