"""Assemble exactly 1104 frames, master & mobile projection. Image transport is frame based; no interpolation."""
import json,subprocess as sp,os,sys,csv,time,argparse,hashlib,shutil
from pathlib import Path
from edit import shots
here=Path(__file__).resolve().parent
root=Path(os.environ.get("MERIDIAN",(Path.home()/'Meridian-Cache')))
fps=24
p=argparse.ArgumentParser()
p.add_argument('--name',default='Overlook')
p.add_argument('--src',default='grade')
p.add_argument('--score',type=Path,default=root/'soundB/score.wav')
p.add_argument('--out',type=Path,default=here.parent/'delivery')
p.add_argument('--stats',type=Path,default=here.parent/'qa')
p.add_argument('--only',default='picture,master,web')
p.add_argument('--rate',type=int,default=4895)
p.add_argument('--web-preset',default='veryslow')
p.add_argument('--zones',default='0,63,b=1.76/64,107,b=1.52/108,143,b=1.458/144,191,b=1.385/192,235,b=0.86/236,275,b=0.857/276,327,b=1.105/328,365,b=1.076/366,397,b=1.045/398,458,b=1.197/459,504,b=1.016/505,551,b=0.807/552,599,b=0.892/600,657,b=0.845/658,694,b=1.225/695,743,b=1.197/744,792,b=1.018/793,839,b=1.125/840,887,b=0.924/888,943,b=.958/944,945,b=1.226/946,983,b=.8/984,1031,b=1.117/1032,1090,b=1.807/1091,1103,b=1.849',help='Optional per-shot x264 2-pass bit allocation')
p.add_argument('--web-tune',default='aq-mode=3:aq-strength=0.71:ref=4:bframes=6:qcomp=0.704:deblock=-1,-1:rc-lookahead=84:psy-rd=0.97,0.06:trellis=2:subme=11')
p.add_argument('--encoder',default='libx264')
p.add_argument('--qc',action='store_true')
p.add_argument('--replace',action='store_true',help='Replace only files in the destination of this run')
a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True);a.stats.mkdir(exist_ok=True,parents=True)
flag=a.only.split(',')
ref=root/(a.name+'.mkv')
stems=[(s.name,i,s.phase+i)for s in shots for i in range(s.count)]
def ff():return ['ffmpeg','-v','error','-xerror','-y' if a.replace else '-n','-nostdin']
sig=['-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv']
def conform():
    print('Film scan',ref,flush=True)
    files=[root/a.src/s/('f%04d.png'%n)for s,i,n in stems]
    assert len(files)==1104 and all(f.is_file() for f in files)
    cmd=ff()+['-framerate','24','-f','image2pipe','-c:v','png','-i','pipe:0',
             '-vf','scale=out_color_matrix=bt709:out_range=tv:flags=spline+accurate_rnd+full_chroma_int,format=yuv420p',
             '-an','-c:v','ffv1','-level','3','-slices','16','-slicecrc','1',*sig,str(ref)]
    with sp.Popen(cmd,stdin=sp.PIPE) as task:
        for k,f in enumerate(files):
            task.stdin.write(f.read_bytes())
            if k%96==0:print('scan',k,flush=True)
        task.stdin.close()
        if task.wait():raise RuntimeError('Picture conform failed')
    status=json.loads(sp.check_output(['ffprobe','-v','error','-count_packets','-show_streams','-of','json',str(ref)]))['streams'][0]
    assert status['nb_read_packets']=='1104' and status['width']==1920 and status['height']==1080
def vmaf(output):
    stats=a.stats/(output.stem+'-vmaf.json')
    result=sp.run(ff()+['-i',str(output),'-i',str(ref),'-filter_complex',
            '[0:v]settb=AVTB,setpts=N/(24*TB)[enc];[1:v]settb=AVTB,setpts=N/(24*TB)[ref];[enc][ref]libvmaf=log_fmt=json:log_path='+stats.name+':n_threads=10:feature=name=float_ssim','-an','-f','null','-'],cwd=a.stats)
    result.check_returncode()
    data=json.loads(stats.read_text())
    assert len(data['frames'])==len(stems)
    q=[v['metrics']['vmaf']for v in data['frames']]
    n=0;report={}
    for s in shots:
        values=q[n:n+s.count]
        report[s.name]={'mean':round(sum(values)/len(values),3),'min':round(min(values),3),'frame':n+values.index(min(values))}
        n+=s.count
    report['all']={m:v['mean'] for m,v in data['pooled_metrics'].items()}
    (a.stats/(output.stem+'-quality.json')).write_text(json.dumps(report,indent=2),encoding='utf-8')
    print('VMAF mean, worst shot',report['all']['vmaf'],min((v['mean'],k)for k,v in report.items() if k!='all'),flush=True)
def encode(mode):
    HQ=mode=='master'
    dest=(a.out/(a.name+('-HQ' if HQ else '')+'.mp4')).resolve()
    if dest.exists() and not a.replace:raise FileExistsError(dest)
    stamp='Meridian / Dawn at the High Station'
    keys=[str(sum(q.count for q in shots[:i])/fps)for i in range(len(shots))]
    for k in ([0] if HQ else [1,2]):
        started=time.monotonic()
        print(mode,k,'writing',dest,flush=True)
        tune=':zones='+a.zones if a.zones and not HQ else ''
        cmd=ff()+['-i',str(ref)]
        if k!=1:cmd+=['-i',str(a.score)]
        cmd+=['-map','0:v:0','-vf','settb=1/24,setpts=N,setparams=range=limited:color_primaries=bt709:color_trc=bt709:colorspace=bt709','-r','24','-c:v',a.encoder,'-threads','14',
              '-preset','slow' if HQ else a.web_preset,'-profile:v','high','-level:v','4.1',
              '-x264-params',('aq-mode=3:aq-strength=0.8:ref=4:bframes=5:qcomp=0.68:deblock=-1,-1:rc-lookahead=64' if HQ else a.web_tune)+tune,
              '-force_key_frames',','.join(keys),'-g','84','-sc_threshold','0',*sig]
        if HQ:cmd+=['-crf','13','-maxrate','42M','-bufsize','56M']
        else:cmd+=['-passlogfile',str(root/(a.name+'-rate')),'-pass',str(k),'-b:v',str(a.rate)+'k','-maxrate','15900k','-bufsize','18900k']
        if k==1:cmd+=['-an','-f','null','-']
        else:cmd+=['-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0','-map','1:a:0','-c:a','aac','-b:a','320k' if HQ else '256k','-ar','48000','-ac','2','-metadata','title='+stamp,
                   '-metadata','artist=Meridian','-metadata','comment=The Gold Line • 17','-movflags','+faststart+write_colr',
                   '-video_track_timescale','24000','-t','46',str(dest)]
        sp.run(cmd,check=True)
        print('Encoded',mode,k,round(time.monotonic()-started,2),flush=True)
    assert dest.is_file()
    print(dest.name,dest.stat().st_size,'bytes',hashlib.sha256(dest.read_bytes()).hexdigest(),flush=True)
    if a.qc:vmaf(dest)
if __name__=='__main__':
    if 'picture' in flag:conform()
    if 'master' in flag:encode('master')
    if 'web' in flag:encode('web')
