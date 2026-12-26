"""The left black surround frames limestone. The right one leads up to the bridge."""
group("239 | 厚德楼 · 门厅与教学楼内廊")
T=HD
# In panorama 15 the left infill is recessed behind the polished black frame.
# Its wall light, kick and joints sit on that face. The lateral opening stays open.
box(-4.71,11.145,.612,2.632,.206,2.91,hd_tilewall)
box(-4.71,11.033,.616,2.531,.022,.078,coal)
for h in (1.59,2.65):
    hd_span(-5.97,-3.459,11.041,h,.004,.005,seam)
for x in (-5.24,-4.32):
    box(x,11.041,.693,.004,.005,2.775,seam)
box(-3.921,11.024,2.014,.109,.034,.23,slate)
box(-3.921,11.005,2.039,.085,.006,.17,dark)
# Match the portal height. The landing starts behind the crossing corridor.
# Return flight ends at the two open upstairs doors, not in the bridge slab.
for x in (2.184,6.02):
    box(x,16.333,.615,.12,5.476,7.76,hd_paint)
box(4.102,19.092,.615,3.966,.138,7.76,hd_paint)
for x in (2.184,6.02):
    box(x,13.611,.618,.139,.072,.093,coal)
box(4.102,18.079,2.444,3.716,1.888,.182,hd_floor)
hd_flight(4.993,13.645,17.135,.616,1.865,2.01,inside=-1)
hd_flight(3.094,17.135,13.645,2.626,1.70,2.01,inside=1)
rod((3.896,17.135,3.685),(4.112,17.135,3.685),.031,steel,14)
# Protect the open upper edge beside the descending flight.
for x in [4.06,4.681,5.295,5.905]:
    cyl(x,13.588,4.635,.019,1.052,steel,12)
    cyl(x,13.588,4.635,.047,.026,steel,12)
for dz,r in [(.154,.011),(.404,.011),(.664,.011),(.834,.011),(1.052,.031)]:
    rod((4.056,13.588,4.636+dz),(5.93,13.588,4.636+dz),r,steel,12)
hd_fixture(4.102,17.377,8.395,1.18,.321)
hd_lamp("门厅右梯平台",4.102,17.248,8.174,2.602,1.568,67,107,(.946,.972,1.))
hd_lamp("门厅右梯起步",4.848,12.111,4.152,1.645,1.024,26,46,(.946,.972,1.))
hd_batch("厚德 · 时钟屏左侧实墙与右侧楼梯","大厅全景与校友标注。右侧通往二楼出口，梯宽、折返平台及扶手按层高推定。",.002)
