"""Meridian / 子午线. A 46-second score arranged around the station call of Keel of Dawn.
Pitch material is made from individual CC0 notes in VCSL and VSCO 2 CE.
Everything else including weather, wheels, wing sounds and turbine passages is synthesis.
"""
import argparse,hashlib,json,subprocess
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy import signal,ndimage
from scipy.io import wavfile

ROOT=Path(__file__).resolve().parent
bank_path=ROOT/'notes.npz'
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--bank',type=Path,default=bank_path)
p.add_argument('--out',type=Path,default=ROOT)
args=p.parse_args()
args.out.mkdir(parents=True,exist_ok=True)

FS=48000
L=40
TAU=2*np.pi
R=np.random.default_rng(451700)
N=FS*L
T=np.arange(N)/FS
def nframes(t):return int(round(t*FS))
def clock(t):return T[:nframes(t)]
def power(y):return np.sqrt(np.mean(np.square(y))+1.e-15)
def norm(y):return y/power(y)
def db(y):return 10**(y/20.)
def log(y):return 20*np.log10(np.maximum(y,1e-12))
def smooth(t):return .5-.5*np.cos(np.pi*np.clip(t,0.,1.))
def gate(t,a,r):return smooth(t/a)*smooth((t[-1]-t)/r)
def midi(k):
    if isinstance(k,str):
        return 12*(int(k[-1])+1)+'C D EF G A B'.index(k[0])+int('#' in k)-int('b' in k)
    return k
def hz(k):return 440*2**((midi(k)-69)/12.)
def angle(f):return TAU/FS*np.cumsum(f)
def filt(y,lo,hi,n=2):
    return signal.sosfilt(signal.butter(n,[lo,hi],btype='bandpass',fs=FS,output='sos'),y,axis=0)
def noise(t,lo,hi):return norm(filt(R.standard_normal(len(t)),lo,hi))
def track():return np.zeros((N,2))
def add(bus,s,y,vol,pan=0):
    a=nframes(s);x=max(0,-a);z=min(len(y),N-a)
    if x>=z:return
    pan=np.clip(pan,-.99,.99)
    pg=np.stack([np.sqrt(1-pan),np.sqrt(1+pan)],axis=-1)
    if y.ndim==1:y=y[:,None]
    bus[x+a:z+a]+=(y*pg*db(vol))[x:z]
def limiter(x,rms,ceiling=-1.8):
    # Linked lookahead keeps the apparent flyby direction stable.
    y=x*db(rms)/power(x)
    for _ in range(2):
        ma=ndimage.maximum_filter1d(np.max(np.abs(y),axis=1),nframes(.040))
        gain=ndimage.uniform_filter1d(np.maximum(1.,ma/db(ceiling)),nframes(.032))
        y/=gain[:,None]
    assert np.max(np.abs(y))<.95
    return y
def drift(t,rate):
    k=int(t[-1]*rate)+3
    return np.interp(t,np.arange(k)/rate,R.standard_normal(k))
def tap(bus,go,level,pos,mass=1.,glint=.22):
    t=clock(.36)
    q=angle((117+126*np.exp(-32*t))/mass)
    attack=np.sin(q)*np.exp(-25*t/mass)+.59*noise(t,180,550)*np.exp(-t*29)
    body=glint*noise(t,1000,4800)*np.exp(-t*45)+.24*np.sin(q*2.47)*np.exp(-t*37)
    add(bus,go,gate(t,.002,.1)*(attack+body),level,pos)
def ceramic(bus,go,level,pos,f=1390):
    t=clock(1.12)
    modes=[(1.,.97,6.1),(1.066,.37,8.),(1.97,.48,9.17),(2.59,.33,13.2),(4.1,.1,19.8)]
    y=sum(np.sin(TAU*t*f*w)*v*np.exp(-c*t) for w,v,c in modes)
    add(bus,go,gate(t,.002,.2)*(y+noise(t,930,6000)*.34*np.exp(-75*t)),level,pos)
def vents(bus,go,d,g,pan,lo=90,hi=550,a=.12,r=.58):
    t=clock(d)
    x=noise(t,lo,hi)*.65+noise(t,hi*.75,min(14000,hi*2.1))*.21
    x*=.78+.17*drift(t,4.6)
    add(bus,go,x*gate(t,a,r),g,pan)
def express(bus,mid,sign,level,speed=1.):
    t=clock(6.4/speed)
    u=(t-t[-1]*.5)*speed
    yaw=np.tanh(1.13*u)*sign
    flank=np.sqrt(.74**2+u**2)
    q=angle(102.*speed*(1-.088*u/flank)+drift(t,3)*.8)
    axle=.47*np.sin(q)+.23*np.sin(q*2.013)+.081*np.sin(q*6.06)
    motor=axle+.48*noise(t,56,146)+.24*noise(t,156,355)+.11*noise(t,450,1710)
    add(bus,mid-3.2/speed,motor*gate(t,.84,1.14)*(.74/flank)**1.18,level,.73*yaw)
    for i in range(6):
        a=(i-2.5)*.341
        d=mid+a/speed
        vents(bus,d-.2,.43,level-6.1,sign*.61*np.tanh(a*1.8),212,815,.19,.26)
        for n in [0,.067]:
            tap(bus,d+n/speed,level-3.1-abs(a)*3.8,sign*.55*np.tanh((a+n)*1.64),1.19,.45)
    for p in [-1,1]:
        u0=u+.96*p
        rush=(noise(t,520,2390)*.38+noise(t,1590,4600)*.21)*np.exp(-(u0/.29)**2)
        add(bus,mid-3.2/speed,rush*gate(t,.32,.39),level-6.1,sign*.66*np.tanh(3.7*u0))
def wrap(buf,rms=-22.5):
    # Place seam three seconds into the source. A 24-second period fits an
    # integral number of MP3 frames at 48 kHz. FFmpeg also writes gapless tags.
    n=nframes(24)
    m=nframes(3)
    x=filt(buf[:m+n],32,12500)
    k=np.linspace(0,np.pi/2,m)[:,None]
    x[:m]=x[:m]*np.sin(k)+x[n:]*np.cos(k)
    return limiter(x[:n],rms,-4.7)
def quay():
    out=track()
    t=clock(27)
    add(out,0,noise(t,39,133)*(.59+.082*drift(t,1.87)),-30.1)
    for side in [-1,1]:
        canopy=noise(t,115,344)*.58+noise(t,270,950)*.31+noise(t,800,3030)*.126
        canopy*=.77+.14*drift(t,.91)
        add(out,0,canopy,-29,.78*side)
    # Broken-up moving formant bands. No spoken words or recordings.
    for j in range(45):
        span=R.uniform(.83,3.45)
        t=clock(span)
        f=R.uniform(136,271)*(1+drift(t,3.1)*.038)
        h=angle(f)
        murm=0
        for k in range(1,11):
            w=.19/k+.31*np.exp(-np.square((k*f-642)/253))+.19*np.exp(-np.square((k*f-1531)/435))
            murm+=np.sin(h*k+R.uniform(0,6))*w
        syll=smooth(.51+drift(t,7.1)*.35)
        y=(murm*.63+noise(t,238,1740)*.18)*syll
        add(out,R.uniform(0,26-span),y*gate(t,.42,span*.52),R.uniform(-38.7,-34),R.uniform(-.88,.88))
    for k in range(4):
        d=R.uniform(0,3)+5.9*k
        for j in range(6):
            tap(out,d+j*.46+R.uniform(-.02,.02),-37-abs(j-3),(-1)**k*(.55-j*.21),1.4,.21)
    for j in [3.71,5.22,16.16,22.18]:
        ceramic(out,j,-45.1,.47,R.uniform(844,1560))
        ceramic(out,j+.11,-47.4,.56,R.uniform(1150,1650))
    express(out,11.91,-1,-32.2,.72)
    for p,s in [(-.42,6.18),(.51,18.02)]:
        t=clock(3.78)
        q=angle(97*(1-.052*np.tanh(t-1.89)))
        y=.39*np.sin(q)+.11*np.sin(q*2.994)+.42*noise(t,110,267)
        add(out,s,y*gate(t,1.71,2.13),-30.8,p*np.tanh(1.91*t-3.59))
    return wrap(out,-22.1)
def pcm(x):return np.rint(32767*x).astype('<i2')
with np.load(args.bank,allow_pickle=False) as notes:
    bank=dict(notes)
for part,source in json.loads((ROOT/'source-map.json').read_text(encoding='utf-8')).items():
    if hashlib.sha256(bank[part].astype('<i2').tobytes()).hexdigest()!=source['pcm16le_sha256']:
        raise ValueError('Unexpected single note: '+part)
sub,strings,horns,metal,keys,voice,fx,air=[track() for _ in range(8)]
@lru_cache(128)
def raw(tag,key,shift):
    # Tune to concert pitch, then offset individual desks a fraction of a semitone.
    ref=min([int(k[len(tag):]) for k in bank if k.startswith(tag)],key=lambda j:abs(j-key))
    cent={'pno':6.5 if key<69 else 2.,'vc':-1,'vl':-1,'hn':0,'hp':3.5}[tag]+shift
    ratio=FS/44100*2**((ref-key-cent*.01)/12.)
    y=signal.resample_poly(bank[tag+str(ref)].astype('f4')/32768,round(1600*ratio),1600,axis=0)
    y=y*.74+.26*y.mean(axis=1,keepdims=True)
    y=filt(y,39,{'pno':8600,'vc':5200,'vl':6650,'hn':4650,'hp':7500}[tag])
    # Gain reference for the loudest 100 ms.
    q=y[:len(y)//4800*4800].reshape(-1,4800,2)
    return (y/np.sqrt(np.max(np.mean(q*q,axis=(1,2))))).astype('f4')
def key(s,k,g,span=2.3,pan=-.1,id='pno',rev=False):
    x=raw(id,midi(k),0)[:nframes(span)]
    t=T[:len(x)]
    if rev:
        add(keys,s-t[-1],x[::-1]*gate(t,.34,.09)[:,None],g,pan)
    else:
        add(keys,s,x*gate(t,.001,min(.87,span*.46))[:,None],g,pan)
def play(s,k,d,g,pan,tag,attack=.2,release=.27,detune=0):
    x=raw(tag,midi(k),detune)
    start={'vl':1.41,'vc':.78,'hn':.19}[tag]+R.random()*.67
    i=nframes(max(.05,min(start,len(x)/FS-d-release-.02)))
    x=x[i:i+nframes(d+release)]
    t=T[:len(x)]
    a=gate(t,min(d*.68,attack),min(d*.84,release))
    a*=.93+.13*np.sin(2.5*t/d)+.037*drift(t,4)
    add(horns if tag=='hn' else strings,s,x*a[:,None],g,pan)
def breath(s,k,d,g,pan,shade):
    # Breath choir. Detuned glottal pulse trains excite a changing pair of vowel
    # resonances, with individual inhalation times and asynchronous vibrato.
    t=clock(d+.41);f=hz(k)
    stack=np.zeros((len(t),2))
    for j in range(5):
        phase=angle(f*(1+.002*drift(t,3.7)+.0011*(j-2)+.003*np.sin(TAU*t*(4.68+.19*j)+j)))+R.random()*TAU
        x=(phase%(2*np.pi))/(2*np.pi)
        # Smooth asymmetric glottal cycle, suppress high order harmonics.
        pulse=np.exp(-np.square((x-.48)/.154))-.16*np.exp(-np.square((x-.67)/.094))
        stack[:,j%2]+=pulse-pulse.mean()
    y=filt(stack,99,2320)
    a=.51*filt(y,398,633)+.26*filt(y,880,1080)+.21*y
    b=.64*filt(y,630,860)+.35*filt(y,1110,1320)+.14*y
    q=(shade*smooth((t-.1)/d))[:,None]
    y=norm((1-q)*a+q*b)
    add(voice,s,y*gate(t,.64,.61)[:,None],g,pan)
def bass(s,k,d,g):
    t=clock(d+.24)
    f=hz(k)
    q=TAU*f*t-.1*np.cos(1.8*t)
    low=np.sin(q)+.39*np.sin(q*2+.08)+.24*np.sin(3*q-.07)+.066*np.sin(q*4)
    add(sub,s,low*gate(t,.094,.43),g)
    # Quiet unsteady ranks above the foundation, wide but mono-compatible.
    for side in [-1,1]:
        a=angle(2*f*(1+.00068*side+.00074*drift(t,1.7)))
        y=np.sin(a+side)+.44*np.sin(a*2)+.108*np.sin(a*6+.52*side)
        add(sub,s,y*gate(t,.43,.66),g-12.3,.76*side)
def drum(s,k,g,wide=0):
    t=clock(2.1)
    q=angle(hz(k)*(1.91*np.exp(-38*t)+.18*np.exp(-4.5*t)+1))
    wood=.69*noise(t,68,121)*np.exp(-5*t)+.18*noise(t,500,2550)*np.exp(-30*t)
    x=np.sin(q)+.34*np.sin(q*2.17)+.14*np.sin(q*3.03)
    add(sub,s,(x*np.exp(-2.58*t)+wood)*gate(t,.003,.51),g)
    if wide:
        for j in [-1,1]:
            z=.74*noise(t,141,391)+.21*noise(t,722,2140)
            add(metal,s+.041+.011*j,z*np.exp(-5.1*t)*gate(t,.01,.41),g-8,.63*j)
def steel(s,k,g,pan,d=4.5):
    t=clock(d)
    f=hz(k)
    z=0.
    for j,(mult,v) in enumerate([(1.,1.),(2.007,.47),(2.996,.38),(4.02,.29),(4.965,.19),(7.004,.093)]):
        q=t*TAU*f*mult
        z+=v*(np.cos(q)+.45*np.cos(1.0023*q))*np.exp(-t*(1.52+j*.84)/d)
    add(metal,s,z*gate(t,.016,.58),g,pan)
def phrase(s,d,melody,g):
    for j,k in enumerate(melody.split()):
        key(s+j*d+R.uniform(-.012,.012),k,g-2.4*R.random(),2.,-.53+j*.115,'hp')
def horn(s,k,d,g,p=.17,strong=False):
    play(s-.082,k,d,g,p,'hn',.18,.24)
    if strong:
        play(s-.01,k,d-.04,g-5.9,-.48,'hn',.29,.24,6)
        play(s+.018,k,d-.06,g-8.4,.55,'hn',.35,.37,-5)


# Transport passes. The engine and the turbulent wake follow separate paths.
# Doppler is derived from the change in slant range and lags differently in
# the low conduit resonance, compressor harmonics and overhead air wash.
def fly(mid,side,level,scale):
    t=clock(6.6)
    for x0,offset in enumerate([-.19,.11,.27]):
        u=t-3.3-offset
        width=[.45,.58,.74][x0]*scale
        x=np.sqrt(u*u+width*width)
        velocity=u/x
        near=(width/x)**1.35
        f=(46+x0*3.3)/scale
        rps=angle(f*(1-.157*velocity+.004*drift(t,2.4)))
        yaw=.71*side*velocity
        low=.64*np.sin(rps)+.28*np.sin(1.989*rps+1.)+.09*np.sin(rps*4.18)
        reed=.114*np.sin(4.57*rps)+.051*np.sin(9.01*rps)+.035*np.sin(14.12*rps)
        rush=.54*noise(t,48,139)+.26*noise(t,121,392)+.14*noise(t,550,1650)
        whine=noise(t,801,3520)*.13
        engine=(low+reed+rush+whine*near)*(.89+.063*np.sin(rps*.26)+.044*drift(t,4))
        add(fx,mid-3.3,engine*near*gate(t,.59,.96),level-x0*2.7,yaw)
    for j in [-1,1]:
        q=t-3.59-j*.04
        crest=np.exp(-(q/.39)**2)+.21*np.exp(-(q/1.33)**2)
        mouth=.44*noise(t,42,75)+.52*noise(t,80,273)+.19*noise(t,380,1370)+.097*noise(t,1510,6400)
        add(fx,mid-3.3,crest*mouth*gate(t,.41,.34),level-2.6,.4*j+.51*side*np.tanh(q*2.6))
    # Delayed low-frequency stern wash.
    t=clock(2.46)
    trail=noise(t,37,88)*.67+noise(t,75,216)*.42
    add(fx,mid+.07,trail*gate(t,.17,2.14),level-3.2,side*.39)

def reverb(src,d,rate,early,cut):
    y=track()
    t=clock(d)
    for side in [0,1]:
        impulse=noise(t,142,cut,)*gate(t,.07,.71)*np.exp(-t*rate)
        impulse/=np.linalg.norm(impulse)
        for ms,v in early:
            impulse[nframes(ms*.001+R.uniform(-.0075,.0075))]+=v
        x=.76*src[:,side]+.24*src[:,1-side]
        y[:,side]=signal.fftconvolve(x,impulse)[:N]
    return y


# The central cut from armillary to observatory is 254/24; the melody lands on it.
# The interval C / G / D in the library returns as a major ninth at the end.
DOME=254/24
voicings=[
(0,   'E1',  'E2 B2 G3 B3 F#4', -29.4, 3),
(2,   'C2',  'C3 G3 B3 E4', -31, 2),
(3.833,'A1',  'A2 E3 B3 C4', -35.4, 0),
(5.5,'D2','A2 F#3 A3 D4 E4',-32,0),
(7.6667,'G1','G2 D3 A3 B3 D4',-34,0),
(9.25,'B1','B2 F#3 D4 F#4',-31,1),
(DOME,'C2','C3 G3 B3 D4 E4 G4',-29,3),
(13.,'G1','G2 D3 B3 D4 G4',-29.6,3),
(15.,'D2','D3 A3 D4 E4 F#4 A4',-29,2),
(16.84,None,'',-37,0),
(17.12,'E2','E3 B3 G4',-37,0),
(19.,'A1','A2 E3 C4 E4 B4',-30,2),
(20.5,'B1','B2 G3 B3 D4 G4',-32,2),
(21.5,'D2','D3 F#3 A3 D4 E4',-31,1),
(23,'C2','C3 G3 B3 D4 E4',-31,1),
(25,'G1','G2 D3 A3 B3 D4',-31,0),
(27,'E1','E2 B2 E3 G3 B3 F#4',-31,2),
(29,'C2','C3 G3 B3 D4 E4',-30,3),
(31,'A1','A2 E3 G3 C4 E4 A4',-29.5,3),
(33.4167,'B1','B2 F#3 B3 D#4 F#4 B4',-29,3),
(35,'E1','E2 B2 G#3 B3 E4 G#4 B4',-29,2),
(37,'A1','A2 E3 A3 C#4 E4 B4',-29.4,1),
(38,'E1','E2 B2 G#3 B3 E4 F#4 B4',-30,0),
(40,None,'',-36,0)]
for (s,k,v,g,amp),(stop,*_) in zip(voicings,voicings[1:]):
    if not k:continue
    d=stop-s
    notes=v.split()
    bass(s,k,d,g+(5 if amp else 1))
    for j,note in enumerate(notes):
        lo=midi(note)<60
        pos=(.21 if lo else -.23) + R.uniform(-.29,.29)
        play(s+R.uniform(-.055,.08),note,d-.045,g-.59*j,pos,
             'vc' if lo else 'vl',.14 if amp>=2 else .43,.27,[-3,3,0][j%3])
        if amp>1 and j in (1,3):
            play(s-.093,note,d,g-6.7,-.59 if lo else .55,'vc' if lo else 'vl',.39,.37,5)
    if amp:
        # Alternate bow pressure with a 3+3+2 cell and resonant harp plucks.
        for j in range(round(d*4)):
            onset=s+.25*j+R.uniform(-.015,.017)
            a=j%8
            if a in [1,4] and amp<3:continue
            if a in [2,7] and amp==1:continue
            gain=-33+amp*2-(4.9 if a not in [0,3,6] else 0.)
            n=midi(notes[[0,1,2,0,2,1,0,2][a]])
            play(onset-.035,n,.148,gain,.32,'vc',.044,.109,0)
            if a in [0,3,6,7]:
                key(onset+.012,n+(24 if a==7 else 12),gain-3.4,1.36,-.36,'hp')
    if amp>=2 or s>=35:
        key(s+.021,midi(k)+24,g+.62,2.55,.18)
    if amp>=2 and d>1.25 and not 22<=s<27:
        for j in [2,-2]:
            breath(s-.15,notes[j],d-.085,g-2.3,-.26*j,.69)

for s,k,d,g,full in [
(.016,'E3',.71,-21,1),(.74,'B3',1.23,-21,1),(2,'D4',1.01,-23,0),
(3.03,'B3',.81,-25,0),(5.6,'F#3',1.13,-29,0),(6.77,'A3',.854,-27,0),
(7.74,'G3',1.14,-24,1),(9.24,'B3',.94,-22,0),
(DOME,'E3',.74,-20,1),(11.37,'G3',1.49,-22,0),(13,'D4',1.47,-22,1),
(14.53,'B3',.481,-23,0),(15,'A3',1.23,-22,1),(16.21,'D4',.55,-23,0),
(19,'E3',.74,-20,1),(19.76,'A3',.77,-22,1),(20.5,'B3',1.06,-22,0),
(21.58,'A3',1.21,-22,1),(23,'G3',1.42,-25,0),
(24.47,'E3',.49,-26,0),(25,'D3',1.68,-26,0),
(27.01,'E3',.69,-22,1),(27.74,'B3',1.23,-22,1),
(29,'C4',1.29,-22,1),(30.32,'G3',.61,-23,0),
(31.05,'E3',1.13,-22,0),(32.25,'A3',1.06,-23,0),(33.416,'B3',1.47,-21,1),
(35,'E3',.73,-20,1),(35.74,'B3',1.26,-20,1),(37,'C#4',.99,-20,1),
(38,'B3',.61,-22,1),(38.63,'E3',1.05,-21,1)]:
    horn(s,k,d,g,.18,full)
# Countermelody. Rests on the clock close-up and the paper bird's first step.
for s,k,d,g in [
(1.23,'G4',.74,-27),(2.,'E4',.63,-26),(2.65,'B4',1.18,-25),
(6.17,'A4',.91,-27),(7.13,'F#4',.54,-29),(8.42,'G4',.8,-26),
(9.33,'D5',.72,-26),(10.,'B4',.56,-25),(DOME,'G4',1.697,-25),
(12.32,'E4',.59,-26),(13,'D5',1.45,-23),(14.51,'B4',.46,-25),
(15.,'A4',.7,-25),(15.76,'F#5',.88,-24),
(19.,'C5',1.39,-25),(20.5,'B4',1.01,-24),(21.51,'F#4',1.4,-25),
(23.,'E4',.67,-27),(23.73,'G4',.68,-27),(24.47,'B4',.52,-25),
(25.,'A4',1.23,-25),(26.25,'G4',.5,-26),(26.76,'F#4',.33,-27),
(27,'E4',.92,-26),(28,'B4',.94,-24),(29,'G4',.91,-25),
(30.01,'C5',.97,-24),(31,'A4',.76,-26),(31.79,'B4',.69,-25),(32.51,'C5',.84,-26),
(33.416,'D#5',1.532,-24),(35,'E5',1.82,-22),(37,'C#5',.96,-23),
(38,'B4',.48,-25),(38.47,'E5',1.19,-24)]:
    play(s-.052,k,d,g,-.3,'vl',.149,.247)
for s,k,g,d in [
(.025,'E4',-25,2.28),(.765,'B4',-26,1.39),(2,'D5',-26,1.89),
(3.841,'A3',-27,2.47),(4.18,'E4',-23,2.68),(4.91,'B4',-24,1.66),
(5.27,'C5',-24,1.96),(5.67,'D4',-24,2.71),(6.46,'A4',-24,1.88),
(7.183,'F#4',-26,1.71),(7.677,'G4',-25,1.72),(8.21,'B4',-25,1.94),
(9.292,'D5',-25,1.61),(DOME,'E5',-23,2.35),(12.52,'E5',-25,2.04),
(13.03,'D5',-25,2.09),(15,'F#4',-23,1.84),
(17.137,'E4',-23,2.28),(17.78,'B4',-24,1.32),(18.264,'G5',-23,2.14),
(19.,'A4',-25,2.03),(20.5,'B4',-25,2.12),(23.,'E5',-24,2.24),(23.74,'D5',-25,2.05),
(24.53,'B4',-25,1.82),(25.05,'A4',-24,1.94),(26.33,'G4',-25,1.91),
(27.01,'E4',-24,2.58),(27.96,'B4',-25,1.94),
(28.43,'D5',-24,1.82),(29.12,'C4',-28,1.84),(29.16,'B4',-25,2.23),
(29.87,'G4',-26,1.94),(30.51,'E4',-24,1.9),(31.02,'A3',-25,3.19),
(33.42,'B3',-24,2.91),(35.,'E4',-22,2.42),(35.76,'B4',-24,2.57),
(37.01,'C#5',-24,2.23),(38.05,'B4',-23,2.36),(38.7,'E5',-22,1.36)]:
    key(s,k,g,d,-.16)
for s,d,a,g in [
(3.53,.103,'A3 E4 B4 C5 E5',-30),(5.31,.14,'F#5 D5 B4 F#4 D4',-31),
(7.66,.113,'G3 D4 G4 B4 D5',-31),(10.014,.092,'C4 G4 B4 D5 E5 G5',-27),
(14.67,.081,'A4 F#4 E4 D4',-29),(17.834,.098,'E4 B4 D5 E5 G5',-30),
(18.37,.091,'A3 E4 G4 B4 C5 E5',-28),
(22.48,.112,'C4 G4 B4 D5 E5',-29),(24.53,.109,'G3 D4 G4 B4 D5',-30),
(26.5,.115,'E3 B3 D4 E4 G4 B4',-29),(28.57,.091,'C4 G4 B4 D5 E5',-28),
(30.48,.133,'A3 E4 A4 B4 C5',-29),
(32.84,.12,'B3 F#4 B4 D#5 F#5',-29),(34.36,.104,'E3 B3 E4 G#4 B4 E5 G#5',-26),
(37.5,.12,'E4 G#4 B4 E5 F#5',-28)]:
    phrase(s,d,a,g)
for s,k in [(3.833,'A4'),(9.25,'B4'),(10.58,'E5'),(16.85,'D5'),(22.92,'G4'),(26.97,'E5'),(35.,'B4')]:
    key(s,k,-31,1.23,.31,'hp',True)
for s,k in [(.03,'E4'),(3.837,'A4'),(9.25,'B4'),(DOME,'E4'),(20.5,'B4'),(23,'E5'),
             (27,'B4'),(29,'E5'),(31,'E4'),(35,'B4'),(38,'E5')]:
    steel(s,k,-31.8 if s in [DOME,35] else -35,.44)
for s,k,d in [(31,'A3',2.38),(31.1,'E4',2.14),(33.43,'F#4',1.56),
              (35,'E4',2.93),(35,'B3',1.98),(37,'C#4',1.),(38,'B3',1.9),(38,'G#3',1.91)]:
    breath(s-.13,k,d,-29.9,-.24 if midi(k)>60 else .31,1.)
for s,k,g in [
(.0,'E1',-15),(.76,'B1',-22),(1.51,'B1',-23),(2.01,'C2',-19),
(3.53,'E1',-25),(5.5,'D2',-25),(7.67,'G1',-23),(9.25,'B1',-23),(10.,'B1',-23),(10.25,'B1',-25),
(DOME,'C2',-15),(11.34,'G1',-20),(12.09,'G1',-21),(13.,'G1',-18),(14.52,'G1',-22),
(15.,'D2',-16),(16.51,'D2',-24),(19.,'A1',-18),(19.75,'E1',-23),(20.51,'B1',-20),
(21.42,'D2',-21),(22.02,'A1',-26),(22.98,'C2',-21),(25.,'G1',-23),
(27.04,'E1',-17),(27.75,'B1',-21),(28.5,'B1',-21),(29.,'C2',-18),(30.48,'G1',-20),
(31,'A1',-15),(31.75,'E1',-21),(32.48,'E1',-19),(32.99,'A1',-22),(33.41,'B1',-16),
(34.19,'B1',-22),(34.7,'B1',-24),(35.,'E1',-14),(35.75,'B1',-20),(36.5,'B1',-20),
(37.,'A1',-15),(38,'E1',-20)]:
    drum(s,k,g,g>=-18)
# Diegetic layer. Pan follows the car and ferry in screen space.
room=quay()
for s,d,g,offset in [(-.1,2.41,-11.6,1.51),(4.86,4.91,-11.41,4.38),(15.1,2.3,-17.,14.01),(22.81,4.32,-9.16,12.03)]:
    t=clock(d)
    y=room[nframes(offset):nframes(offset)+len(t)]*gate(t,.35,.49)[:,None]
    add(air,s,y,g)
for s,d,g,lo,hi in [
    (-.34,2.1,-34,44,243),(1.43,2.49,-33,82,921),(4.02,1.62,-34,187,1168),(5.26,4.53,-37,118,890),
    (9.37,1.55,-35,183,1329),(10.41,4.82,-30,56,312),(14.82,2.18,-34,181,870),
    (17.19,1.56,-41,137,418),(18.69,2.81,-36,318,1230),(22.53,5.06,-35,180,718),
    (27.02,2.27,-34,58,361),(28.93,3.13,-30,45,279),(31.02,2.73,-34,61,388),
    (32.83,2.92,-34,158,901),(35.16,3.16,-34,47,294),(36.93,2.85,-32,46,254)]:
    vents(air,s,d,g,.1,lo,hi)
# Six cars at 18 m/s. A carriage is 22 metres including the coupler.
def gold_line(first):
    t=clock(6.3);start=first-3.
    active=1-.988*smooth((t+start-3.739)/.211)
    for j in range(6):
        u=t-3.-22/18*j;r=np.sqrt(u*u+.524**2)
        yaw=u/r
        q=angle((104.8-.74*j)*(1-18./343.*yaw)+.71*drift(t,2.44))
        axle=.47*np.sin(q)+.22*np.sin(q*2.019)+.081*np.sin(q*6.11)
        motor=axle+.54*noise(t,56,146)+.29*noise(t,156,355)+.107*noise(t,450,1710)
        edge=(.25*noise(t,520,2390)+.13*noise(t,1590,4600))*np.exp(-((u+.64)/.22)**2)
        y=(motor*(.55/r)**1.57+edge)*gate(t,.71,.61)*active
        add(fx,start,y,-19.8-.82*j,-.74*yaw)
        for dz in [8.3,-8.3]:
            when=first+(j*22-dz)/18
            if when>3.87:continue
            tap(fx,when,-20.4,.16,1.12,.36);tap(fx,when+.079,-24,.09,1.1,.32)
            vents(fx,when-.2,.49,-26,.14,211,988,.19,.257)
gold_line(4.023)
# Mechanical escapement, glass, stem and table.
for j in range(6):
    s=3.843+j*.2679;sign=(-1)**j
    tap(fx,s,-25-j*.7,.27*sign,.51,.743)
    tap(fx,s+.037,-29,.38*sign,.68,.36)
    ceramic(fx,s+.022,-38-.41*j,.15*sign,766+33*sign)
ceramic(fx,5.437,-30.9,-.32,1034)
for j,(s,f,g) in enumerate([(7.74,1175,-31.3),(7.831,1989,-36.5),(8.673,1566,-33),(9.21,987,-35)]):
    ceramic(fx,s,g,(-1)**j*.463,f)
for i in range(10):
    tap(fx,9.294+i*.0962,-34.6-.231*i,-.42+i*.084,.713,.524)
# The short first flight, with an individual pair of impulses for each folded wing.
def wing(s,pan,g,scale):
    t=clock(.208*scale);u=t/scale
    y=gate(t,.028*scale,.139*scale)*(.5*noise(t,193,646)+.39*noise(t,541,2660)+.14*noise(t,3610,7700))
    y*=.56+.24*np.cos(72*u)+.18*drift(t,54)
    add(fx,s,y,g,pan)
    vents(fx,s+.109*scale,.178*scale,g-2,pan+.051,467,2240,.054,.119)
    tap(fx,s+.046*scale,g-13,pan,.39,.5)
for i in range(8):
    wing(17.657+.303*i,.218-.067*i,-26.4-1.13*i,.942)
for i in range(17):
    wing(R.uniform(19.1,22.79),R.uniform(-.78,.78),R.uniform(-39,-32),R.uniform(.83,1.213))
# Rain with scattered reflections under the glazed market roof.
for sign in (-1,1):
    t=clock(4.731)
    y=(.52*noise(t,1133,5788)+.173*noise(t,6451,10900)+.31*noise(t,297,711))
    add(air,22.68,y*gate(t,.52,.66)*(.817+.137*drift(t,5.4)),-36.26,sign*.767)
for k in range(189):
    t=clock(R.uniform(.023,.061));w=R.uniform(780,3610)
    event=R.uniform(22.98,26.97)
    y=.44*np.cos(angle(w*(1.+.39*smooth(t/.03))))+.76*noise(t,w*.8,w*2.63)
    add(fx,event,y*np.exp(-t*104)*gate(t,.001,.019),R.uniform(-50,-33.1),R.uniform(-.914,.914))
ceramic(fx,24.937,-29.9,-.531,1411)
ceramic(fx,25.11,-34.2,-.47,1406)
fly(28.035,-1,-21.4,1.014)
# The gate winds up. Roll a deeper resonance into the dawn inside the ark.
for s,d,k,g in [(9.08,1.53,82,-30),(12.73,2.17,59,-31),(14.9,1.94,44,-29),
                (19.,2.33,68,-32),(28.93,2.1,66,-27.6),(33.1,2.27,81,-28.1),(35.,2.,46,-29)]:
    t=clock(d);z=smooth(t/d)
    q=angle(k*(.85+.487*z)+.078*drift(t,1.94))
    y=.83*np.sin(q)+.34*np.sin(q*2.036)+.14*np.sin(q*3.99)+.05*np.sin(q*8.07)
    add(fx,s,y*gate(t,.259*d,.311*d),g,.29*np.tanh(3*(z-.5)))
for s,k in [(1.86,1),(5.46,-1),(10.52,1),(13.04,-1),(15.,1),(21.42,-1),(29.,1),(31.,-1),(33.406,1),(35.,-1),(37.,1)]:
    t=clock(1.45);u=t-.861
    x=noise(t,76,228)*.53+noise(t,438,1590)*.22+noise(t,900,4086)*.081
    x*=gate(t,.61,.463)*np.exp(-abs(u)*3.79)
    add(fx,s-.86,x,(-19.94 if s in (10.52,31.,35.) else -24.73),k*.543*np.tanh(5*u))
for j in range(9):
    tap(fx,28.978+j*.116,-26.61-.734*j,.317-j*.061,1.38,.561)
# Under the solar disk, briefly take out some direct sound before the last suspended cadential chord.
for bus in [keys,strings,sub,metal,horns,voice]:
    bus*=(1-.192*np.exp(-np.square((T-36.79)/.16)))[:,None]
# Natural hall and steel terminal reflections.
hall=reverb(keys+horns*.81+strings*.48+voice*.89+metal*.76+fx*.28,5.7,1.21,
            [(48,.36),(87,.26),(173,.23),(291,.18),(426,.14),(682,.11)],5950)
close=reverb(keys*.62+horns*.83+strings*.54+voice*.29+metal*.74+fx*.49,1.9,3.5,
             [(24,.49),(43,.41),(72,.29),(123,.23),(173,.15)],7200)
mix=filt(keys+strings+horns+sub+voice+metal+fx+air+hall*.46+close*.26,26,17200)
slow=np.sqrt(np.maximum(0.,ndimage.uniform_filter1d(np.mean(mix**2,axis=1),nframes(.34))))
mix/=np.maximum(1.,slow[:,None]/.122)**.53
mix*=gate(T,.006,.70)[:,None]
mix=limiter(mix,-16.39)
mix[-1]=mix[0]=0.
# First Light. The old score retains its speed and original sample position after
# the downbeat at frame 144. Let only the reverberation of the new entry overlap it.
body=mix
FALL=64/24
BAY=108/24
HALO=122/24
CALL=144/24
R=np.random.default_rng(4501703)
L=8
N=FS*L
T=np.arange(N)/FS
sub,strings,horns,metal,keys,voice,fx,air=[track() for _ in range(8)]
for s,e,root,k,gain in [
(-.048,1.33333,'C2','C3 G3 B3 D4 E4',-29.3),
(1.33333,FALL,'A1','A2 E3 B3 C4 E4',-29.9),
(FALL,3.75,'D2','D3 A3 D4 E4 F#4',-28.5),
(3.75,BAY,'G1','B2 D3 G3 D4 B4',-31),
(BAY,HALO,'B1','B2 F#3 A3 E4 B4',-30.3),
(HALO,CALL,'B1','B2 F#3 A3 D#4 F#4',-28.7)]:
    duration=e-s
    bass(s,root,duration,gain+5.)
    for j,note in enumerate(k.split()):
        inst='vc' if j<3 else 'vl'
        play(s-.064+j*.013,note,duration+.028,gain+(1.3 if j<3 else -.32),(-.37,.36,.12,.47,-.57)[j],inst,.137,.291)
        play(s+.002-j*.01,note,duration-.024,gain-4.,(.27,-.55,.51,-.34,.62)[j],inst,.232,.319,(-7,5,-4,3,6)[j])
    key(s+.031,midi(root)+24,gain+.5,2.,.23)
    for i in range(round(duration*6)):
        lag=s+i/6.
        note=k.split()[[0,1,2,1,3,2,4,1][i%8]]
        play(lag,note,.129,gain-2.7+(1.4 if i%4==0 else 0),(-.37 if i%2 else .43),'vc' if midi(note)<60 else 'vl',.04,.076,-3)
for s,k,span,g,pan in [
    (0.,'G3',1.23,-20.65,.26),(1.30,'E3',.57,-23,.18),(1.976,'B3',.625,-22.8,.18),
    (FALL,'A3',.996,-21,.19),(3.747,'D4',.646,-22,.24),(BAY,'B3',1.278,-20.35,.14)]:
    horn(s,k,span,g,pan,True)
for s,k,span,g in [
    (-.076,'E4',1.224,-24.5),(1.258,'C5',.576,-26.),(1.918,'B4',.68,-25.3),
    (2.638,'A4',1.035,-25.1),(3.674,'B4',.65,-25.4),(4.443,'F#4',1.302,-23.5)]:
    play(s,k,span,g,-.32,'vl',.19,.3)
for s,k,d in [(-.046,'G3',2.538),(.137,'E4',2.13),(2.52,'F#4',1.155),(4.41,'B3',1.241),(4.46,'F#4',1.333)]:
    breath(s,k,d,-30.1,-.27 if midi(k)>61 else .24,.94)
for t0,n,g in [(0,'C2',-14.25),(.666,'G1',-22.8),(1.333,'A1',-20.5),(2.306,'E1',-24.),(FALL,'D2',-15.5),(3.346,'A1',-21.82),(3.75,'G1',-22.4),(4.251,'F#1',-23.),(BAY,'B1',-16.2),(HALO,'B1',-20.)]:
    drum(t0,n,g,g>-18.)
for s,n,pan,l in [(0.,'G4',-.32,-24),(.67,'D5',.13,-27.),(1.329,'E5',.22,-24.21),(2.04,'C5',-.17,-27.),
                  (FALL,'A4',-.32,-22.),(3.77,'B4',.18,-26.),(BAY,'F#4',-.34,-23.),(HALO,'B4',.137,-25.)]:
    key(s,n,l,2.45,pan)
steel(.007,'G5',-34.75,-.411,3.83)
steel(2.653,'D4',-32.18,.438,3.83)
steel(4.56,'B4',-35.1,.278,2.26)
phrase(1.102,.1247,'E4 G4 A4 B4 C5 E5 G5',-28.2)
phrase(3.94,.094,'D4 E4 G4 B4 D5 E5 F#5',-28.37)
key(CALL-.061,'B4',-29.5,1.,-.2,'hp',True)
# Here the sound sources are always attached to the architecture, never another flyby.
for j in (-1,1):
    vents(air,-.303+j*.052,6.246,-35.2,.74*j,101,1579,.21,1.45)
    vents(air,.72+j*.06,2.21,-31.2,.56*j,214,2721,1.63,.65)
    vents(air,2.66+j*.043,1.97,-30.35,.48*j,149,1897,.36,.89)
    vents(air,4.69+j*.024,1.693,-31.2,.62*j,179,451,.3,.963)
for mid,length,freq,level,side in [(1.588,1.46,217.,-31.,-.45),(FALL,1.79,123.,-24.3,.27),(3.292,1.117,214.,-28.,.782),(4.447,1.28,128.,-27.,-.077),(HALO,1.1,215.,-23.91,-.14),(5.962,.99,315.,-27.5,-.33)]:
    t=clock(length);v=t-length*.5
    a=(.48*noise(t,freq,freq*3.26)+.244*noise(t,freq*2.1,freq*16.44))
    a+=.557*np.sin(angle((freq*.585)*(1.-.172*np.tanh(v*9))))
    add(fx,mid-length*.5,a*np.exp(-(v/(length*.164))**2)*gate(t,.061,.23),level,side+.15*np.tanh(v*14.))
for a in range(5):
    tap(metal,2.808+.117*a,-31.22-.88*a,.421+.08*a,1.62,.212)
for a in range(2):
    tap(metal,4.965+.106*a,-28.07,.51-.87*a,2.4,.142)
for bus in [keys,strings,horns,sub,voice,metal]:
    bus*=(1.-.26*np.exp(-np.square((T-4.369)/.128)))[:,None]
# Two struck overtones answer the B / E interval of Pier 17. Catch the first transient.
key(.004,'C4',-22.17,2.495,-.24)
key(.017,'D5',-20.62,1.733,.26,'hp')
key(.668,'B4',-23.42,1.67,.173,'hp')
steel(-.016,'D5',-29.48,.29,2.68)
steel(1.36,'C5',-36.8,-.41,2.215)
for side in (-1.,1.):
    t=clock(2.45)
    cym=(.73*noise(t,2711,9444)+.32*noise(t,840,3777))*np.exp(-4.5*t)
    add(metal,.007*(side+1),cym*gate(t,.018,.49),-31.47,.65*side)
    vents(air,2.264+.05*side,1.26,-30.17,.85*side,73,642,.423,.821)
tap(sub,.004,-19.94,0.,1.643,.413)
horn(-.075,'C3',1.22,-25.61,-.21,False)
play(-.121,'G4',1.271,-28.12,.21,'vl',.161,.387)
hall=reverb(horns*.91+strings*.61+voice*.91+keys*.83+fx*.18+metal*.63,4.964,.965,[(76,.31),(103,.27),(169,.19),(287,.21),(486,.13),(711,.1)],5850)
close=reverb(keys*.59+horns*.66+strings*.57+metal*.73+fx*.53,1.719,3.73,[(32,.41),(57,.34),(92,.27),(143,.18)],6940)
direct=keys+strings+horns+sub+voice+metal+fx+air
lead=direct*(1.-smooth((T-5.874)/.193))[:,None]+hall*.527+close*.247
lead=filt(lead,26,17200)
lead*=gate(T,.004,.93)[:,None]
slow=np.sqrt(np.maximum(0.,ndimage.uniform_filter1d(np.mean(lead**2,axis=1),nframes(.34))))
lead/=np.maximum(1.,slow[:,None]/.122)**.53
lead=limiter(lead,-17.2,-1.85)
idx=nframes(CALL)
mix=np.concatenate([lead[:idx],body])
tail=(1.-smooth((T[idx:]-0.038)/1.048))[:,None]
mix[idx:N]+=lead[idx:]*tail
for repeat in range(2):
    ma=ndimage.maximum_filter1d(np.max(np.abs(mix[:N]),axis=1),nframes(.043))
    gain=ndimage.uniform_filter1d(np.maximum(1.,ma/db(-1.8)),nframes(.032))
    mix[:N]/=gain[:,None]
mix[0]=0.
assert np.array_equal(pcm(body[2*FS:]),pcm(mix[8*FS:]))
assert len(mix)==FS*46 and abs(mix).max()<.92

wavfile.write(args.out/'score.wav',FS,pcm(mix))
print('Wrote',args.out/'score.wav','46.000 s | peak %.2f dBFS'%log(abs(mix).max()))
