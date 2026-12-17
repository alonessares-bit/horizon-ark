"""Shot-local measures only. They identify frames to inspect, never a substitute for screening."""
from pathlib import Path
from edit import shots
import cv2 as cv, numpy as np, argparse, csv, os, json
from concurrent.futures import ThreadPoolExecutor
root=Path(os.getenv('MERIDIAN',Path.home()/'Meridian-Cache'))
p=argparse.ArgumentParser()
p.add_argument('--film',type=Path,default=None)
p.add_argument('--src',default='grade')
p.add_argument('--seq',default='')
p.add_argument('--name',default='motion')
p.add_argument('--qa',type=Path,default=Path(__file__).resolve().parent.parent/'qa')
a=p.parse_args();a.qa.mkdir(parents=True,exist_ok=True)
cap=cv.VideoCapture(str(a.film)) if a.film else None
cv.setNumThreads(1)
def read(path):
    img=cv.imread(str(path),cv.IMREAD_GRAYSCALE)
    if img is None:raise FileNotFoundError(path)
    return cv.resize(img,(384,216),interpolation=cv.INTER_AREA)
def test(shot,images,n):
    # Independent grid of landmarks at every interval, forward/backward consistency for occlusions.
    gray=np.stack(images)
    t=np.arange(len(gray))
    avg=gray.mean(axis=(1,2))
    dif=np.abs(np.diff(gray.astype('f4'),axis=0)).mean(axis=(1,2))
    flow=cv.DISOpticalFlow.create(cv.DISOPTICAL_FLOW_PRESET_FAST)
    vel=[];errors=[]
    X,Y=np.meshgrid(np.arange(gray.shape[2],dtype='f4'),np.arange(gray.shape[1],dtype='f4'))
    for i in t[1:]:
        current=gray[i]
        prev=gray[i-1]
        dv=flow.calc(current,prev,None)
        warp=cv.remap(prev,X+dv[:,:,0],Y+dv[:,:,1],cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
        errors.append(float(cv.absdiff(current,warp)[4:-4,4:-4].mean()))
        speed=np.linalg.norm(dv[::4,::4],axis=2)
        vel.append(np.percentile(speed,[10,50,90]))
    vel=np.array(vel)
    ev=np.abs(np.diff(avg))
    return dict(shot=shot.name,start=n,count=shot.count,average_luma=float(avg.mean()),frame_diff_median=float(np.median(dif)),
        max_dL=float(np.max(ev)),dL_frame=n+int(np.argmax(ev))+1,mean_px1080_per_frame=float(vel[:,1].mean()*5),
        median_flow_min=float(vel[:,1].min()*5),median_flow_max=float(vel[:,1].max()*5),max_p90_px1080=float(vel[:,2].max()*5),
        residual_avg=float(np.mean(errors)),residual_max=float(np.max(errors)),worst_frame=n+int(np.argmax(errors))+1,
        duplicate_count=int(sum(dif<.001)))
results=[];n=0
with ThreadPoolExecutor(6)as pool:
    for s in shots:
        if cap:
            imgs=[]
            for i in range(s.count):
                ok,bgr=cap.read();assert ok and bgr.shape==(1080,1920,3)
                imgs.append(cv.resize(cv.cvtColor(bgr,cv.COLOR_BGR2GRAY),(384,216),interpolation=cv.INTER_AREA))
        if not a.seq or s.name in a.seq.split(','):
            if not cap:imgs=list(pool.map(read,[root/a.src/s.name/('f%04d.png'%(s.phase+i))for i in range(s.count)]))
            results.append(pool.submit(test,s,imgs,n))
        n+=s.count
    out=[x.result()for x in results]
if cap:
    assert not cap.read()[0]
    cap.release()
assert n==1104
for k in out:
    print(k['shot'],*(round(k[n],2)for n in ['average_luma','max_dL','mean_px1080_per_frame','max_p90_px1080','residual_max','worst_frame','duplicate_count']))
(a.qa/(a.name+'.json')).write_text(json.dumps(out,indent=2),encoding='utf-8')
