"""Extract decoded, unretouched frame zero and contact sheets at phone scale.
Run from the project studio, or pass another 16:9 film and four cut frames.
"""
from pathlib import Path
import argparse, subprocess as sp, hashlib, io, json
from PIL import Image, ImageDraw, ImageFont, ImageOps
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('film',type=Path)
p.add_argument('--previous',type=Path)
p.add_argument('--dest',type=Path,default=Path('../qa'))
p.add_argument('--cover',type=Path)
p.add_argument('--starts',default='0,64,108,144',help='First frame of each shot in the inspection window')
p.add_argument('--title',default='MERIDIAN')
a=p.parse_args()
starts=[int(k)for k in a.starts.split(',')]
assert len(starts)==4 and starts[0]==0 and starts==sorted(set(starts))
a.dest.mkdir(parents=True,exist_ok=True)
paper='#f6ecda'; golden='#d9b980'; backdrop='#081017'; pale='#a5bdca'
def font(size,ref='GARA.TTF'):
    for f in [Path('C:/Windows/Fonts')/ref,'DejaVuSerif.ttf']:
        try:return ImageFont.truetype(str(f),size)
        except OSError:pass
    return ImageFont.load_default(size=size)
def put(im,x,y,s,size,ink=paper,ref='GARA.TTF',anchor='lm'):
    ImageDraw.Draw(im).text((x,y),s,font=font(size,ref),fill=ink,anchor=anchor)
def stamp(fr,n):
    frames=round(n)
    return f'{fr//frames:02d}s  {fr%frames:02d}f'
def decode(src,indices):
    args=['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,avg_frame_rate,color_space','-of','json',str(src)]
    info=json.loads(sp.check_output(args))['streams'][0]
    w,h=info['width'],info['height']
    assert w*9==h*16
    n,d=map(int,info['avg_frame_rate'].split('/'))
    select='select='+'+'.join(f'eq(n\\,{k})'for k in sorted(set(indices)))
    opts=select+',scale='+('in_color_matrix=bt709:'if info.get('color_space')=='bt709'else'')+'out_range=pc:flags=spline+accurate_rnd+full_chroma_int'
    args=['ffmpeg','-loglevel','error','-nostdin','-xerror','-i',str(src),'-an','-vf',opts,'-fps_mode','passthrough','-frames:v',str(len(set(indices))),'-f','rawvideo','-pix_fmt','rgb24','pipe:1']
    frames={}
    with sp.Popen(args,stdout=sp.PIPE)as task:
        for f in sorted(set(indices)):frames[f]=Image.frombytes('RGB',(w,h),task.stdout.read(3*w*h))
        task.stdout.close()
        if task.wait():raise RuntimeError('ffmpeg')
    return frames,n/d
def fit(im,w):
    return im.resize((w,round(w*9/16)),Image.Resampling.LANCZOS)
def save(im,name):im.save(a.dest/name,quality=96,subsampling=0,optimize=True)
indices=[]
for i,j in zip(starts,starts[1:]+[starts[-1]+12]):
    indices.extend([i,i+round((j-i-1)/3),i+round((j-i-1)*2/3),j-1])
imgs,rate=decode(a.film,indices)
if a.cover:
    a.cover.parent.mkdir(exist_ok=True,parents=True)
    imgs[0].save(a.cover,quality=99,subsampling=0,optimize=True)
out=Image.new('RGB',(1536,1270),backdrop)
put(out,35,32,' / '.join((a.title,'THE FIRST SIX SECONDS' if starts[-1]/rate==6 else 'FIRST LIGHT')),28,golden)
put(out,1503,32,stamp(0,rate),22,pale,'consola.ttf','rm')
out.paste(fit(imgs[0],1536),(0,64))
for n,i in enumerate(starts[1:]):
    x=n*514
    out.paste(fit(imgs[i],508),(x,934))
    put(out,x+20,1244,stamp(i,rate),20,golden,'consola.ttf')
    put(out,x+485,1244,'%02d'%(n+2),23,pale,'GARA.TTF','rm')
save(out,'Opening.jpg')
for grey in (False,True):
    out=Image.new('RGB',(1292,846),backdrop)
    for i,j in enumerate(indices):
        x=(i%4)*324;y=(i//4)*212
        tile=fit(imgs[j],320)
        out.paste(ImageOps.grayscale(tile) if grey else tile,(x,y))
        put(out,x+4,y+194,stamp(j,rate),14,pale,'consola.ttf')
    save(out,'Phone-BW.jpg'if grey else'Phone.jpg')
if a.previous:
    old,_=decode(a.previous,[0])
    pair=Image.new('RGB',(1928,604),backdrop)
    for x,still,title in [(0,old[0],'I      /      PIER   17'),(968,imgs[0],'II      /      THE   OVERLOOK')]:
        pair.paste(fit(still,960),(x,0))
        put(pair,x+24,572,title,25,golden)
        put(pair,x+938,572,'F 0000',20,pale,'consola.ttf','rm')
    save(pair,'First-frames.jpg')
(a.dest/'opening.json').write_text(json.dumps(dict(film=a.film.name,sha256=hashlib.sha256(a.film.read_bytes()).hexdigest(),starts=starts,sampled_frames=indices,fps=rate,decoded_rgb_frame_zero=hashlib.sha256(imgs[0].tobytes()).hexdigest()),indent=2),encoding='utf8')
print(a.film.name,starts,len(indices),rate)
