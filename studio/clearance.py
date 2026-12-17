"""Sample the actual animated camera at eighth frames and test the chord between samples.
Geometry check, not an artistic judgement. The tested shots have rigid mesh motion."""
import bpy,math,json
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
def test(shot,s,cam,dest):
    bpy.context.view_layer.update()
    meshes=[o for o in s.objects if o.type=='MESH' and not o.hide_render and o.visible_camera and o.display_type!='WIRE']
    def keyed(o):
        while o:
            if o.animation_data or len(o.constraints):return True
            o=o.parent
        return False
    moving={o.name:[] for o in meshes if keyed(o)}
    objects={o.name:o for o in meshes}
    path=[]
    for k in range(-2,(shot.count-1)*8+3):
        t=k/8;s.frame_set(shot.phase+math.floor(t),subframe=t-math.floor(t))
        path.append(cam.matrix_world.translation.copy())
        for name in moving:moving[name].append(objects[name].matrix_world.copy())
    s.frame_set(shot.phase)
    lo=np.min(path,axis=0);hi=np.max(path,axis=0)
    gate=.25 if shot.name=='V01' else 6.0
    pad=6. if shot.name=='V01' else 835. if shot.name=='V02' else 375.
    graph=bpy.context.evaluated_depsgraph_get()
    results=[];hits=[];queries=0
    for ob in meshes:
        name=ob.name
        box=np.array([ob.matrix_world @ Vector(v) for v in ob.bound_box])
        # Animated rigid parents can move a mesh across the path from outside its start AABB.
        if name not in moving and (np.any(box.max(axis=0)<lo-pad) or np.any(box.min(axis=0)>hi+pad)):continue
        if name in moving:
            samples=[mat.inverted_safe() @ pos for mat,pos in zip(moving[name],path)]
            bbox=np.array(ob.bound_box)
            if np.any(bbox.max(0)<np.min(samples,0)-pad) or np.any(bbox.min(0)>np.max(samples,0)+pad):continue
        else:
            inv=ob.matrix_world.inverted_safe()
            samples=[inv@pt for pt in path]
        tree=BVHTree.FromObject(ob,graph,deform=True,cage=False)
        nearest=1e10
        idx=-1
        for k,pt in enumerate(samples):
            mat=moving[name][k] if name in moving else ob.matrix_world
            p,n,f,d=tree.find_nearest(pt)
            if p is not None:
                err=(mat.to_3x3()@(p-pt)).length
                if err<nearest:nearest=err;idx=k
            if k:
                delta=pt-samples[k-1]
                if delta.length>1e-6 and tree.ray_cast(samples[k-1],delta.normalized(),delta.length)[0]!=None:
                    hits.append(dict(part=name,offset=(k-2)/8))
        queries+=1
        results.append(dict(part=name,clearance_m=round(nearest,5),near_offset=(idx-2)/8))
    results.sort(key=lambda x:x['clearance_m'])
    assert results
    shown=results[:9]
    ok=not hits and shown[0]['clearance_m']>=gate
    report=dict(shot=shot.name,geometry='visible rigid mesh, path of optical centre, linear segments at 1/8 frames; render instances and visible projections reviewed separately',steps=len(path),gate_m=gate,meshes=len(meshes),moving=len(moving),BVHs=queries,swept_hits=hits,nearest=shown,passed=ok)
    dest=Path(dest);dest.parent.mkdir(exist_ok=True,parents=True)
    dest.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('CHECK',shot.name,ok,shown[:3],len(hits),'hits',flush=True)
    assert ok,report
