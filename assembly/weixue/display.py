# The aerial trees should also have their real canopies when inspecting the scene in Solid mode.
for ob in s.objects:
    if (
        ob.type == "MESH"
        and ob.display_type == "BOUNDS"
        and ob.name.startswith(("树冠 ", "复冠 ·", "为学 · "))
    ):
        ob.display_type = "TEXTURED"
