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
    scene.view_settings.exposure={'weixue-glassmark':1.15,'weixue-glassmark-angle':1.15,'weixue-extinguisher':.93,'weixue-desk':.79,'weixue-cloud':1.36,'weixue-iot':1.52,'weixue-league':1.24,'weixue-classroom':.79,'weixue-blue':.82,'weixue-terrazzo':.92,'weixue-landing':.85,
                                  'library-history':1.37,'library-plaque':1.52,'weixue-cross':1.35,'weixue-gallery':.93,'weixue-stairs':1.6,
                                  'weixue-southhall':1.8,'weixue-turn':.33,'weixue-business':1.65,'houde-stair':.9,'dorm-room':2,'corridor':2,'hall':1.4,
                                  'weixue-lobby':1.4,'weixue-rear':1.25,'weixue-hhu':1.15,'weixue-walk':1.18,'dining':1.3,'ruoshui-road':1.35,'shize-pavilion':.85}.get(key,.31)
    scene.render.filepath=str(folder/(key+'.jpg'))
    bpy.ops.render.render(write_still=True)
    print('REVIEW',key,flush=True)

    if key=='weixue-vent':
        # Match the original 3:2 framing in addition to the 16:10 UE bookmark.
        size=scene.render.resolution_x,scene.render.resolution_y
        scene.render.resolution_x,scene.render.resolution_y=1240,826
        scene.render.filepath=str(folder/'weixue-P1032240.jpg')
        bpy.ops.render.render(write_still=True)
        scene.render.resolution_x,scene.render.resolution_y=size
    if key=='weixue-roofs':
        # Preserve the full drone frame for a direct comparison. The 16:10
        # bookmark uses the same optical centre, cropped toward the south wing.
        p=radians(-62.22898)
        forward=Vector((cos(p)*cos(a),cos(p)*sin(a),sin(p)))
        camera.matrix_world=WORLD@forward.to_track_quat('-Z','Y').to_matrix().to_4x4()
        camera.location=WORLD@Vector((x*.01,-y*.01,z*.01))
        camera.data.lens=18/tan(radians(68.57161/2))
        size=scene.render.resolution_x,scene.render.resolution_y
        scene.render.resolution_x,scene.render.resolution_y=1340,1005
        scene.render.filepath=str(folder/'weixue-0860.jpg')
        bpy.ops.render.render(write_still=True)
        scene.render.resolution_x,scene.render.resolution_y=size
