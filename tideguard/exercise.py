"""Tideguard | Inspect a submitted pose in memory. This script never saves a file."""
import bpy as b
import sys,math
from mathutils import Vector as V
from mathutils import Matrix as M

args = sys.argv[sys.argv.index('--') + 1:]
mode, = args
rig = b.data.objects['Tideguard']
bones = rig.pose.bones
assert len(bones) == 49 and all(c.is_valid and not c.mute for p in bones for c in p.constraints)
assert sorted(c.type for p in bones for c in p.constraints).count('IK') == 4
assert not b.data.libraries and not any(b.utils.blend_paths(absolute=True, packed=False))
tasks = {
    'watch': {'Visor': -40., 'Hand IK.L': (-.010,.009,.020)},
    'step': {'Foot IK.L': (0.,-.009,.016), 'Hand IK.R': (.014,-.019,.018)},
    'signal': {'Crest': -8., 'Pauldron.L': 11., 'Foot IK.R': (0.,-.014,.016)},
}
spec = tasks[mode]
parts = {
    'Visor': 'Visor assembly', 'Crest': 'Crest / pivot',
    'Pauldron.L': 'Dorsal shell.L', 'Hand IK.L': 'Wavecatcher / boss',
    'Hand IK.R': 'Long tide / grip', 'Foot IK.L': 'Boot / anchor.L',
    'Foot IK.R': 'Boot / anchor.R', 'fixed helmet': 'Spun dome',
    'opposite shoulder': 'Dorsal shell.R'
}
def read_centers():
    b.context.view_layer.update()
    return {k:b.data.objects[n].matrix_world.translation.copy() for k,n in parts.items()}

actual = read_centers()
backup = {p.name:p.matrix_basis.copy() for p in bones}
identity = M.Identity(4)
try:
    for p in bones:
        p.matrix_basis = identity
    base = read_centers()
    for k,x in spec.items():
        if isinstance(x,tuple):
            bones[k].location = x
        else:
            bones[k].rotation_euler.x = math.radians(x)
    target = read_centers()
    for p in bones:
        deviation = max(abs(i-j) for u,v in zip(p.matrix_basis,backup[p.name]) for i,j in zip(u,v))
        assert deviation < .00008, (p.name, 'basis matrix differs', deviation)
    for k,v in actual.items():
        error = (target[k]-v).length * 1000
        distance = (v-base[k]).length * 1000
        print('POINT', k, 'moved_mm', round(distance,3), 'error_mm', round(error,5))
        assert error < .1 and ((distance>2) if k in spec else (distance < .1)), k
finally:
    for p in bones:
        p.matrix_basis=backup[p.name]
    b.context.view_layer.update()
assert max((actual[k]-v).length for k,v in read_centers().items()) < .0001
print('POSE PASS',mode)
