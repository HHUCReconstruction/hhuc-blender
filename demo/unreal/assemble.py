"""Executed inside the UE 5.9 editor, never in the Blender build."""
import os
import sys
import unreal as u

sys.path.insert(0,os.environ["HHUC_SCRIPT"])
import editor_assets as assets

u.log("HHUC import started")
if os.getenv('HHUC_PHASE')=='Prime':
    assets.prime()
elif os.getenv('HHUC_PHASE')=='Check':
    import editor_check
    editor_check.run()
elif os.getenv('HHUC_PHASE')=='Daylight':
    from editor_world import refresh_daylight
    refresh_daylight()
else:
    meshes=assets.meshes()
    u.log("HHUC meshes ready")
    textures=assets.textures()
    u.log("HHUC textures ready")
    from editor_materials import build_materials
    from editor_world import build_maps
    build_maps(meshes,build_materials(textures))
    u.log("HHUC maps ready")
