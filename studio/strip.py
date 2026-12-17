import sys
from pathlib import Path
from PIL import Image,ImageDraw
out,root,takes,wide,cols=sys.argv[1:]
w=int(wide);h=round(w*9/16);cols=int(cols)
paths=[]
for name in takes.split(','):
    d=Path(root)/name
    files=sorted(d.glob('f*.png'))
    ix=[round(k*(len(files)-1)/(cols-1)) for k in range(cols)]
    if files:paths.extend([files[j] for j in ix])
im=Image.new('RGB',((w+3)*cols,(h+3)*((len(paths)+cols-1)//cols)))
dr=ImageDraw.Draw(im)
for i,p in enumerate(paths):
    x,y=i%cols*(w+3),i//cols*(h+3)
    im.paste(Image.open(p).convert('RGB').resize((w,h),Image.Resampling.LANCZOS),(x,y))
    dr.text((x+3,y+3),p.parent.name+'/'+p.stem,fill='white',stroke_width=1,stroke_fill='black')
im.save(out,quality=93,subsampling=0)
