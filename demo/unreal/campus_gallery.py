"""Build the local campus contact sheet. Reference photos stay on the owner's drive."""
from pathlib import Path
from html import escape
import argparse
import json

HERE=Path(__file__).resolve().parent
VIEWS=json.loads((HERE/'roam/CampusViews.json').read_text('utf8'))
SECTIONS=[
('重点复核','houde-stair houde-glass weixue-vent yingcai-frame address west-bridge ruoshui-road ruoshui-square hall'),
('校门与道路','campus east-gate west-gate north-gate west-inscription west-avenue ruoshui-stone ruoshui-plaza'),
('教学楼与实训','weixue weixue-entrance weixue-south yingcai houde zhuoyue engineering sakura zhizheng'),
('图书馆','library library-atrium library-stair library-desks library-gallery library-roof library-cover library-rear'),
('活动与体育','student-center student-entrance water-gallery gym gym-south track pool water-tower'),
('园林与水岸','shize-pavilion sculpture leshui leshui-gallery haiyuan-flowers'),
('食堂与宿舍','haiyuan heyuan dining housing dorm-three dorm-room corridor')]
REFS={
    'houde-stair':'a/P1034213-frame','houde-glass':'p/厚德楼东边路','weixue-vent':'a/P1032240',
    'yingcai-frame':'a/P1045268','address':'a/P1032047','west-bridge':'p/师泽亭风景',
    'ruoshui-road':'19/p72','ruoshui-square':'d/P1046976','hall':'10/hall','campus':'11/all',
    'east-gate':'p/东门','west-gate':'p/西门外','north-gate':'p/北门外','west-inscription':'p/西门外',
    'west-avenue':'19/w6','ruoshui-stone':'p/旗杆1','ruoshui-plaza':'15/h704_2290',
    'weixue':'p/为学楼1BC间风景','weixue-entrance':'19/weixue','weixue-south':'p/为学楼1BC连廊',
    'yingcai':'y/DJI_0345','houde':'p/厚德楼门口','zhuoyue':'15/p716','engineering':'p/工程中心',
    'sakura':'13/p275','zhizheng':'11/airm','library':'l/old221','library-atrium':'l/main',
    'library-stair':'l/st51.4','library-desks':'l/old571','library-gallery':'l/display',
    'library-roof':'l/old629','library-cover':'l/entry','library-rear':'l/n1378',
    'student-center':'10/centers','student-entrance':'10/center','water-gallery':'10/east',
    'gym':'19/gymfront','gym-south':'p/体育馆西边路','track':'10/track','pool':'d/DSC05327',
    'water-tower':'p/水塔','shize-pavilion':'15/p660','sculpture':'15/stat_detail',
    'leshui':'15/lspond','leshui-gallery':'15/gallery','haiyuan-flowers':'d/P1046049',
    'haiyuan':'10/hai','heyuan':'10/heyuan','dining':'10/one','housing':'11/all',
    'dorm-three':'11/third2','dorm-room':'11/room','corridor':'11/corridor'}
NOTES={
    'houde-stair':'原片能确认弧窗、靠窗立柱、平台和栏杆。楼层、背面的梯段和进深按层高推定。',
    'houde-glass':'对照楼梯间外侧，内侧平台和钢栏透过夹胶玻璃可见。相邻教室仅有外观。',
    'weixue-vent':'按照片补上百叶、两根雨水管和压边。保留原模型开间，不同窗组的百叶长度有差别。',
    'yingcai-frame':'对照金属细框、密封条和挂线。照片为黄昏，模型为日景。校外楼群按要求不建。',
    'address':'核对东门右侧蓝色门牌的路名、门号、邮编和包边。',
    'west-bridge':'在全景中看桥身两侧的石柱与压顶。水面反射由两种渲染器分别计算。',
    'ruoshui-road':'核对梧桐树干、下部刷白、林荫和路面伸缩缝。路面另参考 2023 年 3 月移动延时。',
    'ruoshui-square':'按英才楼楼顶夏季实拍调整局部草色。检查汀步、旗台与树线，照片拍摄方向不同。',
    'hall':'核对舞台、台口吊灯和座席。修正南墙穿入的树枝，灯光强度为估计值。',
    'campus':'航拍仅覆盖部分校区。模型保留校内建筑和已有道路，校外楼群已移除。',
    'ruoshui-stone':'参考旗杆一带环境，照片不能确认石上每一笔字。',
    'leshui':'照片只覆盖部分岸线，水面反射和水草密度为近似。',
    'gym-south':'原片仅参考文体馆周边道路，南侧附楼的屋面按原模型保留。',
    'weixue-south':'原片为连廊，只覆盖模型中的部分场地。',
    'yingcai':'2023 年 6 月倾斜摄影，主要看院落、体量和屋面退台。',
    'library-cover':'实拍为入口环境。井框与路面高差另用几何截面检查。',
    'library-rear':'2025 年航拍仅用于核对楼体及退廊。未按搬迁后植被布景。',
    'library-roof':'从馆内参考采光顶。基站位于塔楼上方，漫游可继续升高查看。',
    'library-gallery':'核对展廊、开窗和信箱。展板为重新编排的校园照片。',
    'pool':'搬迁后的照片仅参考泳池建筑和围护，水色不作为实测依据。',
    'haiyuan-flowers':'原片为海苑池岸和树线，只作周边环境参考。花期和密度为模拟。',
    'dorm-room':'独立寝室样板，置于场地下方。窗外景色和家具位置仅作示意。',
    'corridor':'独立走道样板。室内照度没有实测，未逐层布置宿舍。',
    'zhizheng':'北部楼群航拍，仅供比对屋面和相邻建筑。',
    'sculpture':'核对两个人物、手势与飞鸟位置。人物五官和衣褶仍为近似。',
    'sakura':'参考树阵、绿篱和题名石。花量按盛花期表现。'}


def build(output,library):
    media=library/'河海大学常州校区影像素材'
    roots={'a':media/'2023 校园实拍（第一批）','d':media/'校园实拍（第二批）/照片',
           'p':media/'2023 全景图 101 张','l':output.parent/'refs',
           'y':media/'倾斜摄影/2306 英才楼倾斜摄影'}
    keys=[k for _,group in SECTIONS for k in group.split()]
    assert len(keys)==len(set(keys)) and set(keys)==set(VIEWS)==set(REFS)
    shots={k:VIEWS[k]['label'] for k in keys}
    more=['evening--east-gate','evening--library','night--library','night--library-atrium','night--dining','night--hall']
    required=[output/(k+'.png') for k in keys+more]+[output/'Blender'/(k+'.jpg') for k in keys]
    missing=[p for p in required if not p.is_file()]
    if missing:
        raise FileNotFoundError(missing[0])
    thumbs={}
    def figure(link,caption,alt,preview=None):
        return (f'<figure><a href="{escape(link)}" target="_blank" rel="noopener">'
                f'<img loading="lazy" decoding="async" src="{escape(preview or link)}" alt="{escape(alt)}"></a>'
                f'<figcaption>{escape(caption)}</figcaption></figure>')
    html=[(HERE/'campus_gallery.html').read_text('utf8').replace('<!--sections-->',
        ''.join(f'<a href="#s{i}">{name}</a>' for i,(name,_) in enumerate(SECTIONS)))]
    for i,(name,group) in enumerate(SECTIONS):
        html.append(f'<section id="s{i}"><h2>{name}</h2>')
        for k in group.split():
            label=shots[k]
            code,stem=REFS[k].split('/')
            folder=roots.get(code,library/'HHUC/RealStudy'/('V'+code)/'refs')
            ref=folder/(stem+'.jpg')
            html.append(f'<article id="{k}"><h3>{label}</h3><div class="cols">')
            if ref.is_file():
                short='refs/'+k+'.jpg'
                thumbs[short]=str(ref)
                preview=short if (output/short).is_file() else ref.as_uri()
                cap=('实拍全景' if code=='p' else '实拍参考')+'　·　'+stem
                html.append(figure(ref.as_uri(),cap,label+'原片',preview))
            else:
                html.append('<div class="absent">本机缺少此处的实拍参考</div>')
            html.append(figure(f'Blender/{k}.jpg','Blender　/　Cycles',label+' 离线渲染'))
            html.append(figure(f'{k}.png','UE 5.9　/　实时日景',label+' 实机截图'))
            html.append('</div>')
            if k in NOTES:
                html.append('<p>'+NOTES[k]+'</p>')
            html.append('</article>')
        html.append('</section>')
    html.append('<section id="night"><h2>暮景与夜景</h2><div class="cols">')
    for k in more:
        period,label=k.split('--')
        caption=shots[label]+'　·　'+('暮景' if period=='evening' else '夜景')
        html.append(figure(k+'.png',caption,caption))
    html.append('</div></section></main></body></html>')
    (output/'index.html').write_text(''.join(html),'utf8')
    (output/'photo-paths.json').write_text(json.dumps(thumbs,ensure_ascii=False,indent=2),'utf8')
    print(len(keys),'pairs,',len(thumbs),'local reference views,',len(more),'evening/night captures')


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('output',type=Path)
    ap.add_argument('--library',type=Path,default=HERE.parents[2])
    args=ap.parse_args()
    build(args.output.resolve(),args.library.resolve())
