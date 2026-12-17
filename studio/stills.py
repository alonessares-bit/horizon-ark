"""Inspect temporal runs at native scale and compile an editorial contact sheet, using the actual H.264 file."""
from pathlib import Path
import sys,os,argparse
from edit import shots
from PIL import Image,ImageFont,ImageDraw
import cv2 as cv,numpy as np
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('file',type=Path)
p.add_argument('where',type=Path)
p.add_argument('--compact',action='store_true')
args=p.parse_args()
dst=args.where;dst.mkdir(parents=True,exist_ok=True)
clock=ImageFont.truetype(str(Path(os.getenv('WINDIR','C:/Windows'))/'Fonts'/'GARA.TTF'),22)
def img(array,w):
    b=cv.resize(array,(w,round(w*9/16)),interpolation=cv.INTER_AREA)
    return Image.fromarray(cv.cvtColor(b,cv.COLOR_BGR2RGB))
def store(canvas,name,qual=96):
    canvas.save(dst/name,quality=qual,subsampling=0,optimize=True)
def compose(cols,rows,h,w,pad=3):return Image.new('RGB',((w+pad)*cols-pad,(h+pad)*rows-pad),(9,12,16))
chosen=[0,7,23,5,13,31,42,24,31,28,32,11,5,42,15,23,27,31,20,41,31,26,39]
times=[16,7,11,8,17,21,34,18,20,36,16,21,18,22,17,25,24,30,17,44,20,23,37]
# Camera-risk and depth-occlusion regions, in the coordinates of the 1920x1080 export
patches={1:(953,459),2:(432,367),3:(1137,582),4:(951,457),5:(1134,616),6:(881,561),7:(980,494),8:(1059,381),9:(1123,355),10:(981,536),11:(1044,450),12:(1251,598),13:(932,226),14:(981,523),15:(789,658),16:(826,517),17:(940,524),18:(906,501),19:(724,289),20:(1583,311)}
patches={**{k+3:v for k,v in patches.items()},1:(363,809),2:(1473,353),3:(1154,249)}
# Explicit BT.709 decoding for judging the approved color transform at full resolution.
import subprocess as sp
class Print:
    size=1920*1080*3
    def __init__(self,file):
        self.process=sp.Popen(['ffmpeg','-v','error','-xerror','-nostdin','-i',str(file),'-an','-vf','scale=in_color_matrix=bt709:out_range=pc:flags=spline+accurate_rnd+full_chroma_int','-f','rawvideo','-pix_fmt','bgr24','pipe:1'],stdout=sp.PIPE)
    def read(self):
        data=self.process.stdout.read(self.size)
        if not data:return False,None
        assert len(data)==self.size
        return True,np.frombuffer(data,np.uint8).reshape((1080,1920,3))
    def release(self):
        self.process.stdout.close()
        self.process.wait()
        assert self.process.returncode==0
reel=Print(args.file)
n=0;lst=[];edges=[];big=compose(4,6,297,480,9);dr=ImageDraw.Draw(big)
for j,s in enumerate(shots):
    frames=[]
    for i in range(s.count):
        ok,bgr=reel.read()
        assert ok and bgr.shape==(1080,1920,3)
        frames.append(bgr)
    k=chosen[j]
    x=(j%4)*489;y=(j//4)*306
    big.paste(img(frames[k],480),(x,y))
    dr.text((x+3,y+273),f'{n//24//60:d}’{n//24%60:02d}”{n%24:02d}     {s.name}',fill=(222,190,136),font=clock)
    lst.append(frames[k])
    if j:
        edges.append(tail+[cv.resize(a,(320,180),interpolation=cv.INTER_AREA) for a in frames[:5]])
    tail=[cv.resize(a,(320,180),interpolation=cv.INTER_AREA) for a in frames[-5:]]
    # A native-size crop at the risk position. Also inspect all cuts across five frames on either side.
    if not args.compact:
        k=times[j]
        crop=compose(3,2,224,416)
        x,y=patches[j+1]
        for r,index in enumerate(range(k-3,k+3)):
            patch=frames[index][y-112:y+112,x-208:x+208]
            crop.paste(Image.fromarray(cv.cvtColor(patch,cv.COLOR_BGR2RGB)),((r%3)*419,(r//3)*227))
        store(crop,'crop-'+s.name+'.jpg')
        for i in [0,s.count//2,s.count-1]:
            if s.name=='L20' and i==s.count-1:i-=15
            store(img(frames[i],1920),f'{s.name}_{i}.jpg',97)
    n+=s.count
assert not reel.read()[0] and n==1104
reel.release()
dr.text((1477,1567),'OVERLOOK',fill=(244,216,166),font=clock)
dr.text((1477,1601),'46 s    /    1,104 frames    /    24 fps',fill=(211,215,216),font=clock)
store(big,'sequence.jpg')
sixteen=compose(4,4,225,400,3)
for r,j in enumerate((0,1,2,3,4,5,6,9,11,12,14,15,17,19,21,22)):
    sixteen.paste(img(lst[j],400),(r%4*403,r//4*228))
store(sixteen,'sixteen.jpg')
for p0 in range(0,len(edges),5):
    block=edges[p0:p0+5]
    for variant,w in [('cut',320),('mini',148)]:
        h=round(w*9/16)
        page=compose(10,len(block),h,w,3)
        for j,edge in enumerate(block):
            for m,bgr in enumerate(edge):page.paste(img(bgr,w),(m*(w+3),j*(h+3)))
        store(page,f'{variant}-{p0//5+1}.jpg')
for ix in [0,1,2,4,5,6,9,10,12,13,14,16,19,22]:
    store(img(lst[ix],1920),'still-%02d.jpg'%(ix+1),98)
