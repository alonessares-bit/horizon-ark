"""One shot list. All lenses use a 36mm gate. Every camera can be reopened in a .blend."""
import math
from math import pi,sin,cos
try:from metal import *
except ModuleNotFoundError:
    def curve(x):
        x=max(0,min(1,x));return x*x*(3-2*x)
    def lerp(a,b,t):return a+(b-a)*t
    class V(tuple):
        # The paper crane shot adds a local offset to the tracked point.
        def __add__(self, other):
            return V(a + b for a, b in zip(self, other, strict=True))
import csv,json
from dataclasses import dataclass
@dataclass
class Clip:
    name:str
    scene:str
    count:int
    start:tuple
    end:tuple
    note:str
    phase:int=201
    speed:float=.38
    curve:tuple=(0,0,0)
    reverse:bool=False
    def pose(self,t):
        t=1-t if self.reverse else t
        k=t+self.speed*(t*(1-t)*(2*t-1))
        p=[lerp(a,b,k)for a,b in zip(self.start,self.end)]
        for j in range(3):p[j]+=sin(pi*t)*self.curve[j]
        if self.name=='L10':
            frame=self.phase+(self.count-1)*t
            u=max(0,(frame-182)/24)
            v=curve(u/.43)
            look=V((-.081+.147*(1-cos(3.413*u)),-9.209+1.221*u*v,.94434+v*.983*u))
            gaze=look+V((.027*(1-v),-.016,.036+.035*sin(t*math.pi)))
            p[3:6]=list(gaze)
            p[7]=max(.172,math.dist(look,p[:3])-.016)
        return p
test=Clip("proof","station",52,(-2.65,8.75,1.93,-.83,31,8.48,21,17,3.2,0,.06),(-1.31,15.62,2.32,.76,31,9.41,22.5,16,3.2,0,.08),"The train crosses under the clock",173,.23,(-.15,0,-.13))
def capture(ctx):
    a=ctx.a;s=ctx.s;cam=ctx.cam;d=cam.data
    if a.seq=='test':shots=[test]
    else:
        from edit import shots
        shots=[x for x in shots if (not a.seq or x.name in a.seq.split(',')) and x.scene==a.scene]
    assert shots, (a.scene,a.seq)
    for shot in shots:
        assert shot.scene==a.scene
        s.render.motion_blur_shutter=.128 if shot.name=='V02' else .213 if shot.name=='V03' else .317 if shot.name=='V01' else .278 if shot.name=='L14' else .39
        dst=(Path(a.out) if a.out else CACHE/'frames')/shot.name
        dst.mkdir(parents=True,exist_ok=True)
        cam.animation_data_clear();d.animation_data_clear();s.animation_data_clear()
        s.frame_start=shot.phase;s.frame_end=shot.phase+shot.count-1
        last=None
        for i in range(-1,shot.count+1):
            t=i/(shot.count-1)
            ctx.pose(shot.pose(t))
            if last!=None:cam.rotation_euler.make_compatible(last)
            last=cam.rotation_euler.copy()
            cam.keyframe_insert(data_path='location',frame=shot.phase+i)
            cam.keyframe_insert(data_path='rotation_euler',frame=shot.phase+i)
            d.keyframe_insert(data_path='lens',frame=shot.phase+i)
            d.keyframe_insert(data_path='dof.focus_distance',frame=shot.phase+i)
            d.keyframe_insert(data_path='dof.aperture_fstop',frame=shot.phase+i)
            s.keyframe_insert(data_path='view_settings.exposure',frame=shot.phase+i)
        s.render.filepath=str(dst/'f####')
        s.frame_set(shot.phase)
        if a.save:
            assets=(Path(__file__).resolve().parent/'tex').resolve()
            for image in bpy.data.images:
                if image.source!='FILE' or image.packed_file or not image.filepath:continue
                external=Path(bpy.path.abspath(image.filepath)).resolve()
                if external.parent==assets and external.is_file():
                    image.pack()
            bpy.ops.wm.save_as_mainfile(filepath=str(CACHE/'cache'/(shot.name+'.blend')),compress=False)
        if a.frames=='clearance':
            import clearance
            clearance.test(shot,s,cam,CACHE/'qa'/('clearance-'+shot.name+'.json'))
            continue
        if a.frames=='all':
            # Animation mode keeps the BVH and materials warm.
            bpy.ops.render.render(animation=True)
        else:
            if a.frames=='proof':nums=[0,int(shot.count*.25),int(shot.count*.5),int(shot.count*.75),shot.count-1]
            elif ':' in a.frames:
                l,h=a.frames.split(':');nums=list(range(int(l),int(h)))
            else:nums=list(map(int,a.frames.split(',')))
            for i in nums:
                s.frame_set(shot.phase+i)
                s.render.filepath=str(dst/(('f%04d.exr' if a.layers else 'f%04d.png')%(shot.phase+i)))
                bpy.ops.render.render(write_still=True)
        print('RENDERED',shot.name,'WALL',time.time()-ctx.start,flush=True)
