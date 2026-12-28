"""Render the UE bookmarks in Cycles. No camera or display changes are saved."""
from pathlib import Path
from math import cos,sin,radians,tan
from types import SimpleNamespace
import json, os, sys
import bpy
from mathutils import Matrix, Vector

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from library import configure
from cameras import WORLD, pose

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
    # The north entrance is entirely in shade under the tree canopy (pano 94).
    # Meter this shot separately, without changing the sun or the pale facing.
    exposure={'guide-west':1.16, 'guide-north':.95, 'guide-east':1.10,
              'road-01':.88, 'road-02':1.13, 'road-03':2.77, 'road-04':1.39,
              'road-05':.39, 'road-06':1.58, 'road-07':1.46, 'road-08':1.42,
              'road-09':1.20, 'road-10':.97, 'road-11':.34, 'road-12':.79,
              'address':.33,'address-edge':.33,'zhuoyue-plate-edge':1.11,'zhuoyue-schools':1.02,'zhuoyue-business':1.21,'zhuoyue-iot':1.18,
                                  'zhuoyue-close':1.375,'zhuoyue-ding':1.25,'zhuoyue-name':1.2,'zhuoyue-up':2.1,'zhuoyue-down':1.22,'zhuoyue-seats':1.29,'zhuoyue-lobby':1.24,'zhuoyue-court':1.46,'zhuoyue-ring':1.5,'zhuoyue-wing':1.47,'zhuoyue-entry':0.84,'zhuoyue-roof':-0.13,'zhuoyue-stair':1.66,'zhuoyue-return':1.46,'zhuoyue':0.43,
                                  'weixue-glassmark':1.15,'weixue-glassmark-angle':1.15,'weixue-extinguisher':.93,'weixue-desk':.79,'weixue-cloud':1.36,'weixue-iot':1.52,'weixue-league':1.24,'weixue-classroom':.79,'weixue-blue':.82,'weixue-terrazzo':.92,'weixue-landing':.85,
                                  'engineering-west':1.52,
                                  'engineering-plates':1.65,
                                  'engineering-entrance':1.33,
                                  'engineering-hall':2.2,
                                  'engineering-doors':1.35,
                                  'engineering-cabinet':2.32,
                                  'engineering-stairs':2.42,
                                  'engineering-landing':2.35,
                                  'engineering-upstairs':1.42,
                                  'engineering-road':0.75,
                                  'engineering-gate':0.71,
                                  'engineering-court':0.71,
                                  'engineering-workshop':0.6,
                                  'engineering-roofs':-0.2,
                                  'engineering-yard':0.08,
                                  'engineering-ramp':0.06,
                                  'yingcai-north':1.72,'yingcai-west':1.03,
                                  'ruoshui-ground':.02,'ruoshui-look':.045,'ruoshui-axes':.11,
                                  'ruoshui-fountain':.56,'ruoshui-curtain':.21,'ruoshui-brick':.21,
                                  'ruoshui-plaza':.06,'ruoshui-square':.06,'ruoshui-bird':.06,
                                  'ruoshui-flag':.24,'ruoshui-drain':.15,'ruoshui-garden':.55,
                                  'library-cover':.27,'library-gallery':.14,'library':.27,'weixue-entrance':.65,
                                  'yingcai-foyer':2.09,
                                  'yingcai-faculty':1.83,
                                  'yingcai-pine':1.6,
                                  'yingcai-globe':2.23,
                                  'yingcai-junk':2.12,
                                  'yingcai-porcelain':1.65,
                                  'yingcai-stone':2.04,
                                  'yingcai-cutter':0.92,
                                  'yingcai-entry':1.18,'yingcai-lobby':1.34,'yingcai-corridor':1.22,
                                  'yingcai-turn':1.38,'yingcai-south':1.27,'yingcai-flight':1.36,
                                  'yingcai-rise':2.83,'yingcai-stairs':2.02,'yingcai-landing':2.28,
                                  'yingcai-upper':1.39,'yingcai-kexie':1.61,'yingcai-kexie-out':1.58,'yingcai-lift':2.09,
                                  'yingcai-lift-west':2.12,'yingcai-ec':1.92,'yingcai-ec-sign':2.05,
                                  'yingcai-ec-lab':1.21,'yingcai-ec-desk':1.36,'yingcai-center':1.78,
                                  'yingcai-studio':1.04,'yingcai-meeting':1.08,'yingcai-plaza':1.52,'yingcai-esta':1.42,
                                  'yingcai-loop-wall':1.58,'yingcai-loop-west':1.22,'yingcai-loop-turn':1.52,
                                  'yingcai-loop-south':1.58,'yingcai-loop-bridge':.72,'yingcai-loop-north':1.51,
                                  'yingcai-215':1.02,'yingcai-215-door':1.62,'yingcai-workbench':1.21,
                                  'yingcai-departments':1.11,'yingcai-microscope':1.11,
                                  'yingcai-passage':1.93,'yingcai-215-n5':1.04,
                                  'yingcai-coffee':1.26,'yingcai-cane':1.21,
                                  'yingcai-ec-exit':.92,'yingcai-window-walk':.87,
                                  'library-history':1.37,'library-plaque':1.52,'weixue-cross':1.35,'weixue-gallery':.93,'weixue-stairs':1.6,
                                  'weixue-southhall':1.8,'weixue-turn':.33,'weixue-business':1.65,'houde-bridge':1.04,'houde-crest':1.1,'houde-well':1.48,'houde-skylight':1.09,
                                  'houde-whiteboard':1.54,'houde-lectern':1.49,'houde-lecture':1.53,'houde-window':1.49,'houde-seating':1.64,
                                  'houde-classroom':1.56,'houde-lobby':1.22,'houde-lobby-stair':1.52,'houde-entry':1.28,'houde-gallery':1.18,
                                  'houde-hallway':1.23,'houde-stair':1.01,'houde-arc':1.2,'houde-middle':2.4,
                                  'houde-westlink':1.61,'houde-m112':1.12,'houde-stage':1.04,'houde-meeting':1.02,'houde-window-m112':.94,
                                  'houde':0.65,'houde-north-steps':.71,'houde-forecourt':.32,'houde-glass':0.56,'houde-roof':0.31,'houde-south':0.75,
                                  'houde-pit':0.75,'dorm-room':2,'corridor':2,'hall':1.38,
                                  'student-center':0,'student-lane':.52,'student-entrance':-.32,'student-foyer':1.,
                                  'hall-aisle':1.3,'water-gallery':1.14,'gallery-east':1.14,
                                  'gallery-poems':1.14,'gallery-lattice':1.14,'gallery-roof':.25,
                                  'weixue-lobby':1.4,'weixue-rear':.57,'weixue-hhu':1.15,'weixue-walk':1.18,'ruoshui-road':1.92,'shize-pavilion':.85}.get(key,.31)
    # Dining rooms
    dn_exposure={
        'heyuan': 0.91,
        'he-entry': 0.21,
        'he-one': 0.22,
        'he-yellow': 0.08,
        'he-market': 0.29,
        'he-window': 0.2,
        'he-minzu': 0.36,
        'he-south-arches': 0.79,
        'he-minzu-room': 1.10,
        'he-two': 0.29,
        'he-bench': 0.08,
        'he-fish': 0.31,
        'he-booth': 0.8,
        'haiyuan': 0.4,
        'hai-front': 0.69,
        'hai-west': 0.66,
        'hai-east': 0.89,
        'dining': 1.56,
        'hai-mint': 1.49,
        'hai-two': 1.54,
        'hai-round': 1.53,
        'hai-three': 1.95,
        'hai-wood': 1.91,
        'hai-arc': 1.08,
        'hai-stair-west': 1.62,
        'hai-mural': 1.65,
        'hai-stair-east': 1.85,
        'hai-glass': 1.28,
    }
    # End dining rooms
    scene.view_settings.exposure=dn_exposure.get(key,exposure)
    if key in ('zhuoyue-up','zhuoyue-down'):
        camera.data.sensor_fit='HORIZONTAL'
        # Same vertical angular coverage as the 16:10 UE capture, cropped to 3:4.
        camera.data.lens=18*32/15/tan(radians(fov/2))
        scene.render.resolution_x,scene.render.resolution_y=1440,1920
    if key in ('zhuoyue-business','zhuoyue-iot'):
        # Retain the full height of the plaques in a portrait crop.
        camera.data.sensor_fit='HORIZONTAL'
        camera.data.lens=18/tan(radians(65/2))
        scene.render.resolution_x,scene.render.resolution_y=1440,1600
    scene.render.filepath=str(folder/(key+'.jpg'))
    bpy.ops.render.render(write_still=True)
    if key in ('zhuoyue-up','zhuoyue-down','zhuoyue-business','zhuoyue-iot'):
        camera.data.sensor_fit='AUTO'
        scene.render.resolution_x,scene.render.resolution_y=1120,700
    print('REVIEW',key,flush=True)

    if key=='zhuoyue-plate-edge':
        # Include both returns in a second view below the Business School sign.
        detail=folder.parents[1]/'Zhuoyue'
        detail.mkdir(exist_ok=True,parents=True)
        eye=Vector((387.27,-39.555,1.144))
        aim=Vector((386.575,-40.064,1.549))
        camera.matrix_world=WORLD@(aim-eye).to_track_quat('-Z','Y').to_matrix().to_4x4()
        camera.location=WORLD@eye
        camera.data.lens=18/tan(radians(49/2))
        scene.view_settings.exposure=1.18
        scene.render.filepath=str(detail/'zhuoyue-corner.jpg')
        bpy.ops.render.render(write_still=True)

    if key=='houde-meeting':
        # Use the same lens and local viewpoint one floor below.
        detail=folder.parents[1]/'Houde'
        detail.mkdir(exist_ok=True,parents=True)
        camera.location=WORLD@Vector((x*.01,-y*.01,z*.01-4.02))
        scene.render.filepath=str(detail/'m112-matched.jpg')
        bpy.ops.render.render(write_still=True)

    if key=='houde-forecourt':
        # DJI_0398. Approximate fit to 22 stationary points, no tree or vehicle
        # anchors. Off-axis crop of the original, not a warp of the render.
        from math import pi
        detail=folder.parents[1]/'Houde'
        detail.mkdir(exist_ok=True,parents=True)
        size=scene.render.resolution_x,scene.render.resolution_y
        samples=scene.cycles.samples
        rotation=Matrix(((.99989408,.01439487,-.00214752),
                         (-.01370029,.88113070,-.47267430),
                         (-.00491184,.47265365,.88123459)))
        origin=Matrix.Translation((-38.329476,-89.616871,133.247817))
        camera.matrix_world=WORLD @ pose(358.5,30.6,pi) @ origin @ rotation.to_4x4()
        camera.data.shift_x,camera.data.shift_y=.365,.46
        camera.data.lens=36*2775/800
        scene.view_settings.exposure=.44
        scene.render.resolution_x,scene.render.resolution_y=2080,1300
        scene.cycles.samples=max(48,samples)
        scene.render.filepath=str(detail/'north-flight-0398.jpg')
        bpy.ops.render.render(write_still=True)
        camera.data.shift_x=camera.data.shift_y=0
        scene.render.resolution_x,scene.render.resolution_y=size
        scene.cycles.samples=samples

    if key=='houde-lectern':
        # Separate 4:3 camera fitted to the cabinet, door frame, clock and screen
        # in the May 2023 photo. Keep the wider UE bookmark unchanged.
        detail=folder.parents[1]/'Houde'
        detail.mkdir(exist_ok=True,parents=True)
        size=scene.render.resolution_x,scene.render.resolution_y
        samples=scene.cycles.samples
        eye=Vector((384.105294,12.031728,5.760105))
        target=Vector((382.274520,14.701032,5.467557))
        camera.matrix_world=WORLD@(target-eye).to_track_quat('-Z','Y').to_matrix().to_4x4()
        camera.location=WORLD@eye
        camera.data.lens=18/tan(radians(65.80044/2))
        scene.view_settings.exposure=1.59
        scene.render.resolution_x,scene.render.resolution_y=1920,1440
        scene.cycles.samples=max(24,samples)
        scene.render.filepath=str(detail/'lectern-reference.jpg')
        bpy.ops.render.render(write_still=True)
        scene.cycles.samples=samples
        scene.render.resolution_x,scene.render.resolution_y=size

    if key=='yingcai-rise':
        size=scene.render.resolution_x,scene.render.resolution_y
        scene.render.resolution_x,scene.render.resolution_y=1050,1400
        camera.data.sensor_fit='HORIZONTAL'
        camera.data.lens=18/tan(radians(28))
        scene.render.filepath=str(folder/'yingcai-rise-portrait.jpg')
        bpy.ops.render.render(write_still=True)
        camera.data.sensor_fit='AUTO'
        scene.render.resolution_x,scene.render.resolution_y=size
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
