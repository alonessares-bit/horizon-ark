"""Conservative check of a rigid ferry's swept AABB vs real geometry."""
import bpy,numpy as np,json
from pathlib import Path
from mathutils import Vector
def setup(a,scene):
    if a.scene!='flyby':raise RuntimeError('This inspection is for the port crossing only.')
    from edit import shots
    s=next(u for u in shots if u.name=='L15')
    root=bpy.data.objects['The evening transfer']
    def bounds(obj):
        p=np.array([obj.matrix_world @ Vector(c) for c in obj.bound_box])
        return p.min(0),p.max(0)
    # The rig translates along a line with fixed roll. Endpoints include shutter.
    positions=[]
    for f in [s.phase-1,s.phase+s.count]:
        scene.frame_set(f);bpy.context.view_layer.update()
        positions.extend(bounds(obj)for obj in root.children if obj.type=='MESH')
    mn=np.min([w[0] for w in positions],0)
    mx=np.max([w[1] for w in positions],0)
    pad=7.5
    l=mn-pad;h=mx+pad
    suspects=[];counts=[0,0,0];omitted=[]
    for obj in scene.objects:
        if obj.parent==root or obj.type not in ['MESH','FONT'] or obj.hide_render:continue
        if obj.name.startswith(('Air column','Rolling cloud','Selvedge')):continue
        if obj.name.startswith('Pennants'):omitted.append(obj.name)
        counts[0]+=1
        b,B=bounds(obj)
        if (b>h).any()or(B<l).any():continue
        counts[1]+=1
        me=obj.to_mesh();me.calc_loop_triangles()
        pts=np.empty((len(me.vertices),3),'f4')
        me.vertices.foreach_get('co',pts.ravel())
        M=np.array(obj.matrix_world)
        pts=pts@M[:3,:3].T+M[:3,3]
        ix=np.empty((len(me.loop_triangles),3),'i4');me.loop_triangles.foreach_get('vertices',ix.ravel())
        P=pts[ix]
        inv=np.nonzero(np.all((P.max(1)>=l)&(P.min(1)<=h),1))[0]
        counts[2]+=len(ix)
        if len(inv):suspects.append([obj.name,len(inv)])
        obj.to_mesh_clear()
    res=dict(shot='L15',frame_range=[s.phase,s.phase+s.count-1],bounds=[mn.tolist(),mx.tolist()],clearance_m=pad,
      method='Continuous translation with shutter margins. World box vs triangle bounds of solid objects. Pennant anchors are 125 m outside centre of corridor. Air and clouds excluded.',
      objects=counts[0],candidates=counts[1],triangles=counts[2],unresolved=suspects)
    print('PORT AUDIT',json.dumps(res,ensure_ascii=False))
    Path(a.audit).write_text(json.dumps(res,ensure_ascii=False,indent=2),encoding='utf-8')
    if suspects:raise ValueError('Conservative clearance review required')
