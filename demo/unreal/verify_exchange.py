"""Validate source placements and FBX coordinates independently of Unreal."""
import json
import re
from math import cos, sin, tau
from mathutils.bvhtree import BVHTree
import os
from pathlib import Path
import numpy as np
from io_scene_fbx import parse_fbx

root = Path(os.environ["HHUC_EXCHANGE"])
data = json.loads((root/"library.json").read_text(encoding="utf8"))
records = data['meshes']
materials = data['materials']
campus=data.get('campus',False)
assert campus == (os.getenv('HHUC_CAMPUS')=='1')
lights = [l for l in data['lights'] if l.get('library', True)]
if campus:
    assert all(min(l['watts'].values())>=0 for l in data['lights'])
    # Stadium noise in Blender must survive the conversion to UE material instances.
    sports = {'操场 · '+n for n in ('赭红胶粒','青绿塑胶','禁区草皮','褪色长绒草','干草区')}
    sports.update(('球场 · 白色划线','网球底场','网球蓝面','篮球蓝面','球场边区'))
    surfaces = {m['name']:m for m in materials.values() if m['name'] in sports}
    assert sports == set(surfaces), sports - set(surfaces)
    for name, surface in surfaces.items():
        assert set(surface['textures']) == set('DNR'), name
        assert all(0 < v < 1 for v in surface['repeat']), name
        assert all((root/'Textures'/path).is_file() for path in surface['textures'].values()), name
    # The paving units and hedge variants must not fall back to flat swatches.
    reviewed = {'园路 | 深色卵石','现场 · 厚德 大厅 · 米黄石灰岩','海苑 · 栗色木作'}
    for prefix, count in (('广场砖',8),('天井花砖',6),('修剪叶丛 · ',5)):
        reviewed.update(prefix+str(i) for i in range(count))
    finishes = {m['name']:m for m in materials.values() if m['name'] in reviewed}
    assert reviewed == set(finishes), reviewed - set(finishes)
    maps = set()
    for name, surface in finishes.items():
        assert set(surface['textures']) == set('DNR'), name
        assert all(.45 < v < 1.5 for v in surface['repeat']), name
        for texture in surface['textures'].values():
            with (root/'Textures'/texture).open('rb') as stream:
                header = stream.read(24)
            assert header[:8] == b'\x89PNG\r\n\x1a\n' and header[16:24] == (1024).to_bytes(4,'big')*2, texture
            maps.add(texture)
    assert len(maps) == 3*len(reviewed)
    print('VERIFIED',len(reviewed),'panorama finishes and',len(maps),'texture maps')
    facade=re.compile(r'(窗玻璃 \| \d+|公寓窗影\d+|外窗\d+|英才 \| 玻璃\d+(?: · V6)?|^玻璃\d+|'
                      r'阅览窗\d+|北排楼 · 绿玻璃|北门 · 翠色反射玻璃|为学 · 窗下磨砂玻璃)$')
    panes=[m for m in materials.values() if facade.search(m['name']) or m.get('pane')]
    assert len(panes)>=73 and {m.get('pane') for m in panes}=={'clear','bronze','etched','green'}
    for m in panes:
        assert m['kind']=='glass' and m['metal']==0 and 0<m['opacity']<.60, m['name']
        assert m['roughness']<(.4 if m['pane']=='etched' else .11),m['name']
    for landmark in ('塔楼 · 方形主楼、山墙、退台窗组与侧面检修梯','3 号楼 · 楼体、山墙、楼梯窗及屋顶'):
        spec,=[item for item in records.values() if any(o['name']==landmark for o in item['instances'])]
        assert any(materials[k].get('pane') for k in spec['slots']),landmark
        assert any(materials[k]['name']=='窗内 · 顶棚' for k in spec['slots']),landmark
    actual={o['name']:item for item in records.values() for o in item['instances']}
    if '文体馆一楼多功能厅 · 地面旋纹、吸声墙、格栅与双门' in actual:
        assert sum(k.startswith('文体馆一楼多功能厅 · ') for k in actual)==4
        hall=[item['watts'] for item in data['lights'] if item['name'].startswith('多功能厅 · 场灯 ')]
        assert len(hall)==12 and all(min(it.values())>0 for it in hall)
        panels={materials[k]['name']:materials[k] for label,obj in actual.items()
                if label.startswith('文体馆一楼多功能厅 · ') for k in obj['slots']}
        for finish in ('地面深咖花岗石','象牙白抛光砖','香槟金护柱','暖砂吸声面','蜜色竖木条',
                       '拉丝舞台围边','靛蓝高桌','石榴红高桌','黑褐木椅','绛红椅面'):
            assert set(panels['多功能厅 · '+finish]['textures'])==set('DNR'),finish
        assert panels['多功能厅 · 象牙白抛光砖']['roughness'] < panels['多功能厅 · 暖砂吸声面']['roughness']
        assert panels['多功能厅 · 拉丝舞台围边']['metal'] > .6
        screen=actual['文体馆内 · 端墙木饰面、立柱和吊屏']
        led,=[materials[k] for k in screen['slots'] if materials[k]['name']=='文体馆内 · 熄屏LED模组']
        assert led['metal']==0 and not led['emission'] and max(led['base'])<.015
        print('VERIFIED dark LED screen and ground floor hall')
    if '文体馆内 · 北侧主席台与两排桌椅' in actual:
        screens=actual['文体馆内 · 两翼入口及端窗洞口']
        fabric,=[materials[k] for k in screens['slots'] if materials[k].get('shade')=='roller']
        assert fabric['kind']=='glass' and 'pane' not in fabric and .5<fabric['opacity']<.6
        assert fabric['roughness']>.75 and fabric['metal']==0
        for name,count in (('文体馆广场 · 锥笼灯 ',4),('英才西门 · 树间路灯 ',2)):
            rows=[l['watts'] for l in data['lights'] if l['name'].startswith(name)]
            assert len(rows)==count and all(l['day']==0 and l['night']>0 for l in rows),rows
        for c in '文体馆':
            sign=actual['文体馆 · 立体字 '+c]
            face,=[materials[k] for k in sign['slots'] if materials[k]['name']=='文体馆 · 夜照钛金正面']
            glow=face['emission']
            assert glow and glow['day']==0 and glow['night']>.5,glow
        print('VERIFIED gym blinds, illuminated lettering and six exterior lights')
    if any(name.startswith('校道路牌 ') for name in actual):
        roads = ['若水路']*5 + ['书山路']*3 + ['学海路'] + ['求是路']*3
        labels = {f"校道路牌 {n:02d} · {road}" for n, road in enumerate(roads, 1)}
        assert {name for name in actual if name.startswith('校道路牌 ')} == labels
        assert not {'若水路 · 蓝杆、立体底座与原图牌面', '花坛南端 · 蓝杆路牌与实拍牌面'} & actual.keys()
        for label in labels:
            plate = actual[label]
            assert plate.get('tangents') and len(plate['instances']) == 1, label
            face, = [materials[k] for k in plate['slots'] if materials[k]['name'] == '校道路名 · 双面丝印']
            assert face['kind'] == 'print' and face['textures']['D'].endswith('.png'), label
    if "西园 · 步雲橋阴刻题名栏板" in actual:
        for label in ("乐水园 · 校友题名石","海苑 · 岸芷汀兰","厚德楼 · 草坪题名石与原照金字"):
            tablet = actual[label]
            assert tablet["tangents"] and tablet["triangles"]>240000,label
            stone, = [materials[k] for k in tablet["slots"]]
            assert stone["kind"]=="paving" and set(stone["textures"])==set("DNR")
            assert all(v.startswith("T_GW_tablet_") for v in stone["textures"].values())
        assert actual["海苑 · 狭长河塘"]["slots"]==actual["乐水园 · 东西相连的池塘"]["slots"]
        if "乐水园 · 题石左前的小树" in actual:
            assert actual["两侧路缘 · 入口处留空"].get("tangents")
            def centre(label):
                item, = [o for o in actual[label]["instances"] if o["name"]==label]
                return [row[3] for row in item["matrix"][:3]]
            x,y,z = centre("乐水园 · 校友题名石")
            tx,ty,_ = centre("乐水园 · 题石左前的小树")
            assert 295<tx<297<x<298.4 and 67.4<ty<y<70.28 and abs(z-.175)<.01
        cranes=actual["西园 · 展翼和俯首双鹤"]
        assert cranes['tangents'] and cranes['triangles']>20000
        assert all(materials[k]['garden']=='enamel' and set(materials[k]['textures'])==set('DNR') for k in cranes['slots'])
        for label in ("为学楼西 · 镜水双湾","乐水园 · 东西相连的池塘"):
            water,=[materials[k] for k in actual[label]['slots']]
            assert water['kind']=='water' and water['metal']==0 and 'N' in water['textures']
        sign=actual["为学正门 · 物联之心与悬挂校徽"]
        lit={materials[k]['name'].split(' · ')[-1]:materials[k]['emission']
             for k in sign['slots'] if materials[k].get('emission')}
        assert set(lit)=={'湖蓝灯面','红心灯面','透白灯面','校徽蓝'}
        assert all(m['night']>m['day']==0 for m in lit.values())
        assert lit['校徽蓝']['night'] < lit['透白灯面']['night']
    if "西园 · 捧书坐像" in actual:
        assert "西园 · 林间坐像轮廓推定" not in actual
        for label in ("西园 · 搀扶的师生与臂弯外套","师生 · 展翅长羽与扇尾",
                      "师生 · 镜框、镜腿与手杖","西园 · 捧书坐像","西园 · 坐像手中摊开的书页"):
            item = actual[label]
            assert item["tangents"] and len(item["slots"])==1,label
            mat = materials[item["slots"][0]]
            assert mat["kind"]=="solid" and mat["name"]=="西园 · 白石分区精雕",label
            assert mat["repeat"]==[1,1] and mat["metal"]==0 and set(mat["textures"])==set("DNR")
        assert "为学楼西 · 白砖两级台座" in actual
    if '活动中心 · 同层门厅与双侧入场口' in actual:
        for label,finish in (
                ('礼堂 · 观众席至第 04 排', '礼堂 · 靛蓝织物'),
                ('礼堂 · 观众席至第 22 排', '礼堂 · 石墨背壳'),
                ('礼堂 · 平进侧通道、浅木吸声带与疏散阶梯', '礼堂 · 淡桦吸声饰面'),
                ('长廊 · 膜下索夹、交叉撑、灯罩及檐沟', '园景实材 · 浅灰烤漆桁架')):
            slot,=[materials[k] for k in set(actual[label]['slots']) if materials[k]['name']==finish]
            assert set(slot['textures'])==set('DNR'),label
        peaks=[v for key,v in actual.items() if key.startswith('长廊 · 独立张拉膜峰')]
        assert len(peaks)==10
        for peak in peaks:
            membrane,=[materials[k] for k in peak['slots']]
            # UE uses its two-sided scattering model here without leaf dye or alpha cutouts.
            assert membrane['name']=='园景实材 · 张拉织膜' and membrane['kind']=='foliage'
            assert not membrane.get('leaf') and membrane['garden']=='canvas' and set(membrane['textures'])==set('DNR')
        for label,daylit in (('长廊天光 · 织膜漫射',True),('长廊檐下 · 桁架吊灯',False)):
            levels=[l['watts'] for l in data['lights'] if l['name'].startswith(label)]
            assert len(levels)==5 and all(w['day' if daylit else 'night']>0 and
                                          w['night' if daylit else 'day']==0 for w in levels)
        print('VERIFIED auditorium seats, acoustic panels, 10 membranes and day/night gallery lights')
    if '河苑 · 真窗墙裙与双梯洞口' in actual:
        assert '河苑 · 西侧双拱入口' not in actual and '河苑 · 民族餐厅西拱门与内隔墙' not in actual
        assert {'河苑 · 东面双拱与侧窗','河苑 · 西侧成组侧窗'} <= set(actual)
        # These are separate portals. An atlas loaded on an unrelated mesh does
        # not prove that the sign or the glass made it to the correct entrance.
        for label,required in (
            ('河苑 · 民族餐厅东拱门与内隔墙',{'餐厅印刷 · 民族餐厅绿底门额','门厅 · 无色夹胶'}),
            ('河苑 · 民族餐厅白桌与蓝色连凳',{'河苑 · 雾蓝连凳','食堂实材 · 奶油色耐火板'}),
            ('河苑 · 收餐处、蓝筐与梯旁超市',{'餐厅印刷 · 九斗粮、超市和收餐处','食堂 · 收餐筐'}),
            ('海苑 · 东侧架空廊与西门竖窗',{'餐厅印刷 · 九斗粮、超市和收餐处','门厅 · 无色夹胶'}),
            ('河苑 · 真窗墙裙与双梯洞口',{'食堂实材 · 灰底细粒水磨石','门厅 · 无色夹胶'})):
            finishes={materials[k]['name']:materials[k] for k in actual[label]['slots']}
            assert required <= finishes.keys(),(label,required-finishes.keys())
            for name in required:
                spec=finishes[name]
                if name.startswith('餐厅印刷'):
                    assert spec['kind']=='print' and 'D' in spec['textures'],name
                if name.startswith('食堂实材'):
                    assert spec['kind']=='paving' and set(spec['textures'])==set('DNR'),name
        print('VERIFIED Heyuan west arches, blue benches, market, terrazzo and Haiyuan west entry')
    if '卓越 · 11层环廊楼板' in actual:
        for school in ('商学院','河海大学物联网工程学院'):
            plate=actual['卓越 · 北门院牌 · '+school]
            assert plate.get('tangents')
            signs={materials[k]['name']:materials[k] for k in plate['slots']}
            steel=signs['卓越门厅 · 院牌银色拉丝不锈钢']
            assert steel['metal']>.8 and set(steel['textures'])==set('DNR')
            assert signs['卓越门厅 · 院牌炭黑丝印']['metal']<.1
        seat=actual['卓越 · HHUC · 蓝色软包字母座凳']
        upholstery,=[materials[slot] for slot in seat['slots']]
        assert upholstery['name']=='卓越实材 · 湖蓝细纹软包'
        assert upholstery['metal']==0 and upholstery['roughness']>.50
        assert set(upholstery['textures'])==set('DNR') and seat['tangents']
        assert actual['卓越 · 中柱两侧 · 落地木质陈列柜与青花瓶壁龛']['triangles']>0
        title=actual['卓越 · 先師孔子 · 红木题座和隶书金字']
        assert {'卓越陈设 · 淡金题字','卓越陈设 · 红木题座'} <= {materials[k]['name'] for k in title['slots']}
        for part in ('四面铸纹浮雕','四足双耳与折沿器身','金色回纹圆饰','黑漆束腰高座'):
            mesh=actual['卓越 · 方鼎 · '+part]
            assert mesh['triangles']>0 and mesh['tangents']
        tower=actual['卓越楼 · 九排标准层、侧塔、非对称屋顶与南墙']
        assert tower.get('tangents')
        glass,=[materials[k] for k in set(tower['slots']) if materials[k]['name']=='卓越外墙 · 蓝灰镀膜玻璃']
        assert glass['kind']=='glass' and 0 < glass['opacity'] < .6
        for i in range(1,12):
            for suffix in ('东西翼端走廊与门套','双侧梯厅与折返梯'):
                mesh=actual[f'卓越 · {i}层 · {suffix}']
                assert mesh.get('tangents') and mesh['triangles']>0
            if i>1:
                assert actual[f'卓越 · {i}层环廊楼板']['triangles']>0
                assert actual[f'卓越 · {i}层 · 米色墙裙与两端过道']['triangles']>0
        roof=actual['卓越 · 八乘五玻璃采光顶与两侧机房']
        assert any(materials[k]['kind']=='glass' for k in roof['slots'])
        surfaces=[m for m in materials.values() if m['name'].startswith('卓越实材 · ')]
        assert sum(set(m['textures'])==set("DNR") for m in surfaces)==5
        assert sum(m['kind']=='print' for m in surfaces)==2
        assert sum(l['name'].startswith('卓越室内 · 梯厅') for l in data['lights'])==22
        print('VERIFIED Zhuoyue 11 storeys, galleries, stairs and skylight')
    # Houde now has open window bays and separate full-depth rooms. The
    # old opaque room cards and their ceilings must not cover the new view.
    east=actual['东翼 · 四层教室与半圆玻璃楼梯间']
    slots={materials[k]['name']:materials[k] for k in east['slots']}
    if '厚德 · 透光弧顶与泛水' in actual:
        pane=slots['厚德东梯 · 青灰夹胶']
        assert pane['kind']=='glass' and 0<pane['opacity']<.2 and pane['roughness']<.11
        assert '窗内 · 顶棚' not in slots
        assert all(f'厚德 · {i}层房间、木门和家具' in actual for i in range(1,6))
        assert all(f'厚德 · {i}层楼板与内廊' in actual for i in range(1,6))
        for label in ('厚德 · M112白椅套、翻座与连排书桌','厚德 · 官方校徽和中英文校名',
                      '厚德 · 四层井边护栏和过桥','厚德 · 二楼校园剪影腰线'):
            assert actual[label]['triangles']>0,label
        assert any(materials[k]['kind']=='glass' for k in actual['厚德 · 透光弧顶与泛水']['slots'])
        assert '厚德 · 椭圆附楼二层会议室' not in actual
        for label in ('厚德 · 时钟屏左侧实墙与右侧楼梯','厚德 · 北翼双向梯与窗下基座',
                      '厚德 · 北翼梯前石坪与三道斜园路'):
            assert actual[label]['triangles']>0 and actual[label].get('tangents'),label
        oval=actual['西侧附楼 · 椭圆玻璃幕墙、横向饰带与弧形冠檐']
        assert any(materials[k]['name']=='门厅 · 无色夹胶' and materials[k]['kind']=='glass' for k in oval['slots'])
        for room in ('M112','二层报告厅'):
            for part,cover in [('白椅套、翻座与连排书桌','校名棉布椅套'),
                               ('白椅套、翻座与连排书桌','报告厅灰褐座面'),
                               ('木饰面、窗帘、舞台与条形吊顶','报告厅棕色褶帘'),
                               ('木饰面、窗帘、舞台与条形吊顶','报告厅穿孔吸声板')]:
                slots=actual['厚德 · '+room+part]['slots']
                assert any(materials[k]['name']=='厚德实材 · '+cover for k in slots)
        houde_surfaces=[m for m in materials.values() if m['name'].startswith('厚德实材 · ')]
        assert len(houde_surfaces)>=15 and all(set(m['textures'])==set('DNR') for m in houde_surfaces)
        assert not any(m['name']=='厚德 · 易拉宝' for m in materials.values())
        for kind in ('投影','白板'):
            spec=actual[f'厚德 · {kind}阶梯教室格栅灯盘、讲台与窗帘']
            assert any(materials[k]['name']=='窗内 · 顶棚' for k in spec['slots'])
            assert f'厚德 · {kind}阶梯教室三块座区和抽屉长桌' in actual
    else:
        assert any(m.get('pane') for m in slots.values()) and '窗内 · 顶棚' in slots
    # Read the exported transforms, independently of Blender visibility.
    if '工训门外 · 树干石灰涂层与嵌平井盖' in actual:
        eng={m['name']:m for m in materials.values() if m['name'].startswith('工训 · ')}
        transfers={m['name']:m for m in materials.values() if m['name'].startswith('工训实拍 · ')}
        assert not {'工训实拍 · blue12', '工训实拍 · sticker'}.intersection(transfers)
        for sample in ('left12','right12','plan12','intro12','medals12','show12','badge12','work12',
                       'post12','bin12','drip12','drip13'):
            panel=transfers['工训实拍 · '+sample]
            assert panel['kind']=='print' and panel['textures']['D'].startswith('T_Panel_'), sample
            assert not panel.get('emission'),sample
        facade=actual['工训 · 三层西翼、四柱门廊及两块实拍金属竖牌']
        assert eng['工训 · 中性薄玻璃']['key'] in facade['slots']
        assert eng['工训 · 中性薄玻璃']['pane']=='clear'
        for k in ('象牙抹灰','青灰墙裙','浅砂面柱','灰麻石踏步','门厅水磨石','旧场地0','坡道挡墙','彩钢','沥青防水层1'):
            assert set(eng['工训 · '+k]['textures'])==set('DNR'), k
        assert sum(n.startswith('工训南门 · 通道针叶树') for n in actual)==3
        assert sum(l['name'].startswith('工训楼梯 · 平台灯') for l in data['lights'])==3
        print('VERIFIED Engineering Centre: clear sections, packed finishes, stair lights and firs')
    grating=actual['若水旱喷 · 三道箅板与铜喷嘴']
    grate=grating['instances'][0]['matrix']
    for name in ('两侧内拱水帘','五束高喷与散沫'):
        jets=actual['若水水花 · '+name]
        assert jets.get('tangents') and all(materials[k]['kind']=='spray' for k in jets['slots'])
    assert len([l for l in data['lights'] if l['name'].startswith('若水旱喷 · ')
                and l['watts']['day']==0 and l['watts']['night']>0])==28
    assert materials[actual['若水旗台 · 五星红旗']['slots'][0]]['kind']=='flagCloth'
    for name in ('若水旱喷 · 火烧石分块与深色嵌带','红砖园路 · 竹林与多处分岔'):
        assert all(set(materials[k]['textures'])==set('DNR') for k in actual[name]['slots'])
    # The ring now contains both the pebble bed and its planted margins.
    ring = {materials[k]['name']: materials[k] for k in actual['卵石园路 · 绕树环道']['slots']}
    leaves = {'蔷薇 · '+n for n in ('阴叶','中叶','向阳叶')}
    grass_tips = {f'若水夏草 · 草叶 {i:02}' for i in range(8)}
    litter = {f'校道 · 散落叶 {i}' for i in range(5)}
    pebble = '若水园路 · 立嵌深色河卵石'
    assert set(ring) == leaves | grass_tips | litter | {pebble,'蔷薇 · 老枝'}
    assert ring[pebble]['kind']=='paving' and set(ring[pebble]['textures'])==set('DNR')
    assert all(ring[n]['kind']=='foliage' for n in leaves | grass_tips)
    assert all(set(ring[n]['textures'])==set('DR') for n in leaves)
    grass=next(m for m in materials.values() if m['name']=='若水广场 · 夏草')
    assert grass['kind']=='summerTurf' and set(grass['textures'])==set('DNRG')
    assert grass['repeat']==[96,96] and actual['若水草坪 · 汀步缝与弧形路缘草簇']['triangles']>50000
    print('VERIFIED Ruoshui jets, turf, grates, wet lights, print and paving')
    for name in ('金色地球仪','迎客松落地木屏'):
        art=actual['英才大厅 · '+name]
        assert art['tangents']
        image,=[materials[k] for k in art['slots'] if materials[k]['kind']=='print']
        assert image['textures']['D'].endswith('.png') and not image['emission']
        if name=='金色地球仪':
            assert image['metal']>.5
    for name in ('英才环廊 · 机电题字至南楼窗廊','英才电梯厅 · 二层电梯、蓝字墙与东向过道'):
        paints={materials[k]['name'] for k in actual[name]['slots']}
        assert '英才内装 · 科协铁门蓝漆' in paints and '英才内装 · 涂装木门' not in paints
    assert '连廊 · 蓝顶车棚与棚内电动车' in actual
    assert '绞刀座 · 研究中心原字金刻' in actual
    assert '心系河海 · 石根麦冬与右侧黄花' in actual
    stone=actual['心系河海 · 原石及阴刻金字']
    minerals={materials[k]['name']:materials[k] for k in stone['slots']}
    granite=minerals['英才内装 · 题名石紫褐花岗岩']
    assert set(granite['textures'])==set('DNR') and stone['triangles']>200000
    assert .4<minerals['题名石 · 刻槽贴金']['metal']<.75
    assert stone['bounds'][1][1]-stone['bounds'][0][1]>1.5
    lobby=actual['英才大厅 · 机电学院双语展墙与三排蓝匾']
    lobby_paints={materials[k]['name'] for k in lobby['slots']}
    assert {'英才内装 · 导视蓝','英才内装 · 白色印字','英才内装 · 铭牌银底'}<=lobby_paints
    assert '英才内装 · 机电深蓝烤漆' not in lobby_paints
    pair=actual['英才大厅 · 西门两侧山水瓷瓶']
    assert {'英才内装 · 山水瓷釉','英才内装 · 瓷瓶白釉'}<={materials[k]['name'] for k in pair['slots']}
    west=actual['英才西门 · 固定侧窗、半开玻璃门与防撞条']
    entrance={materials[k]['name']:materials[k] for k in west['slots']}
    assert entrance['英才 | 门厅净玻']['pane']=='clear'
    assert entrance['英才 · 缎面不锈钢']['metal']>.7
    assert '英才西门 · 河海大学机电工程学院' in actual
    assert '英才塔楼 · 后门、爬梯、双角天线和馈线架' in actual
    assert '英才北门 · 车道喇叭口与双弧缘石' in actual
    for number in range(1,7):
        floor=actual[f'英才北翼 · {number}F 走廊与门窗']
        assert floor.get('tangents')
        slots={materials[k]['name']:materials[k] for k in floor['slots']}
        assert slots['英才 | 门厅净玻']['pane']=='clear'
        assert slots['英才内装 · 拉丝铝']['metal']>.7
        for name in ('英才内装 · 米灰水磨石','英才内装 · 涂装木门'):
            assert set(slots[name]['textures'])==set('DNR')
    for core in ('西','北'):
        for k in range(1,6):
            assert f'英才{core}梯 · {k}至{k+1}层双跑' in actual
    for number in range(1,7):
        landing=actual[f'英才西梯 · {number}F 平台与北门']
        details={materials[k]['name']:materials[k] for k in landing['slots']}
        assert landing.get('tangents') and details['英才 | 门厅净玻']['pane']=='clear'
        assert set(details['英才内装 · 黄褐水磨石']['textures'])==set('DNR')
        if number==2:
            assert {'英才内装 · 科协铁门蓝漆','英才内装 · 指纹棱镜','英才内装 · 米黄柜机','英才内装 · 酒红扶手'}<=details.keys()
    for k in range(1,6):
        north=actual[f'英才北梯 · {k}至{k+1}层双跑']
        detail={materials[m]['name']:materials[m] for m in north['slots']}
        assert north.get('tangents') and detail['英才 | 门厅净玻']['pane']=='clear'
        assert {'英才内装 · 北梯乳白圆灯','英才内装 · 北梯蓝黑钢栏','英才内装 · 北梯铜压条'}<=detail.keys()
    for name,expected in (('二层电梯、蓝字墙与东向过道',('电梯细拉丝','层牌赭黄','ESTA 蓝色烤漆','机电深蓝烤漆','机电钴蓝烤漆')),
                          ('EC蓝门、门禁与内木门',('EC蓝漆','EC深色木门','指纹棱镜'))):
        mesh=actual['英才电梯厅 · '+name]
        assert mesh.get('tangents')
        assert {'英才内装 · '+key for key in expected}<={materials[m]['name'] for m in mesh['slots']}
    ec_door=actual['英才电梯厅 · EC蓝门、门禁与内木门']
    fu,=[materials[k] for k in ec_door['slots'] if materials[k]['kind']=='print']
    assert fu['name']=='英才内装 · EC门贴手书福字' and not fu['emission']
    assert fu['textures']['D'].endswith('.png')
    foyer=actual['英才科协 · 学术交流中心、等候椅与两侧木门']
    enamel,=[materials[k] for k in foyer['slots'] if materials[k]['name']=='英才内装 · 学术交流中心深蓝烤漆']
    red,green,blue=enamel['base']
    assert red<green and green*5<blue<.32 and not enamel['emission'],enamel
    cafe=actual['英才科协 · 咖啡屋四把藤椅、矮圆藤桌与黄桌']
    finishes={materials[k]['name']:materials[k] for k in cafe['slots']}
    assert set(finishes['英才内装 · 咖啡屋清漆浅木桌面']['textures'])==set('DNR')
    assert max(finishes['英才内装 · 咖啡屋黑漆桌腿']['base'])<.04
    studio=actual['英才科协 · 科技攀登计划工作室与证书墙']
    fixtures={materials[k]['name']:materials[k] for k in studio['slots']}
    sign=fixtures['英才内装 · 科协星空部门桌牌']
    assert sign['kind']=='print' and sign['textures']['D'].endswith('.jpg') and not sign['emission']
    excluded=set(actual['英才科协 · 215大创基地与蓝色工位']['slots'])
    for key in ('科协星空部门桌牌','深绿防静电台垫','显微镜象牙白烤漆','焊台黑砂漆','烙铁硅胶线','镀铬立柱与焊锡'):
        name='英才内装 · '+key
        assert name in fixtures and all(materials[k]['name']!=name for k in excluded)
    lounge=actual['英才科协 · 咖啡屋创梦墙、弧背沙发、吧台与灯管']
    inks=[materials[k] for k in lounge['slots'] if materials[k]['kind']=='wallTransfer']
    assert len({m['textures']['D'] for m in inks})==2
    assert all(m['textures']['D'].endswith('.png') and not m['emission'] for m in inks)
    assert not any('校园影像' in materials[k]['name'] for k in lounge['slots'])
    circuits=[e for e in data['lights'] if e['name'].startswith('英才室内 · ')]
    specials=[(n,m) for n,m in actual.items() if n.startswith(('英才EC · ','英才科协 · ','英才电梯厅 · '))]
    assert len(specials)==14,len(specials)
    for name,spec in specials:
        assert not any('校园影像' in materials[k]['name'] for k in spec['slots']),name
        assert spec.get('tangents') and len(spec['instances'])==1,name
    for row in (1,2,3):
        mesh=actual[f'英才EC · 第{row}排工位、隔板和方凳']
        finishes={materials[m]['name']:materials[m] for m in mesh['slots']}
        for item in ('EC浅灰隔板','EC灰白台面','EC榉木方凳'):
            assert set(finishes['英才内装 · '+item]['textures'])==set('DNR'),(row,item)
        if row<3:
            assert set(finishes['英才内装 · EC黑网布']['textures'])==set('DNR'),row
    for name in ('215大创基地与蓝色工位','科技攀登计划工作室与证书墙'):
        slots=actual['英才科协 · '+name]['slots']
        assert '英才内装 · 科协钴蓝布屏' in {materials[m]['name'] for m in slots}
    for k in (1,3,4,5,6):
        assert '英才内装 · 科协铁门蓝漆' not in {materials[m]['name'] for m in actual[f'英才西梯 · {k}F 平台与北门']['slots']}
    loop_parts={n for n in actual if n.startswith('英才环廊 · ')}
    assert len(loop_parts)==4,loop_parts
    for label,count in (('西窗廊',6),('南楼内廊',7),('连桥顶灯',6)):
        assert sum(e['name'].startswith('英才室内 · '+label+' ') for e in circuits)==count
    assert len(circuits)==87 and all(e['watts']['night']>e['watts']['day']>0 for e in circuits)
    plaza,=[e for e in circuits if '蓝字墙前' in e['name']]
    assert plaza['size'][0]<=1.15 and plaza['size'][1]<=.27
    lab,=[e for e in circuits if '大创基地入口' in e['name']]
    assert lab['position'][0]+lab['size'][0]/2 < 95.85-6.4
    assert all('窗内 · 顶棚'!=materials[k]['name'] for k in actual['广场北门 · 独立挑窗与凹入门洞']['slots'])
    paving=actual['英才西门 · 灰白格砖与错列红十字']
    assert len(paving['slots'])==5 and paving['triangles']>22000
    assert all(set(materials[k]['textures'])==set('DNR') for k in paving['slots'])
    print('VERIFIED Yingcai: glazed vestibule, nameplate, roof access, paving and curb returns')
    north=actual['西北外廊 · 北立面']
    assert any(materials[k].get('pane') for k in north['slots'])
    assert not any(materials[k]['name']=='窗内 · 顶棚' for k in north['slots'])
    for prefix,threshold in [('为学围护 · ',20),('为学楼板 · ',20),('为学楼梯 · ',21),
                             ('为学室内 · ',145),('为学衔接 · ',3),('为学通廊 · ',26),('为学窗墙 · ',3),('为学转角 · ',21)]:
        assert sum(name.startswith(prefix) for name in actual)>=threshold,prefix
    for title in ('北院分缝与双管','折桥东侧五开间','西直廊南端高窗'):
        slots=[materials[k] for k in actual['为学窗墙 · '+title]['slots']]
        assert any(m.get('pane') for m in slots),title
        assert any('铝框' in m['name'] for m in slots),title
    assert '为学西天井 · 首层水磨石与二层蓝色外廊' in actual
    for prefix in ('为学导视 · 物联网工程学院双语院名','为学导视 · BC交叉口团委','为学导视 · 团委文化墙','为学样间 · '):
        assert sum(name.startswith(prefix) for name in actual)==1,prefix
    # Review WX-02. Check the actual slots and image maps, not only the
    # existence of a room mesh with the expected name.
    fixture=actual['为学样间 · 吊顶灯排、窗帘盒和后墙设备']
    fixture_mats={materials[k]['name']:materials[k] for k in fixture['slots']}
    assert fixture_mats['为学 · 乳白荧光灯管']['emission']['day']>0
    assert fixture_mats['为学 · 格栅反光铝']['metal']>.65
    assert not fixture_mats['为学 · 哑光灯盘']['emission']
    # Painted backs must stay dark. Test the three real lamps separately
    # from the shared face, entrance diffusers and roof profiles.
    def wx_evening_check():
        projectors=[e for e in data['lights'] if e['name'].startswith('为学正门 · 楼名投光 ')]
        assert {e['name'][-1] for e in projectors}==set('为学楼') and len(projectors)==3
        for e in projectors:
            assert e['watts']['night']>e['watts']['day']==0
            assert e['forward'][2]>.88
            letter=actual['为学楼原字 · '+e['name'][-1]]
            slots={materials[n]['name']:materials[n]['emission'] for n in letter['slots']}
            face=slots['为学正门 · 楼名字面受光']
            assert face['night']>face['day']==0 and slots['蓝色烤漆楼名'] is None
        for front in ('正厅 · 落地玻璃与不锈钢拉手','为学衔接 · 正厅两侧柱廊与门扇'):
            assert any(materials[k]['name']=='为学正门 · 无框白玻' and materials[k].get('pane')=='clear'
                       for k in actual[front]['slots'])
        strips=actual['为学正门 · 雨篷及两翼灯线']
        illuminated={materials[n]['name'] for n in strips['slots'] if materials[n]['emission']}
        assert illuminated=={'为学正门 · 蓝白线灯','为学正门 · 西侧暖光槽','为学正门 · 投光灯透镜'}
        assert any(materials[n]['name']=='广场西路 · 补面沥青' for n in actual['为学正门 · 四级折角台阶']['slots'])
        rooms=[e for e in data['lights'] if e['name'].startswith('为学室内 · 格栅灯')]
        # The white diffuser finish is also used by Houde. Match only the
        # Weixue classroom collection to its individually switched circuits.
        tubes=[materials[k] for v in records.values() if v['instances'][0]['group']=='223'
               for k in v['slots'] if materials[k]['name'].startswith('为学 · 乳白荧光灯管')]
        assert len(tubes)==len(rooms)>=145
        for hour in ('day','night'):
            assert sum(t['emission'] is not None and t['emission'][hour]>0 for t in tubes)==sum(e['watts'][hour]>0 for e in rooms)
        print('VERIFIED Weixue facade lights and',len(rooms),'room circuits')
    wx_evening_check()
    desks=actual['为学室内 · 西南阶梯 1F-01 · 阶梯教室']
    byname={materials[k]['name']:materials[k] for k in desks['slots']}
    for title in ('浅榉木桌椅','曲木椅背','榉木压边'):
        assert set('DNR')<=byname['为学 · '+title]['textures'].keys()
    assert sum(k.startswith('为学消防 · ') for k in actual)==2
    assert '为学后厅 · 墙面校徽和楼层牌' in actual
    panel = actual['为学后厅 · 磨砂玻璃与透明校徽校名']
    film = {materials[k]['pane']: materials[k] for k in panel['slots']}
    assert set(film) == {'clear', 'etched'} and len(panel['slots']) == 2
    assert film['clear']['opacity'] < .1 < film['etched']['opacity']
    assert film['clear']['roughness'] < film['etched']['roughness']
    assert .05 < film['etched']['frost_cone'] < .25
    assert 'frost_cone' not in film['clear']
    assert [m for m in panes if 'frost_cone' in m] == [film['etched']]
    print('VERIFIED',len(panes),'transmissive window materials, recessed facades and Weixue interiors')
    assert len({l['name'] for l in data['lights']})==len(data['lights'])>250
    assert any(l['name'].startswith('海苑餐区') for l in data['lights'])
assert data['units']=='m' and data['fbx_units']=='cm' and data['axes']=='RH_Z_UP'
assert len({l['name'] for l in lights})==len(lights)==135
assert sum(l['name'].startswith('窗内 · 格栅灯组') for l in lights)==18
assert not any(m['name'].startswith('阅览 · 远窗微光') for m in materials.values())
assert all(0<=l["watts"]["day"]<=l["watts"]["night"] for l in lights)
assert len(set(l['circuit'] for l in lights))==6
assert sum(l['name'].startswith('校史陈列馆 · 展墙洗光') for l in lights)==4
assert sum(o['name'].startswith('校史陈列馆 · ') for spec in records.values() for o in spec['instances'])==3
profiles=np.asarray(data['profiles'])
assert profiles.ndim==3 and profiles.shape[1:]==(3,3) and len(profiles)>20
lengths=profiles[:,1]-profiles[:,0]
assert np.isfinite(profiles).all() and np.min(np.linalg.norm(lengths,axis=1))>.01
assert np.allclose(np.linalg.norm(profiles[:,2],axis=1),1,atol=.0001)
assert np.max(np.abs(np.sum(lengths*profiles[:,2],axis=1)))<.0001
assert any(s['name']=='馆外 | 檐口蓝白灯带' and s['emission']['night']>s['emission']['day']==0
           for s in materials.values())
facades=[s for s in materials.values() if s['name'].startswith('图书馆 · 瓷砖')]
assert len(facades)>=3 and all(set(s['textures'])-{'W'}=={'D','N','R'} for s in facades)
assert len({s['textures']['D'] for s in materials.values() if '校园影像' in s['name']})==24
assert len([s for s in materials.values() if s['kind']=='glass'])>=4
assert all((root/'Textures'/f).stat().st_size>1024 for s in materials.values() for f in s['textures'].values())
assert all(set(s['textures'])=={'D','N','R'} for s in materials.values() if s['name']=='路面 | 沥青')
for road in ('路面 | 沥青','广场西路 · 补面沥青'):
    surface,=[s for s in materials.values() if s['name']==road]
    assert all('asphalt_02_' in surface['textures'][k] for k in 'DNR')
# Check the actual triangulated FBX in metres, after cropping and unit
# conversion. The four outlying covers in the campus build are off-map here.
inlets = {
    "路口 · 停车线、树池与石材侧石": (.058, [(x,73.33,.329,0) for x in (30.55,52.96)]),
    "转角圆弧路缘和东侧人行道": (.145, [(56.50,97.92,.282,0)] +
        [(x,y,r,d) for y in (103.64,116.30) for x,r,d in ((56.88,.365,0),(57.934,.2885,.356))]),
    "活动中心 · 林荫路、门前网格线与长廊下的排水井": (.102, [(x,178.725,.32,0) for x in (3.671,-16.31,-30.576)]),
}
if campus:
    inlets['两条校道 · 路面与缩缝']=(None,[(x,y,.392,0) for x,y in
        [(-139,64.9),(-96.77,66.4),(302.44,59.3),(249.57,61.4)]])
def check_inlets(name, vertices, geometry, transform):
    height, covers = inlets[name]
    coord = (vertices * .01) @ transform[:3,:3].T + transform[:3,3]
    raw = next(el for el in geometry.elems if el.id == b'PolygonVertexIndex').props[0]
    idx = np.array(raw).reshape(-1,3)
    assert (idx[:,2]<0).all()
    idx[:,2] = ~idx[:,2]
    tree = BVHTree.FromPolygons(coord.tolist(),idx.tolist(),all_triangles=True)
    for x,y,r,d in covers:
        # On graded roads fit the surrounding pavement at 12 points beyond
        # the rim. Do not use its centroid height for a distant drain.
        if height is None:
            samples=[]
            for j in range(12):
                px=x+(r+.08)*cos(tau*j/12)
                py=y+(r+.08)*sin(tau*j/12)
                hit=tree.ray_cast((px,py,.23),(0,0,-1),.21)[0]
                assert hit is not None,(name,px,py)
                samples.append((px-x,py-y,1,hit.z))
            samples=np.asarray(samples)
            plane=np.linalg.lstsq(samples[:,:3],samples[:,3],rcond=None)[0]
            assert max(abs(samples[:,:3]@plane-samples[:,3]))<.00004,(x,y,plane)
        for i in range(24):
            u,v = cos(tau*i/24),sin(tau*i/24)
            if d:
                m = max(abs(u),abs(v))
                u,v = u/m,v/m
            for offset in (.018,-.015,-.032,-.07):
                dx,dy=(r+offset)*u,((d or r)+offset)*v
                grade=height if height is not None else np.dot(plane,[dx,dy,1])
                start = (x+dx, y+dy, grade+.06)
                hit = tree.ray_cast(start,(0,0,-1),.07)[0]
                assert hit is not None, (name,start)
                diff = (hit.z-grade)*1000
                assert -4.1 < diff < .08, (name,start,diff)
                if offset==-.032:
                    assert diff < -3.3, (name,"missing seam",start,diff)
    return len(covers)


verified_cutouts=0
verified_drips=0
verified_covers=0
names=set()
triangles=0
for key,spec in records.items():
    path=root/'Meshes'/(key+'.fbx')
    doc,version=parse_fbx.parse(str(path))
    children=next(el for el in doc.elems if el.id==b'Objects').elems
    geo,=[el for el in children if el.id==b'Geometry']
    verts=np.asarray(next(el for el in geo.elems if el.id==b'Vertices').props[0]).reshape(-1,3)
    assert np.isfinite(verts).all()
    bounds=np.array([verts.min(axis=0),verts.max(axis=0)])*.01
    assert np.allclose(bounds,spec['bounds'],atol=.0001),key
    item=spec['instances'][0]
    if campus and item['name'].startswith('校道路牌 '):
        # Compare the two printed UV strips with the actual world-space
        # coordinates surviving triangulation, including the oblique junction.
        def array(layer, name):
            return np.asarray(next(e for e in layer.elems if e.id == name).props[0])
        mat = next(e for e in geo.elems if e.id == b'LayerElementMaterial')
        uv = next(e for e in geo.elems if e.id == b'LayerElementUV')
        ink, = [i for i, k in enumerate(spec['slots']) if materials[k]['name'] == '校道路名 · 双面丝印']
        painted = array(mat, b'Materials') == ink
        indices = array(geo, b'PolygonVertexIndex').reshape(-1, 3).copy()
        indices[:, 2] = ~indices[:, 2]
        corners = array(uv, b'UV').reshape(-1, 2)[array(uv, b'UVIndex')].reshape(-1, 3, 2)[painted]
        xf = np.asarray(item['matrix'])
        points = verts[indices[painted]] * .01 @ xf[:3, :3].T + xf[:3, 3]
        bands = np.floor((1 - corners[:, :, 1]) * 8).astype(int)
        first = 2 * ('若水路', '书山路', '学海路', '求是路').index(item['name'].split(' · ')[-1])
        assert set(bands.flat) == {first, first + 1} and (bands == bands[:, :1]).all(), key
        for row in (first, first + 1):
            x, y, z = points[bands == row].T
            u, v = corners[bands == row].T
            along = x if first == 0 else y
            assert np.ptp(along) > .90 and np.ptp(z) > .32, key
            assert np.corrcoef(u, along)[0, 1] * (-1 if row % 2 else 1) > .999, key
            assert np.corrcoef(v, z)[0, 1] > .999, key
    if campus and item['name'].startswith('若水水花 · '):
        layers=[el for el in geo.elems if el.id==b'LayerElementUV']
        assert len(layers)>=2,item['name']
        ids=np.asarray(next(el for el in layers[1].elems if el.id==b'UV').props[0])[::2]
        begin,end=(135,136) if '低雾' in item['name'] else (5,135) if '水帘' in item['name'] else (0,5)
        assert np.array_equal(np.unique(ids),np.arange(begin,end)),item['name']
    if campus and item['name'].startswith('若水水花 · ') and '低雾' not in item['name']:
        # The bounding-box centre is offset by wind and is NOT a nozzle.
        # Transform actual FBX vertices to site metres, and require a ring
        # of vertices at every nozzle on the three grate centre lines.
        xf=np.array(item['matrix'])
        base=(verts*.01)@xf[:3,:3].T+xf[:3,3]
        foot=base[np.abs(base[:,2]-.047)<.009,:2]
        rows=((-2.85,65,.245),(2.85,65,.245)) if '水帘' in item['name'] else ((0.,5,2.04),)
        for offset,count,pitch in rows:
            for i in range(count):
                tip=(grate[0][3]-offset,grate[1][3]+(i-(count-1)/2)*pitch)
                assert np.count_nonzero(np.linalg.norm(foot-tip,axis=1)<.037)>=4,(item['name'],tip)
        print('VERIFIED nozzle centres',item['name'],sum(n for _,n,_ in rows))
    models=[el for el in children if el.id==b'Model']
    assert len(models)==1
    for n in models[0].elems:
        if n.id!=b'Properties70':
            continue
        for p in n.elems:
            if p.props[0]==b'Lcl Scaling':
                assert np.allclose(p.props[-3:],[1,1,1]),(key,p.props)
    slots={el.props[1].split(b'\0')[0].decode() for el in children if el.id==b'Material'}
    assert slots==set(spec['slots']) and slots<=materials.keys(),key
    if spec.get('tangents'):
        for layer_id,field in ((b'LayerElementTangent',b'Tangents'),(b'LayerElementBinormal',b'Binormals')):
            layer=next(el for el in geo.elems if el.id==layer_id)
            basis=np.asarray(next(el for el in layer.elems if el.id==field).props[0]).reshape(-1,3)
            assert len(basis)==3*spec['triangles'] and np.isfinite(basis).all(),key
            assert np.linalg.norm(basis,axis=1).min()>.96,key
    if campus and item['name']=='若水广场 · 原笔阴刻与圆拱石背':
        layer=next(el for el in geo.elems if el.id==b'LayerElementMaterial')
        paint=np.asarray(next(el for el in layer.elems if el.id==b'Materials').props[0])
        gold,=[n for n,k in enumerate(spec['slots']) if materials[k]['name']=='碑文 | 描金']
        assert np.count_nonzero(paint==gold)==24231,key
        uv=next(el for el in geo.elems if el.id==b'LayerElementUV')
        coords=np.asarray(next(el for el in uv.elems if el.id==b'UV').props[0]).reshape(-1,2)
        assert np.isfinite(coords).all() and np.ptp(coords[:,0])>2.8,key
        print('VERIFIED Ruoshui lettering and continuous face UVs')
    if campus and spec is stone:
        layer=next(el for el in geo.elems if el.id==b'LayerElementUV')
        uv=np.asarray(next(el for el in layer.elems if el.id==b'UV').props[0]).reshape(-1,2)
        assert np.isfinite(uv).all() and np.ptp(uv,axis=0).min()>1.8,key
        layer=next(el for el in geo.elems if el.id==b'LayerElementMaterial')
        paint=np.asarray(next(el for el in layer.elems if el.id==b'Materials').props[0])
        gold=spec['slots'].index(minerals['题名石 · 刻槽贴金']['key'])
        assert np.count_nonzero(paint==gold)==82274,key
        print('VERIFIED original carved face assignments, stone UV span',np.ptp(uv,axis=0))
    if any('runoff' in materials[slot] for slot in slots):
        layers=[el for el in geo.elems if el.id==b'LayerElementUV']
        assert len(layers)>=2, (key,'Missing facade data on UV1')
        layer=next(el for el in layers if el.props[0]==1)
        assert next(el for el in layer.elems if el.id==b'Name').props[0]==b'HHUC_Drips',key
        uv=np.asarray(next(el for el in layer.elems if el.id==b'UV').props[0]).reshape(-1,2)
        assert np.isfinite(uv).all() and uv[:,0].min()>-.01 and uv[:,0].max()>.03,key
        verified_drips+=1
    if any('A' in materials[slot]['textures'] or materials[slot]['kind']=='wallTransfer' for slot in slots):
        layers=[el for el in geo.elems if el.id==b'LayerElementUV']
        assert layers, (key,'Missing UVs on a masked material')
        uv=np.asarray(next(el for el in layers[0].elems if el.id==b'UV').props[0]).reshape(-1,2)
        assert np.isfinite(uv).all() and np.ptp(uv,axis=0).min()>.001, key
        verified_cutouts+=1
    for ob in spec['instances']:
        if ob['group']=='prototype':
            continue
        name=ob['name']
        if name in ('东阅览室 · 三开间和退台','东阅览室 · 北窗','后翼 · 圆角窗侧阅览室',
                    '后院 · 三列连续窗','塔楼 · 两列高窗向采光顶','塔楼 · 后院五列方窗',
                    '塔楼 · 背部上层窗','五层阅览室 · 八开间逐层出挑'):
            palette={materials[t]['name'] for t in spec['slots']}
            assert '馆内 | 烟灰窗玻璃' in palette and '黑色密封胶' not in palette,name
        assert name not in names
        names.add(name)
        m=np.asarray(ob['matrix'])
        if name in inlets:
            verified_covers += check_inlets(name,verts,geo,m)
        assert np.isfinite(m).all() and np.linalg.det(m[:3,:3])>0
        basis=m[:3,:3]/np.linalg.norm(m[:3,:3],axis=0)
        assert np.allclose(basis.T@basis,np.eye(3),atol=.0001),name
    triangles+=spec['triangles']
for label in ('基站塔 · 钢桁架','圆弧塔内双跑楼梯','信箱','斜切蓝灰采光顶','退廊','馆名 01','校训 01'):
    assert any(label in n for n in names),label
if campus:
    scatter=json.loads((root/'scatter.json').read_text(encoding='utf8'))
    assert set(scatter)==set(data['scatter'])
    count=0
    for key,group in scatter.items():
        meta=data['scatter'][key]
        assert meta['instances']==group['instances']
        assert sum(len(v) for v in group['chunks'].values())==group['count']==meta['count']
        for prototype,rows in group['chunks'].items():
            assert records[prototype]['instances'][0]['group']=='prototype'
            points=np.asarray(rows)
            assert np.isfinite(points).all() and points.shape[1]==10 and points[:,7:].min()>0
            assert np.allclose(np.linalg.norm(points[:,3:7],axis=1),1,atol=1e-5)
        for item in group['instances']:
            assert item['name'] not in names
            names.add(item['name'])
            count+=group['count']
    for label in ('醉花樱','若水路梧桐','西门阔叶','东门','北门','英才','为学','海苑','河苑',
                  '礼堂 · 观众席','样板 · 玻璃阳台门','水塔','厚德','卓越','西园','文体馆','师生','跑道'):
        assert any(label in n for n in names),label
    assert len(names)>16000 and count>190000
    assert '校园 · 低空薄霭' not in names
    assert verified_drips>=65 and len([m for m in materials.values() if 'runoff' in m])==6
    assert all('英才楼黑体 · '+c in names for c in '英才楼')
    print('VERIFIED',verified_drips,'Weixue weathered meshes with separate drip UVs')
    for feature in ('为学后厅 · 台阶','为学后厅 · I ♥ HHU','南院 · 有盖单层','南院西厅','西南阶梯教室'):
        assert any(n.startswith(feature) for n in names),feature
    for feature in ('花池竖峰与配石','草地峰石与路边双石','卵石路口五瓣拼花','林缘红枫掌状叶',
                    '花池地被与峰脚小叶','常绿树冠外层细枝','常绿树下缘与石隙植丛','卵石路两侧草丛'):
        assert '为学中庭 · '+feature in names,feature
    court_maps=[m for m in materials.values() if m['name'].startswith('为学景石 · ')
                or m['name']=='为学中庭 · 嵌卵石']
    assert len(court_maps)==5 and all(set(m['textures'])==set('DNR') for m in court_maps)
    leaves=[m for m in materials.values() if m.get('leaf')]
    finishes=[m for m in materials.values() if m.get('finish')]
    assert len(leaves)>45 and len(finishes)>65
    decks=[m for m in finishes if m['finish']['kind']=='walkway']
    assert all(0<=m['runoff']<=.21 for m in materials.values() if 'runoff' in m)
    assert max(m['finish']['variation'] for m in decks)<.075
    assert len(decks)==4 and all(set(m['textures'])==set('DNRW') for m in decks)
    assert any(m['finish']['kind']=='bitumen' and 'N' in m['textures'] for m in finishes)
    assert len([l for l in data['lights'] if l['name'].startswith('为学后厅 · 格栅灯盘')])==2
    assert len({m['leaf']['weight'] for m in leaves})>=3
    assert all('W' in m['textures'] for m in leaves+finishes)
    assert all(m['kind']=='foliage' for m in leaves)
    assert all(m['finish']['specular']<.4 for m in finishes)
    print('VERIFIED',len(leaves),'leaf materials',len(finishes),'architectural finishes')
    print('VERIFIED',len(scatter),'point sets',count,'render instances')
assert verified_covers==(14 if campus else 10)
print('VERIFIED',verified_cutouts,'UV sets on masked meshes')
print('VERIFIED',verified_covers,'inset covers')
print('VERIFIED',len(records),'FBX',len(names),'instances',triangles,'source triangles',
      len(materials),'materials',len(data['lights']),'lights',len(profiles),'trim segments')
