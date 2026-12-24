"""Render the UE bookmarks in Cycles. No camera or display changes are saved."""
from pathlib import Path
from math import cos,sin,radians,tan
from types import SimpleNamespace
import json, os, sys
import bpy
from mathutils import Vector

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from library import configure
from cameras import WORLD

views=json.loads((HERE/'roam/CampusViews.json').read_text(encoding='utf8'))
folder=Path(os.environ['HHUC_EXCHANGE']).parents[1]/'Previews'/'Campus'/'Blender'
folder.mkdir(exist_ok=True,parents=True)
scene=bpy.context.scene
configure(scene,SimpleNamespace(optix=True,samples=12,width=1120))
camera=bpy.data.objects.new('实拍核对',bpy.data.cameras.new('核对'))
scene.collection.objects.link(camera)
scene.camera=camera
camera.data.sensor_width=36
camera.data.clip_start=.038
camera.data.clip_end=2400
controller=scene.objects['HHUC · 环境控制']
controller['当地时间']=10.2
controller.update_tag()
bpy.context.view_layer.update()
for key in sys.argv[sys.argv.index('--')+1:]:
    x,y,z,pitch,yaw,fov=views[key]['pose']
    p,a=radians(pitch),radians(-yaw)
    forward=Vector((cos(p)*cos(a),cos(p)*sin(a),sin(p)))
    camera.matrix_world=WORLD@forward.to_track_quat('-Z','Y').to_matrix().to_4x4()
    camera.location=WORLD@Vector((x*.01,-y*.01,z*.01))
    camera.data.lens=18/tan(radians(fov/2))
    scene.view_settings.exposure={'houde-stair':.9,'dorm-room':2,'corridor':2,'hall':1.4,
                                  'dining':1.3,'ruoshui-road':1.35,'shize-pavilion':.85}.get(key,.31)
    scene.render.filepath=str(folder/(key+'.jpg'))
    bpy.ops.render.render(write_still=True)
    print('REVIEW',key,flush=True)
