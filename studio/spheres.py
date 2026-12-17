"""Render first-person observation spheres. Locations are in observations.py and the film shares the sun rig."""
from pathlib import Path
import os,sys,subprocess,shlex,json,argparse,shutil
here=Path(__file__).resolve().parent
cache=Path(os.getenv('MERIDIAN',Path.home()/'Meridian-Cache'))
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--blender',default=os.getenv('BLENDER','blender'))
p.add_argument('--cache',default=cache,type=Path)
p.add_argument('--scenes',default='overlook,station,ebb,atlas,market,basilica')
p.add_argument('--dest',default='')
p.add_argument('--proof',action='store_true')
p.add_argument('--size',default=0,type=int)
p.add_argument('--samples',default=0,type=int)
p.add_argument('--replace',action='store_true')
p.add_argument('--only',default='')
p.add_argument('--run',action='store_true',help='Actually render. When omitted, only print the commands.')
v=p.parse_args()
recipe=json.loads((here/'recipe.json').read_text(encoding='utf8'))
b=Path(shutil.which(v.blender)or v.blender).resolve()
if v.run and not b.is_file():p.error('Supply --blender with the path to Blender 5.3')
os.environ.update(BLENDER=str(b), MERIDIAN=str(v.cache.resolve()))
env=os.environ.copy()
env['MERIDIAN']=str(v.cache.resolve())
out=v.cache/(v.dest or ('survey' if v.proof else 'observatory'))
if v.run:out.mkdir(exist_ok=True,parents=True)
survey={'station':'arrivals,platform','ebb':'restaurant,supper','market':'arcade,roses','atlas':'library,book','basilica':'balcony'}
release={'station':'arrivals','ebb':'supper','market':'roses','atlas':'book','basilica':'balcony'}
for locations in [survey,release]:locations['overlook']='observatory'
for scene in v.scenes.split(','):
    place=recipe['locations'][scene]
    views=(v.only or (survey if v.proof else release)[scene]).split(',')
    if scene=='basilica' and len(views)>1:raise ValueError('Only one terrace can be mounted at once')
    n=v.samples or (9 if v.proof else max(118,place['samples']))
    w=v.size or (1536 if v.proof else 8192)
    assert w%4==0
    cmd=[str(b),'-b','--factory-startup','-t','12','--python-exit-code','9','--python','shoot.py','--',scene,'--sphere',','.join(views),
        '--out',str(out.resolve()),'--width',str(w),'--samples',str(n),*shlex.split(place['options'])]
    if scene=='overlook':
        assert views==['observatory']
        for part in ['near','below']:
            layer=cmd+['--deck',part]
            print(subprocess.list2cmdline(layer),flush=True)
            if v.run:
                if not v.replace and (out/('observatory-'+part+'.exr')).exists():raise FileExistsError(part)
                subprocess.run(layer,cwd=here,env=env,check=True)
        if v.run:
            from upper_view import develop
            develop(out)
        continue
    print(subprocess.list2cmdline(cmd),flush=True)
    if v.run:
        if not v.replace:
            for name in views:
                if (out/(name+'.png')).exists():raise FileExistsError(name)
        subprocess.run(cmd,cwd=here,env=env,check=True)
