"""Reopen one set or rebuild the film. Use a new --cache for look tests. No network services."""
import argparse,subprocess,os,sys,csv,shlex,json,shutil
from pathlib import Path
from edit import shots
HERE=Path(__file__).resolve().parent
recipe=json.loads((HERE/'recipe.json').read_text(encoding='utf-8'))
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--blender',default=os.environ.get('BLENDER','blender'))
p.add_argument('--cache',type=Path,default=Path(os.environ.get('MERIDIAN',Path.home()/'Meridian-Cache')))
p.add_argument('--outputs',type=Path,help='Delivery destination, defaults to the chosen cache / delivery')
p.add_argument('--shots',default='',help='Comma-separated shot codes. Blank selects the full cut.')
p.add_argument('--stage',default='render,sky,grade,score,print',help='Subsets can be used to resume: render,sky,grade,score,print,verify')
p.add_argument('--proof',action='store_true',help='Five frames per requested shot with reduced sampling and resolution')
p.add_argument('--blend',action='store_true',help='Save one editable Blender file per shot as well')
p.add_argument('--motion-proof',action='store_true',help='Complete frame sequence in a separate reduced-resolution cache')
p.add_argument('--dry-run',action='store_true')
p.add_argument('--replace',action='store_true')
p.add_argument('--vmaf',action='store_true')
p.add_argument('--threads',type=int,default=12)
args=p.parse_args()
selection=args.shots.upper().split(',') if args.shots else [s.name for s in shots]
modes=set(args.stage.split(','))
if any(n not in [s.name for s in shots] for n in selection):p.error('unknown shot')
if modes-set('render,sky,grade,score,print,verify'.split(',')):p.error('unknown stage')
if not(1<=args.threads<=128):p.error('unsupported thread count')
proof=args.proof or args.motion_proof
full=not proof and len(set(selection))==len(shots)
bin=Path(shutil.which(args.blender) or args.blender).resolve()
cache=args.cache.resolve()
output=(args.outputs or (cache/'delivery')).resolve()
if not args.dry_run and modes.intersection({'render','sky'}) and not bin.is_file():
    p.error('Supply --blender with the path to Blender 5.3')
env=os.environ.copy()
env.update(MERIDIAN=str(cache),BLENDER=str(bin),PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1')
PYTHON=[sys.executable,'-B','-X','utf8']
prefix=[str(bin),'-b','--factory-startup','-t',str(args.threads),'--python-exit-code','9','--python','shoot.py','--']
if not args.dry_run:
    for n in ('temp','cache','screen','qa','log','soundB'): (cache/n).mkdir(parents=True,exist_ok=True)
def run(c):
    print(subprocess.list2cmdline(c),flush=True)
    if not args.dry_run:subprocess.run(c,env=env,cwd=HERE,check=True)
def proof_ids(s):
    return ','.join(map(str,[0,s.count//4,s.count//2,s.count*3//4,s.count-1]))
def run_picture():
    work={}
    for shot in shots:
        if shot.name not in selection:continue
        item=recipe['locations'][shot.scene]
        n=21 if proof else recipe['samples'].get(shot.name,item['samples'])
        work.setdefault((shot.scene,n),[]).append(shot.name)
    for (scene,n),names in work.items():
        item=recipe['locations'][scene]
        w=item['width'] if not proof else 1152 if scene in ('terminus','overlook','dive','underway') else 960
        dest=cache/(tag+'exr' if scene in ('terminus','overlook','dive','underway') else tag+'frames')
        if not args.dry_run and not args.replace:
            for name in names:
                if any((dest/name).glob('f*.*')):
                    raise FileExistsError(f'{dest/name} contains a take. Select another cache or explicitly --replace.')
        opts=shlex.split(item['options'])
        if scene=='flyby':opts+=['--audit',str(cache/'qa/flight.json')]
        if args.blend:opts+=['--save']
        command=prefix+[scene,'--name',scene,'--seq',','.join(names),'--frames','proof' if proof and not args.motion_proof else 'all','--width',str(w)]
        if scene=='overlook':
            # Keep a composite 3D camera for inspection. Render independent scene-linear layers.
            if args.blend:
                run(prefix+[scene,'--name','HighStation','--seq',','.join(names),'--frames','0','--width',str(w),
                    '--samples',str(n),'--out',str(cache/'projection')]+opts)
                opts.remove('--save')
            near=cache/(tag+'deck-exr')
            if not args.replace and any(any((near/name).glob('f*.*')) for name in names):raise FileExistsError(near)
            run(command+['--samples',str(16 if proof else 84),'--deck','near','--out',str(near)]+opts)
            opts+=['--deck','below']
        run(command+['--samples',str(n),'--out',str(dest)]+opts)
tag='proof-' if proof else ''
if 'verify' in modes:
    run(PYTHON+['calibre.py'])
    run(prefix+['flyby','--audit',str(cache/'qa/flight.json')]+shlex.split(recipe['locations']['flyby']['options']))
if 'render' in modes:run_picture()
if 'sky' in modes:
    for s in shots:
        if s.scene not in ('terminus','overlook','dive','underway') or s.name not in selection:continue
        opts=shlex.split(recipe[{'overlook':'balcony','dive':'crossing','underway':'street'}.get(s.scene,'atmosphere')])
        if s.scene=='overlook':opts+=['--deck',tag+'deck-exr']
        if proof:opts+=['--quality','3','--steps','249','--width','960']
        if proof and not args.motion_proof:opts+=['--frames',proof_ids(s)]
        run(PYTHON+['skyline.py',tag+'frames','--fromname',tag+'exr','--seq',s.name]+opts)
if 'grade' in modes:
    opts=['--ids','samples','--no-fade'] if proof and not args.motion_proof else []
    run(PYTHON+['finish.py','--src',tag+'frames','--dst',tag+'grade','--seq',','.join(selection)]+opts)
    if proof:run(PYTHON+['strip.py',str(cache/'qa/samples.jpg'),str(cache/'proof-grade'),','.join(selection),'350','5'])
if 'score' in modes and not proof:
    run(PYTHON+['sound/meridian.py','--out',str(cache/'soundB')])
if 'print' in modes and full:
    extras=(['--qc'] if args.vmaf else [])+(['--replace'] if args.replace else [])
    run(PYTHON+['printfilm.py','--out',str(output),'--stats',str(cache/'qa')]+extras)
print('Preflight' if args.dry_run else 'Finished',cache)
