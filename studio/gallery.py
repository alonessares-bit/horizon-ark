"""Build a single offline, first-person WebGL 2 atlas of the actual sets. All textures originate in Cycles."""
from pathlib import Path
import numpy as np,cv2 as cv
import base64,shutil,json,argparse,subprocess as sp,os,hashlib,math

here=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--cache',type=Path,default=Path(os.getenv('MERIDIAN',Path.home()/'Meridian-Cache')))
p.add_argument('--src',default='observatory')
p.add_argument('--out',type=Path,default=here.parent/'delivery'/'Overlook-Views.html')
p.add_argument('--score',type=Path)
p.add_argument('--quality',type=int,default=92)
p.add_argument('--draft',action='store_true')
p.add_argument('--webp-only',default='')
p.add_argument('--repack',action='store_true')
a=p.parse_args()
root=a.cache.resolve()
d=root/('app-test' if a.draft else 'app')
d.mkdir(parents=True,exist_ok=True)
if a.draft and a.out.name=='Overlook-Views.html':a.out=d/'Survey.html'
# name, contrast, chroma, print black, rolloff, bloom
entries=[('observatory',1.034,1.038,.024,.248,.79),('arrivals',1.046,.947,.014,.236,.817),('supper',1.062,.927,.021,.224,.871),('book',1.043,1.061,.054,.25,.805),('roses',1.093,.933,.018,.233,.926),('balcony',1.084,1.066,.024,.252,.814)]
def tcurve(image,gamma,sat,black,shoulder,bloom):
    h,w=image.shape[:2]
    work=np.empty((h,w,3),np.uint8)
    div=65535. if image.dtype==np.uint16 else 255.
    # Decimate the bright pass in linear array space. Wrap only on the longitude seam.
    wide=cv.resize(image,(w//4,h//4),interpolation=cv.INTER_AREA).astype(np.float32)/div
    hot=np.power(np.maximum(wide-.527,0),2)*2.43
    bl=np.zeros_like(wide)
    for sigma,factor in [(1.133,.163),(3.87,.144),(9.03,.069),(21.32,.048)]:
        pad=math.ceil(sigma*3.64)
        bl+=cv.GaussianBlur(np.pad(hot,((0,0),(pad,pad),(0,0)),mode='wrap'),(0,0),sigma)[:,pad:-pad]*factor
    for a0 in range(0,h,128):
        b=min(a0+128,h)
        rgb=image[a0:b].astype(np.float32)/div
        y=cv.cvtColor(rgb,cv.COLOR_BGR2GRAY)
        t=np.power(np.maximum(.0001,(y-black)/(1.-black)),1./gamma)
        t+=t*(1.-t)*(t-.303)*shoulder
        sr=rgb-y[:,:,None]
        out=sr*sat+t[:,:,None]
        local=image[max(0,a0-12):min(h,b+12)]
        pad=min(a0,12)
        lum=cv.cvtColor(local,cv.COLOR_BGR2GRAY)
        detail=y-cv.GaussianBlur(lum,(0,0),1.21)[pad:pad+b-a0].astype(np.float32)/div
        out+=np.clip(.362*detail,-.027,.041)[:,:,None]
        out+=np.square(1.-np.clip(y*1.883,0.,1.))[:,:,None]*np.float32([.026,.017,.007])
        lo=max(0,a0//4-1);hi=min(h//4,b//4+1)
        gf=cv.resize(bl[lo:hi],(w,4*(hi-lo)),interpolation=cv.INTER_LINEAR)[a0-lo*4:b-lo*4]
        out+=gf*np.float32([.883,.937,1.])*bloom*(1.-.86*t[:,:,None])
        out=np.where(out>.936,1.-.064*np.exp(-np.maximum(0,out-.936)/.064),out)
        out=np.where(out<.022,.022*np.exp(np.minimum(0,out-.022)/.022),out)
        work[a0:b]=np.clip(out*255+.5,0,255).astype('uint8')
    return work
def encode(v):
    name=v[0]
    tile=d/(name+'.webp')
    if not a.repack:
        if a.draft:
            path=next((root/q/(name+'.png') for q in (a.src,'survey3','survey2','survey') if (root/q/(name+'.png')).exists()),None)
        else:path=root/a.src/(name+'.png')
        if not path or not path.is_file():raise FileNotFoundError(name)
        image=cv.imread(str(path),cv.IMREAD_UNCHANGED)
        h,w=image.shape[:2]
        if w != 2*h:
            raise ValueError(f'{name}: expected a 2:1 panorama, got {w}x{h}')
        if not a.draft and w < 4096:
            raise ValueError(f'{name}: {w}px wide. Use --draft for previews below 4096px.')
        mapped=tcurve(image,*v[1:])
        del image
        cv.imwrite(str(tile),mapped,[int(cv.IMWRITE_WEBP_QUALITY),a.quality])
        print(tile.name,w,h,tile.stat().st_size,hashlib.sha256(tile.read_bytes()).hexdigest()[:12],flush=True)
    return tile
def uri(f,typ):return 'data:'+typ+';base64,'+base64.b64encode(f.read_bytes()).decode()
if a.webp_only:
    for v in entries:
        if v[0] in a.webp_only.split(','):encode(v)
else:
    photos=[uri(encode(v),'image/webp') for v in entries]
    music=d/'meridian.mp3'
    if not a.repack or not music.exists():
        sp.run(['ffmpeg','-y','-v','error','-i',str(a.score or root/'soundB/score.wav'),'-c:a','libmp3lame','-b:a','192k','-af','afade=t=out:st=45.69:d=0.302','-map_metadata','-1',str(music)],check=True)
    tpl=(here/'gallery.html').read_text(encoding='utf8')
    doc=tpl.replace('/*@PANOS@*/[]',json.dumps(photos)).replace('/*@MUSIC@*/""',json.dumps(uri(music,'audio/mpeg')))
    a.out.parent.mkdir(exist_ok=True,parents=True)
    a.out.write_text(doc,encoding='utf8')
    print(a.out,a.out.stat().st_size)
