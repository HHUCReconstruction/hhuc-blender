from mathutils import Quaternion
from random import randint

up = Vector((0, 0, 1))


def xy(a, r=1, z=0):
    return vv(r * cos(a), r * sin(a), z)


def jitter(q):
    return vv(R(-q, q), R(-q, q), R(-q, q))


def basis(n):
    n = n.normalized()
    u = n.orthogonal().normalized()
    return u, n.cross(u).normalized()


def orient(n, a=None):
    return n.to_track_quat("Z", "Y") @ Quaternion(up, R(0, tau) if a is None else a)


def living(name, lo, hi, tint, trans=0.28, rough=0.63, fq=17):
    p = shade(name, lo, hi, rough, fq, 0.0002)
    q = node("BsdfTranslucent", -94, -537)
    q.inputs[0].default_value = rgb(tint)
    mx = node("MixShader", 274, -137)
    mx.inputs[0].default_value = trans
    link(p.outputs[0], mx.inputs[1])
    link(q.outputs[0], mx.inputs[2])
    link(mx.outputs[0], N.get("Material Output").inputs[0])
    return name
