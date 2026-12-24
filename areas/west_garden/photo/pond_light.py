"""2023 师泽亭风景: square stone posts stand above the low sloping parapets."""
collection=s.objects['西园 · 池腰石桥与两端踏步'].users_collection[0]
T=W@pose(-124.3222,9.8336,0,-.004)
top='西园 · 花岗岩桥柱'
grain(top,'66645d','aca99e',.73,46,.0014)
for i in (-1,1):
    for j in (-1,1):
        x,y=i*.802,j*1.657
        box(x,y,.73,.207,.217,.515,top)
        box(x,y,1.244,.213,.223,.036,top)
        box(x,y,.825,.219,.231,.054,'西园 · 润湿的桥侧石')
        box(x,j*3.16,.373,.191,.19,.475,top)
        box(x,j*3.16,.847,.195,.194,.026,top)
flush('西园石桥 · 方望柱与压顶',.005)
water=M['西园 · 近岸细波与倒影']
surface=next(n for n in water.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
surface.inputs['Roughness'].default_value=.105
surface.inputs['Metallic'].default_value=.018
surface.inputs['Coat Weight'].default_value=.2
