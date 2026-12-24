"""Fit a regular perspective camera to the eaves in the 1340px DJI_0860 review."""
import numpy as np

# Campus x, y, estimated roof-edge z in metres and image u, v in pixels.
P=np.array([
[-60.6,17.57,17.82,373,427],[-60.6,9.43,17.82,356,467],
[-21.07,17.57,17.82,641,448],[-21.07,9.43,17.82,635,492],
[7.9,17.57,17.95,816,456],[7.9,9.43,17.95,812,506],
[-10.78,-12.13,17.78,680,640],[-10.78,-20.69,17.78,668,698],
[28.81,-12.13,17.78,966,671],[28.81,-20.69,17.78,965,722],
[57.64,-12.13,17.9,1170,688],[57.64,-20.69,17.9,1190,751],
[-61.68,-45.04,7.98,260,860],[-43.51,-45.04,7.98,394,878],
[-43.51,-47.11,9.07,390,899],[-29.28,-47.11,9.39,503,908],
[-10.38,-47.11,9.39,644,923],[.4,-46.42,9.07,731,924],[22.85,-42.43,7.95,909,922],
[-10.78,-25.44,7.86,660,755],[-32.7,-28.05,9.11,506,753],
[51.09,15.11,9.26,1100,525],[30,15.11,9.26,951,519],
[-2.94,42.75,9.28,747,355],[33.84,42.75,9.28,975,372],
[-2.94,31.79,9.28,745,407],[33.84,31.79,9.28,974,424]
],float)


def project(v):
    x,y,z,p,a,f=v
    p,a=np.radians([p,a])
    fw=np.array([np.cos(p)*np.cos(a),np.cos(p)*np.sin(a),np.sin(p)])
    right=np.array([np.sin(a),-np.cos(a),0])
    up=np.cross(right,fw)
    obj=P[:,:3]-np.array([x,y,z])
    uv=obj@np.stack([right,-up]).T/(obj@fw)[:,None]
    return uv*f+[670,502.5]


def residuals(pose):
    return (project(pose) - P[:, 3:]).ravel()


def fit():
    """Robust least squares with a nine-pixel scale for hand-marking errors."""
    pose = np.array([7., -94.8, 104.5, -46.9, 98., 990.])
    directions = .0001 * np.eye(6)
    for _ in range(30):
        jacobian = np.stack([
            (residuals(pose + d) - residuals(pose - d)) / .0002
            for d in directions
        ], axis=1)
        r = residuals(pose)
        distances = np.linalg.norm(r.reshape(-1, 2), axis=1)
        weight = np.repeat(1 / np.sqrt(1 + (distances / 9.)**2), 2)
        delta = np.linalg.lstsq(weight[:, None] * jacobian, -weight * r, rcond=None)[0]
        pose += delta
        if np.linalg.norm(delta) < 1e-7:
            break
    return pose, np.linalg.norm(residuals(pose).reshape(-1, 2), axis=1)


if __name__ == "__main__":
    camera, errors = fit()
    print("Pose [m, degrees, px]", camera, "HFOV", np.degrees(2 * np.arctan(670 / camera[5])))
    print("Campus XY / observed UV / projected UV / error in pixels")
    print(np.round(np.c_[P[:, :2], P[:, 3:], project(camera), errors], 1))
    print("Median", np.median(errors), "P90", np.percentile(errors, 90))
