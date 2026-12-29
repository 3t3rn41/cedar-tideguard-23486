"""Tideguard | Blender 4.5 LTS native inspection. Runs in memory and restores every tested control."""
import bpy as b,sys,json,math
from pathlib import Path
from mathutils import Vector as V
from collections import Counter
s=b.context.scene
if '--' in sys.argv:assert sys.argv[sys.argv.index('--')+1]=='23486'
assert s.unit_settings.system=='METRIC' and s.unit_settings.scale_length==1
assert not b.data.libraries
assert not [x for x in b.utils.blend_paths(absolute=True,packed=False) if x.strip()]
assert not b.data.cache_files and not s.rigidbody_world
assert not any(o.animation_data and o.animation_data.action for o in s.objects)
assert len(b.data.scenes)==1
cams=sorted(o.name for o in s.objects if o.type=='CAMERA')
assert [x[:2] for x in cams]==['01','02','03','04','05']
assert (s.render.resolution_x,s.render.resolution_y)==(1376,1720)
objects=b.data.objects;mesh=[o for o in s.objects if o.type=='MESH' and not o.hide_render]
assert not [o for o in mesh if not o.data.polygons or not o.data.materials]
assert not [o for o in mesh if not o.is_editable or not o.data.is_editable]
for o in mesh:
    assert all(slot.material and slot.material.node_tree for slot in o.material_slots),o.name
mods=Counter(m.type for o in s.objects for m in o.modifiers)
assert all(mods[k]>0 for k in ('BEVEL','SUBSURF','WEIGHTED_NORMAL','SOLIDIFY'))
assert not [m for o in mesh for m in o.modifiers if not m.show_render]
rig,=[o for o in s.objects if o.type=='ARMATURE']
assert rig.name=='Tideguard'
P=rig.pose.bones;assert len(P)==49
assert {x.name for x in rig.data.collections}==set(('Torso','Limbs','Poles','Hands','Dress','Mechanism'))
cons=Counter(q.type for a in P for q in a.constraints)
assert cons['IK']==4 and cons['COPY_ROTATION']==4 and cons['LIMIT_ROTATION']>=6
assert not any(q.mute or not q.is_valid for a in P for q in a.constraints)
def update():b.context.view_layer.update()
def center(n):return objects[n].matrix_world.translation.copy()
def extent(n):
    obj=objects[n].evaluated_get(b.context.evaluated_depsgraph_get())
    points=[obj.matrix_world@V(v) for v in obj.bound_box]
    return min(x.z for x in points),max(x.z for x in points)
def linked(n,bone):
    p=objects[n]
    while p.parent and p.parent!=rig:p=p.parent
    assert p.parent==rig and p.parent_type=='BONE' and p.parent_bone==bone,n
update()
assert len(mesh)>700 and len(b.data.materials)>20
for part,bone in [('Visor assembly','Visor'),('Crest / pivot','Crest'),('Cloak / cobalt silk','Mantle'),('Long tide / grip','Armament.R'),('Wavecatcher / boss','Armament.L'),('Boot / anchor.L','Boot.L'),('Boot / anchor.R','Boot.R')]:linked(part,bone)
for side in ['L','R']:
    assert sum(1 for b in P if b.name.endswith('.'+side) and b.name.startswith('Finger'))==4
    for what in ['Upper','Lower','Palm','Yoke','Thigh','Shin','Boot','Pauldron','Hand IK','Foot IK','Knee pole','Elbow pole','Thumb','Skirt','Armament']:
        assert what+'.'+side in P
for x in ('Sole / tread','Sole / tread.001'):
    lo,hi=extent(x)
    assert -.002<lo<.002 and hi<.055,(x,lo,hi)
measure={}
def pose_test(bone,watched,other,delta,rot=False):
    target=P[bone];save=target.matrix_basis.copy()
    start=center(watched);rest=center(other)
    try:
        if rot:target.rotation_euler.x=math.radians(delta)
        else:target.location+=V(delta)
        update()
        travel=1000*(center(watched)-start).length
        spill=1000*(center(other)-rest).length
        assert travel>2.0 and spill<.08,(bone,travel,spill)
        measure[bone]=round(travel,3)
        if not rot:
            low=bone.replace('Hand IK','Lower').replace('Foot IK','Shin')
            assert (P[low].tail-target.head).length<.0002,(bone,low)
    finally:
        target.matrix_basis=save;update()
    assert (center(watched)-start).length<.00008
pose_test('Hand IK.L','Wavecatcher / boss','Long tide / grip',(-.01,.009,.02))
pose_test('Hand IK.R','Long tide / grip','Wavecatcher / boss',(.014,-.019,.018))
pose_test('Foot IK.L','Boot / anchor.L','Boot / anchor.R',(0,-.009,.016))
pose_test('Foot IK.R','Boot / anchor.R','Boot / anchor.L',(0,-.014,.016))
pose_test('Visor','Visor assembly','Spun dome',-40,True)
pose_test('Crest','Crest / pivot','Visor assembly',-8,True)
pose_test('Pauldron.L','Dorsal shell.L','Dorsal shell.R',11,True)
assert sum(1 for x in P if x.custom_shape)>30
# Baseline controls, anatomy and materials as delivered. Independent of the build tools.
assert len(mesh)==1225 and sum(x.type=='CURVE' for x in s.objects)==1043
assert sum(1 for q in b.data.materials if q.users)==25
assert sum(mods.values())==867 and len(cons)==3
assert len([x for x in s.objects if x.type=='LIGHT'])==7
assert not any(x.source=='FILE' and not x.packed_file for x in b.data.images)
assert not b.data.actions and not b.data.movieclips and len(s.timeline_markers)==0
assert s.render.engine=='CYCLES' and s.cycles.samples==54
assert s.view_settings.view_transform=='AgX' and not s.render.use_simplify
assert s.camera.name==cams[0] and s.render.resolution_percentage==100
expected={'Hand IK.L':24.104,'Hand IK.R':29.681,'Foot IK.L':18.358,'Foot IK.R':21.260,'Visor':45.343,'Crest':21.398,'Pauldron.L':5.591}
assert all(abs(measure[k]-q)<.08 for k,q in expected.items()),measure
fibre_sets={}
for key,bone,count in [('Crest','Crest',15691),('Tassel','Armament.R',10515),('Scarf','Ribs',10730)]:
    z=[v for v in s.objects if v.type=='CURVES' and v.name.startswith(key+' / ')]
    for v in z:
        linked(v.name,bone)
        assert v.is_editable and v.data.is_editable and not v.hide_render and v.data.materials[0]
        assert v.data.attributes.get('radius') and len(v.data.points)>len(v.data.curves)*4
    fibre_sets[key]=sum(len(v.data.curves) for v in z)
    assert fibre_sets[key]==count
assert sum(fibre_sets.values())==36936
pads=[x for x in mesh if x.name.startswith('Pauldron / padding')]
assert len(pads)==2 and all(x.get('Rings')==1168 for x in pads)
assert all(len(x.data.vertices)==70562 and len(x.data.materials)==5 for x in pads)
assert len(objects['Cowl / seals'].data.vertices)==23056
assert len([x for x in s.objects if x.type=='CURVES'])==7
summary=dict(blender=b.app.version_string,scene=s.name,objects=len(s.objects),editable_mesh_objects=len(mesh),curve_objects=sum(x.type=='CURVE' for x in s.objects),vertices=sum(len(o.data.vertices) for o in mesh),materials=len([m for m in b.data.materials if m.users]),armature=rig.name,bones=len(P),control_shapes=sum(1 for x in P if x.custom_shape),constraints=dict(cons),modifiers=dict(mods),motion_mm=measure,views=cams,external_files=0,animation=False,fibre_sets=fibre_sets,rings=sum(x.get("Rings") for x in pads))
print('NATIVE',json.dumps(summary,ensure_ascii=False),flush=True)
print('NATIVE PASS 23486')
