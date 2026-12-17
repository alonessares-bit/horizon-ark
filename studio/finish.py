"""Display-referred finishing after the AgX viewing transform. Each shot has its own toe and bloom threshold.
The sun is projected from scene space and hidden by opaque buildings. Output Rec.709 delivery plates.
"""
from pathlib import Path
import os,sys,csv,math,time,argparse
from concurrent.futures import ThreadPoolExecutor
import cv2 as cv
import numpy as np
import moderngl as gl
from edit import shots
here=Path(__file__).resolve().parent
root=Path(os.environ.get("MERIDIAN",(Path.home()/'Meridian-Cache')))
cv.setNumThreads(1)
# gamma, saturation, black, shoulder, bloom, texture, edge
key={
'V01':(1.043,1.042,.033,.251,1.038,.773,.123),
'V02':(1.043,1.07,.048,.266,1.089,.874,.13),
'V03':(1.078,1.057,.041,.26,.956,.811,.116),
'L01':(1.058,.94,.018,.231,.79,.93,.131),
'L02':(1.042,.96,.005,.23,.673,.81,.107),
'L03':(1.161,.88,.003,.062,.676,.87,.085),
'L04':(1.051,.88,.023,.241,.802,.95,.113),
'L05':(1.023,.91,.018,.197,.643,.86,.131),
'L06':(1.061,.893,.017,.239,.816,.91,.113),
'L07':(1.134,1.083,.064,.263,1.05,.918,.126),
'L08':(1.081,1.073,.025,.262,.77,.93,.111),
'L09':(1.064,.999,.046,.265,.865,.97,.166),
'L10':(1.017,1.065,.041,.256,.891,.918,.155),
'L11':(.995,1.121,.112,.263,.646,1.021,.151),
'L12':(1.136,1.083,.073,.256,1.031,1.052,.112),
'L13':(1.087,.976,.046,.291,.843,.964,.155),
'L14':(1.122,.914,.014,.257,.796,.903,.101),
'L15':(1.078,1.067,.078,.246,.893,.943,.163),
'L16':(1.112,1.094,.071,.323,.988,1.012,.142),
'L17':(1.113,1.016,.059,.302,1.132,.792,.178),
'L18':(1.19,.927,.006,.178,.814,.822,.099),
'L19':(1.121,1.062,.074,.345,1.392,.926,.141),
'L20':(1.035,1.048,.048,.263,.891,.924,.127),
}
def sun(p,s,photo):
    if s.name not in ('L19','L20','V01','V02','V03'):return 0.,0.,0.
    from skyline import camera_axes
    z=camera_axes(p)@np.array([float(x) for x in os.getenv('HIGH_SUN','.827,-.626,.094').split(',')] if s.name.startswith('V') else [.854,.388,.306] if s.name=='L19' else [.913,-.199,.117])
    h,w=photo.shape[:2]
    cx=.5+p[6]/36*z[0]/z[2]
    cy=.5-w/h*p[6]/36*z[1]/z[2]
    if not(.05<cx<.95 and .04<cy<.96):return float(cx),float(cy),0.
    sq=round(.0096*w)
    sample=photo[round(cy*h)-sq:round(cy*h)+sq,round(cx*w)-sq:round(cx*w)+sq]
    visibility=float(np.mean(np.clip((sample[:,:,1]/65535.-.823)*6.13,0.,1.)))
    return float(cx),float(cy),visibility*visibility*(3.-2.*visibility)
def read(path):
    a=cv.imread(str(path),-1)
    if a is None or a.dtype!=np.uint16 or a.shape[2]!=3:raise ValueError(f'{path} must be 16-bit RGB')
    return a
def save(path,a):
    path.parent.mkdir(exist_ok=True,parents=True)
    assert cv.imwrite(str(path),a,[cv.IMWRITE_PNG_COMPRESSION,1])
class Lens:
    def __init__(self):
        self.ctx=gl.create_standalone_context(require=430)
        self.lum=self.ctx.compute_shader((here/'optics.comp').read_text(encoding='utf-8'))
        self.cut=self.ctx.compute_shader((here/'cut.comp').read_text(encoding='utf-8'))
        self.src,self.hot,self.out=None,None,None
    def __call__(self,photo,s,i,f,mix=1.,flare=1.,dofade=True):
        h,w=photo.shape[:2]
        ctx=self.ctx
        if not self.src or self.src.size!=(w,h):
            if self.src:self.src.release();self.hot.release();self.out.release()
            self.src=ctx.texture((w,h),3,dtype='f4')
            self.hot=ctx.texture((w,h),4,dtype='f2')
            self.out=ctx.texture((w,h),4,dtype='f1')
            self.src.repeat_x=self.src.repeat_y=self.hot.repeat_x=self.hot.repeat_y=False
        a=cv.cvtColor(photo,cv.COLOR_BGR2RGB).astype('f4')
        a*=1./65535.
        self.src.write(a.tobytes())
        self.src.build_mipmaps(max_level=5);self.src.use(location=1)
        self.hot.bind_to_image(0,read=False,write=True)
        self.lum['plate'].value=1
        self.lum.run((w+15)//16,(h+15)//16,1);ctx.memory_barrier()
        self.hot.build_mipmaps(max_level=7)
        self.src.use(location=1);self.hot.use(location=2)
        self.out.bind_to_image(0,read=False,write=True)
        u=self.cut
        style=key[s.name]
        loc=sun(s.pose(i/(s.count-1)),s,photo)
        fade=1.
        if dofade and s.name=='L20' and i>=s.count-12:
            f0=(s.count-i-1)/12
            fade=f0*f0*(3-2*f0)
        for name,val in dict(sun=loc,plate=1,hot=2,frame=f,timing=style[:4],finish=(*style[4:],fade),mixlevel=mix,flare=flare).items():
            u[name].value=val
        u.run((w+15)//16,(h+15)//16,1);ctx.memory_barrier()
        a=np.frombuffer(self.out.read(),np.uint8).reshape(h,w,4)
        return cv.cvtColor(a,cv.COLOR_RGBA2BGR),loc
def sheet(folder):
    folder.mkdir(parents=True,exist_ok=True)
    with open(folder/'shots.csv','w',encoding='utf-8',newline='')as out:
        w=csv.writer(out, lineterminator='\n')
        w.writerow(['start','end','shot','frames','cue'])
        start=0
        for s in shots:
            w.writerow([f'{start/24:.6f}',f'{(start+s.count)/24:.6f}',s.name,s.count,s.note])
            start+=s.count
def process():
    p=argparse.ArgumentParser()
    p.add_argument('--seq',default='')
    p.add_argument('--ids',default='all')
    p.add_argument('--src',default='frames')
    p.add_argument('--dst',default='grade')
    p.add_argument('--mix',type=float,default=1.)
    p.add_argument('--flare',type=float,default=1.)
    p.add_argument('--no-fade',action='store_true')
    args=p.parse_args()
    # Keep generated data separate from the signed-off edit in the checkout.
    sheet(root/'qa')
    t=time.time();lens=Lens()
    folder=root/args.dst
    offset=0;paths=[]
    for shot in shots:
        if not args.seq or shot.name in args.seq.split(','):
            which={'all':range(shot.count),'proof':[0,shot.count//2,shot.count-1],'samples':[0,shot.count//4,shot.count//2,shot.count*3//4,shot.count-1],'mid':[shot.count//2]}
            ids=which[args.ids] if args.ids in which else list(map(int,args.ids.split(',')))
            for i in ids:
                path=Path(shot.name)/('f%04d.png'%(shot.phase+i))
                paths.append((shot,i,offset+i,root/args.src/path,folder/path))
        offset+=shot.count
    with ThreadPoolExecutor(5) as pool:
        queue=[];back=[]
        def schedule(j):
            if j<len(paths):queue.append(pool.submit(read,paths[j][3]))
        for j in range(6):schedule(j)
        for j,(s,i,f,src,dst) in enumerate(paths):
            array=queue.pop(0).result();schedule(j+6)
            frame,loc=lens(array,s,i,f,args.mix,args.flare,not args.no_fade)
            back.append(pool.submit(save,dst,frame))
            if len(back)>5:back.pop(0).result()
            if j%12==0 or s.name in ('L19','L20') or len(paths)<34:
                print(j,s.name,i,'sun',*[round(v,4)for v in loc],'seconds',round(time.time()-t,2),flush=True)
        for task in back:task.result()
    print(len(paths),'frames',round(time.time()-t,2),'seconds')
if __name__=='__main__':process()
