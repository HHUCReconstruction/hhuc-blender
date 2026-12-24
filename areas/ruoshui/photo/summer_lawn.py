"""P1046976, from Yingcai: greener turf around the flag than the outer apron."""
lawn=s.objects['草坪 · 交替汀步 · 环园路']
slot=next(x for x in lawn.material_slots if x.material.name=='草地 | 冷季草')
summer=slot.material.copy()
summer.name='若水广场 · 夏草'
nodes(summer)
grass_surface=N.get('Principled BSDF').inputs['Base Color']
original=grass_surface.links[0].from_socket
link(mult(original,'aeeab2',.92,-80,-220),grass_surface)
slot.material=summer
