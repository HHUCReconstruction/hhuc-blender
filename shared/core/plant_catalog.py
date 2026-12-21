plants = {}
for key in ["tree_small", "jacaranda", "shrub", "fern", "绿篱 ·", "麦冬", "草甸", "grass_medium"]:
    plants[key] = sorted(
        set([o.data for o in s.objects if o.name.startswith(key)]), key=lambda m: m.name
    )
