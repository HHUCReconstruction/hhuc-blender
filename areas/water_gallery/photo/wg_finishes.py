"""Whitewash, glazed tiles, iron lattice and backlit fabric in panorama 48."""
component("survey_detail")
component("garden_metres")


def wg_finishes():
    palette = {
        "长廊 · 白垩":garden_tile("chalk","廊墙石灰抹面",(218,216,207),2.67,.856,"lime",481),
        "长廊 · 黛瓦":garden_tile("tiles","黛瓦窑皮",(70,71,67),.85,.716,"kiln",482),
        "长廊 · 黑铁":garden_tile("iron","冰裂花格乌铁",(49,49,46),.48,.458,"oxide",483,512),
        "长廊 · 暖白透光涂层织膜":garden_tile("sail","张拉织膜",(225,223,211),.74,.68,"canvas",484,512),
        "长廊 · 亚光浅灰桁架":garden_tile("truss","浅灰烤漆桁架",(176,179,174),.83,.492,"oxide",485,512),
        "石材 | 浅灰":garden_tile("base","长廊勒脚",(145,143,135),1.42,.74,"granite",486),
    }
    garden_slots(("长廊 · 水字深槽","长廊 · 三道贯通","长廊 · 四面透空","长廊 · 冰裂纹","长廊 · 弧桁架",
                  "长廊 · 膜下索夹","长廊 · 独立张拉膜峰"),palette)


wg_finishes()
