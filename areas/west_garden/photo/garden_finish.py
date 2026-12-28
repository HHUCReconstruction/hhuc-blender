"""Only surveyed garden objects receive these finishes. Never recolour generic campus slots."""
component("survey_detail")
component("garden_metres")


def garden_masonry():
    brown = garden_tile("slate","条石凿纹",(127,124,118),1.26,.793,"stone",153)
    charcoal = garden_tile("dark","背水灰麻",(94,91,87),1.13,.727,"stone",158)
    pier = garden_tile("column","桥柱青麻",(145,142,133),.92,.745,"granite",165)
    pale = garden_tile("slab","浅色火烧板",(181,180,172),.98,.783,"granite",516)
    surface = garden_tile("setts","园路水洗石",(117,117,110),.91,.807,"granolithic",246)
    wood = garden_tile("rafters","褐木清漆",(91,60,46),.67,.531,"wood",191)
    red = garden_tile("vermilion","朱柱旧漆",(142,62,49),.72,.529,"wood",215)
    facing = {"西园 · 花岗岩桥柱":pier,"西园 · 润湿的桥侧石":charcoal,"水园 · 斧凿灰麻":pier,
              "水廊 · 深灰石板":surface,"师泽亭 · 紫褐木构":wood,"师泽亭 · 旧漆与裸木":red,
              "乐水园 · 断面浅灰条石":pale,"花廊 · 院内方板":garden_tile("terrazzo","花圃洗石方砖",
              (115,111,103),.725,.762,"granolithic",309,1024),
              "花廊 · 旧白灰":garden_tile("yard","花圃雨淋旧白灰",(158,155,148),1.93,.9,"yard",311),
              "花廊 · 湿墙脚":charcoal,"花廊 · 小青瓦":garden_tile("grey","院门青瓦",(75,73,69),.783,.84,"kiln",312,512),
              "花廊 · 草缝":garden_tile("soil","院内腐殖土",(72,68,45),.81,.93,"kiln",314,512)}
    for i in range(4):
        facing["西园 · 桥身条石 "+str(i+1)] = [brown,pier,brown,charcoal][i]
    for i in range(5):
        facing["林间 · 青灰地砖 "+str(i)] = surface if i!=1 else brown
    for i,tint in enumerate(((127,78,62),(140,88,71),(119,74,62))):
        m = garden_tile("fired"+str(i),"乐水园烧结砖 "+str(i+1),tint,.73,.827,"kiln",531+i,512)
        for k in range(i,7,3):facing["醉花樱 · 红砖 "+f"{k:02}"] = m
    garden_slots(("西园 · 对岸叠石","西园 · 池腰石桥","西园石桥 · 方望柱","西园 · 青砖两侧","西园 · 随坡青砖路",
                  "西园 · 南坡岔路","西园 · 水边靠背","师泽亭 · 两段台阶","师泽亭 · 雀替","师泽亭 · 三层放射",
                  "乐水园 · 十一跨","乐水园 · 花架凿面","乐水园 · 方亭石柱","乐水园 · 池腰砖面","乐水园 · 两端桥引",
                  "乐水园 · 树荫红砖","乐水园 · 五处红砖","南沿矮房 · 西小院","南花廊 · 草缝方板",
                  "南花廊 · 白尖桩"),facing)


garden_masonry()
