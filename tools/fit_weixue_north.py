"""Fit the north-court camera to P1032240. Reprojection only, not a surveyed plan."""
import math
import numpy as np
# P1032240 decoded at 1240 x 826. Anchors exclude tree silhouettes.
marks=[]
def pt(x,z,u,v,d=.0):marks.append((x,31.695+d,z,u,v))
pt(8.24,9.277,677,105)
pt(7.78,8.696,636,162,-.122)
pt(9.096,8.556,756,177,-.122)
for left,right,b,t,v,h,coords in [
(5.135,7.225,5.035,6.732,7.765,8.334,[(364,545),(578,524),(364,367),(579,356),(362,259),(581,255),(362,198),(581,197)]),
(9.777,11.263,5.04,6.7,7.67,8.211,[None,None,(831,348),(954,343),(834,264),(957,261),(834,215),(958,215)]),
(12.612,14.098,5.04,6.7,7.67,8.211,[None,None,(1052,337),(1198,331),(1059,257),(1198,254),(1059,213),(1198,212)])]:
 for j,p in enumerate(coords):
    if p:pt([left,right][j%2],[b,t,v,h][j//2],*p,.04)
pt(3.625,7.765,183,264)
pt(3.625,8.334,183,200)
pt(3.625,5.035,187,561)
a=np.array(marks)
def errors(q):
    x,y,z,pitch,yaw,fov=q
    p,t,f=np.radians([pitch,-yaw,fov])
    forward=np.array([np.cos(p)*np.cos(t),np.cos(p)*np.sin(t),np.sin(p)])
    right=np.array([np.sin(t),-np.cos(t),0])
    up=np.cross(right,forward)
    v=a[:,:3]-[x,y,z]
    uv=v@np.stack((right,-up)).T/(v@forward)[:,None]*(620/math.tan(f*.5))+[620,413]
    return uv-a[:,3:]
seed=np.array([3.5,19.45,8.1,-8.4,-71.6,48.9])
def report(q):
    e=np.linalg.norm(errors(q),axis=1)
    print(q.round(3),'median',round(np.median(e),2),'p90',round(np.percentile(e,90),2))
def offset(q):return np.r_[errors(q).ravel(),(q-seed)*[4,8,5,1,1,.65]]
def fit():
    q=seed.copy()
    for j in range(20):
        v=offset(q)
        w=1/np.sqrt(1+(v/10)**2)
        H=np.stack([(offset(q+m)-v)/1e-5 for m in np.eye(6)*1e-5]).T
        q+=np.linalg.lstsq(H*w[:,None],-v*w,rcond=None)[0]
    return q

if __name__=='__main__':
    report(fit())
