"""Pink clusters are visible beyond the bamboo in DJI_0154. Counts are inferred."""
component("survey_detail")
component("garden_shrubs")


def west_flowers():
    global T,collection
    collection = s.objects["西园 · 拱桥两岸竹丛"].users_collection[0]
    T = W
    for j,(x,y,z,h,radius) in enumerate(((-122.88,16.57,.266,.78,.61),(-123.44,16.91,.26,.95,.56),
                                          (-123.59,16.12,.262,.64,.51),(-126.6,6.27,.242,.71,.62),
                                          (-127.06,5.72,.233,.87,.69))):
        spring_plant((x,y,z),h,radius,1546+j)
    ob = garden_batch("西园 · 竹后与桥堍杜鹃","DJI_0154、0159。花色和分布依航拍，株数和具体品种推定。")
    ob["株数"] = 5


west_flowers()
