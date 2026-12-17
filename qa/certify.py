"""Strict video, cut, trim and audio tests of the encoded files. Does not confer creative approval."""
from pathlib import Path
import subprocess as sp,json,csv,hashlib,sys
from decimal import Decimal
here=Path(__file__).parent
dest=here.parent/'delivery'
cfg=list(csv.DictReader((here/'shots.csv').open(encoding='utf-8')))
def hashf(f):
    h=hashlib.sha256()
    with f.open('rb')as fp:
        for data in iter(lambda:fp.read(1024*1024),b''):h.update(data)
    return h.hexdigest()
def run(cmd):
    return sp.check_output(cmd,stdin=sp.DEVNULL)
def validate(f):
    head=['ffprobe','-v','error','-of','json']
    meta=json.loads(run(head+['-show_streams','-show_format',str(f)]))
    video,audio=meta['streams']
    assert (video['codec_name'],video['width'],video['height'],video['avg_frame_rate'],video['pix_fmt'])==('h264',1920,1080,'24/1','yuv420p')
    for tag in ['color_space','color_transfer','color_primaries']:assert video[tag]=='bt709'
    assert audio['codec_name']=='aac' and audio['sample_rate']=='48000' and audio['channels']==2
    for m in video,audio:assert abs(float(m['duration'])-46)<.002
    frames=json.loads(run(head+['-select_streams','v:0','-show_entries','frame=key_frame,best_effort_timestamp,pkt_size',str(f)]))['frames']
    expected=0;key=[]
    per=[]
    for cut in cfg:
        start=round(Decimal(cut['start'])*24)
        count=int(cut['frames'])
        assert start==expected and round(Decimal(cut['end'])*24)-start==count
        key.append(int(start))
        segment=frames[start:start+count]
        assert segment[0]['key_frame']==1
        expected+=count
        per.append(dict(shot=cut['shot'],start=start,frames=count,mbps=round(24*8*sum(int(a['pkt_size'])for a in segment)/count/1e6,3)))
    assert expected==len(frames)==1104
    assert sorted(i for i,k in enumerate(frames) if k['key_frame'])==key
    tick=int(video['time_base'].split('/')[1])//24
    assert all(int(k['best_effort_timestamp'])==tick*j for j,k in enumerate(frames))
    measure=sp.run(['ffmpeg','-v','info','-xerror','-hide_banner','-nostdin','-i',str(f),'-map','0:v','-map','0:a','-af','loudnorm=I=-14:TP=-1:LRA=12:print_format=json','-f','null','-'],stdout=sp.DEVNULL,stderr=sp.PIPE,check=True).stderr.decode('utf8',errors='replace')
    audio_stats=json.loads(measure[measure.rindex('{'):measure.rindex('}')+1])
    assert float(audio_stats['input_tp'])<-.65
    assert -17<float(audio_stats['input_i'])<-11
    report=dict(bytes=f.stat().st_size,sha256=hashf(f),format='1080p24 H.264 High BT.709 AAC stereo 48kHz',frames=expected,duration=46,allKeyframesAtCuts=key,constantTiming=True,levels={k:v for k,v in audio_stats.items() if k.startswith('input_')},allocation=per)
    print(f.name,report['bytes'],report['sha256'],report['levels'],flush=True)
    return report
result={n:validate(dest/n)for n in ('Overlook-HQ.mp4','Overlook.mp4')}
assert result['Overlook.mp4']['bytes']<30000000
(here/'release.json').write_text(json.dumps(result,indent=2),encoding='utf8')
(here/'delivery.sha256').write_text(''.join(hashf(f)+'  '+f.name+'\n' for f in sorted(dest.iterdir())if f.is_file()),encoding='utf8')
