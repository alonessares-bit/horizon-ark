"""Street to orbit. Apply ray-marched clouds to actual frame depths, in scene-linear colour."""
import os,sys,time,math,json
import cv2,numpy as np
import OpenEXR,PyOpenColorIO as ocio,moderngl as gl
from pathlib import Path
from edit import shots
here=Path(__file__).resolve().parent
cache=Path(os.getenv('MERIDIAN',Path.home()/'Meridian-Cache'))
def get_config():
    p=Path(os.environ.get('BLENDER','blender.exe')).resolve().parent
    path=Path(os.environ.get('MERIDIAN_OCIO',''))
    if not path.is_file():
        path=next(p.glob('*/datafiles/colormanagement/config.ocio'))
    return ocio.Config.CreateFromFile(str(path))
def colour():
    cfg=get_config()
    transform=ocio.GroupTransform()
    look=ocio.LookTransform(src='scene_linear',dst='scene_linear',looks='AgX - Medium High Contrast')
    transform.appendTransform(look)
    view=ocio.DisplayViewTransform(src='scene_linear',display='sRGB',view='AgX')
    transform.appendTransform(view)
    return cfg.getProcessor(transform).getDefaultCPUProcessor()
def layers(path):
    img=OpenEXR.File(str(path),separate_channels=True)
    stack={k:v.pixels for p in img.parts for k,v in p.channels.items()}
    return np.dstack([stack['ViewLayer.Combined.'+x] for x in 'RGB']+[stack['ViewLayer.Depth.Z']]).astype('f4')
def plate(path):
    img=OpenEXR.File(str(path),separate_channels=True)
    stack={k:v.pixels for p in img.parts for k,v in p.channels.items()}
    fg=np.dstack([stack['ViewLayer.Combined.'+k]for k in 'RGBA']).astype('f4')
    assert np.isfinite(fg).all()
    return fg
def camera_axes(p):
    d=unit(np.array(p[3:6])-np.array(p[:3]));u=unit(np.cross(d,[0,0,1]));v=unit(np.cross(u,d))
    t=math.radians(p[9] if len(p)>9 else 0)
    return np.array((math.cos(t)*u+math.sin(t)*v,-math.sin(t)*u+math.cos(t)*v,d),'f4')
def unit(x):return np.array(x)/np.linalg.norm(x)
class Sky:
    def __init__(self,path='sea.comp',size=192):
        self.ocio=colour()
        g=self.g=gl.create_standalone_context(require=430)
        print(g.info['GL_RENDERER'])
        self.vol=g.texture3d((size,size,size),4,dtype='f2')
        self.vol.filter=(gl.LINEAR,gl.LINEAR)
        self.vol.bind_to_image(0,read=False,write=True)
        cloud=g.compute_shader((here/'cells.comp').read_text('utf-8'))
        cloud.run(size//8,size//8,size//4)
        g.memory_barrier()
        src=(here/path).read_text('utf-8')
        if path=='meridian360.comp':src=src.replace('/*@SKY@*/',(here/'limb.comp').read_text('utf-8').split('void main()')[0].split('\n',1)[1])
        self.shader=g.compute_shader(src)
    def composite(self,raw,p,exp=-.229,amount=0,debug_mode=0,taps=2,walkSteps=246,time_s=0,sun=(.913,-.199,.117),height0=2570,fg=None):
        g=self.g;h,w=raw.shape[:2];u=self.shader
        src=g.texture((w,h),4,raw.tobytes(),dtype='f4')
        dst=g.texture((w,h),4,dtype='f4')
        self.vol.use(location=0);src.use(location=1)
        dst.bind_to_image(1,read=False,write=True)
        u['camera'].write(camera_axes(p).tobytes())
        for k,v in dict(field=0,source=1,eye=tuple(p[:3]),sunlight=tuple(unit(sun)),time_s=time_s,ratio=36/p[6],amount=amount,debug_mode=debug_mode,taps=taps,walkSteps=walkSteps,height0=height0).items():
            if k in u:u[k].value=v
        u.run((w+7)//8,(h+7)//8,1)
        g.memory_barrier()
        out=np.frombuffer(dst.read(),np.float32).reshape(h,w,4)[:,:,:3].copy()
        src.release();dst.release()
        if fg is not None:
            # The front objects are premultiplied by the actual shutter/silhouette coverage.
            # The expensive sky integration is applied only to the unobstructed background.
            alpha=fg[:,:,3:].clip(0.,1.)
            out*=1.-alpha
            out+=np.where(alpha>1e-7,fg[:,:,:3],0.)*np.float32([.89,.883,.884])
        assert np.isfinite(out).all()
        out*=2.0**(exp+(p[10] if len(p)>10 else 0))
        self.ocio.applyRGB(out)
        return (np.clip(out[:,:,::-1],0,1)*65535+.5).astype(np.uint16)
def write(out,f):
    out.parent.mkdir(parents=True,exist_ok=True)
    assert cv2.imwrite(str(out),f,[cv2.IMWRITE_PNG_COMPRESSION,1])
if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument('name')
    ap.add_argument('--deck',default='')
    ap.add_argument('--shader',default='sea.comp')
    ap.add_argument('--fromname',default='toraw')
    ap.add_argument('--poses',default='')
    ap.add_argument('--seq',default='')
    ap.add_argument('--frames',default='')
    ap.add_argument('--amount',default=0.,type=float)
    ap.add_argument('--altitude',default=2570.,type=float)
    ap.add_argument('--sun',default='.913,-.199,.117')
    ap.add_argument('--debug',type=int,default=0)
    ap.add_argument('--quality',type=int,default=2)
    ap.add_argument('--width',default=0,type=int)
    ap.add_argument('--steps',type=int,default=228)
    ap.add_argument('--exp',type=float,default=-.229)
    args=ap.parse_args()
    sky=Sky(args.shader)
    if args.seq:
        shot=next(s for s in shots if s.name==args.seq)
        ids=range(shot.count)if not args.frames else list(map(int,args.frames.split(',')))
    else:
        poses=json.loads(args.poses)
        ids=list(range(len(poses)))if not args.frames else list(map(int,args.frames.split(',')))
    for i in ids:
        start=time.perf_counter()
        if args.seq:
            p=shot.pose(i/(shot.count-1))
            path=cache/args.fromname/shot.name/('f%04d.exr'%(shot.phase+i))
            dest=cache/args.name/shot.name/('f%04d.png'%(shot.phase+i))
        else:
            p=poses[i];path=cache/'screen'/f'{args.fromname}{i}.exr'
            dest=cache/'screen'/f'{args.name}{i}.png'
        raw=layers(path)
        fg=plate(cache/args.deck/shot.name/path.name) if args.deck else None
        c=sky.composite(raw,p,args.exp,args.amount,args.debug,args.quality,args.steps,i/24,tuple(map(float,args.sun.split(','))),args.altitude,fg=fg)
        if args.width and args.width!=c.shape[1]:c=cv2.resize(c,(args.width,round(args.width*9/16)),interpolation=cv2.INTER_LANCZOS4)
        write(dest,c)
        print(i,dest,round(time.perf_counter()-start,3),flush=True)
