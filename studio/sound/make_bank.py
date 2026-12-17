"""Rebuild the single-note archive from local upstream checkouts, or use --fetch."""
import argparse, hashlib, io, json, warnings
from urllib.parse import quote
from urllib.request import urlopen
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy import signal

root=Path(__file__).resolve().parent
cli=argparse.ArgumentParser(description=__doc__)
group=cli.add_mutually_exclusive_group(required=True)
group.add_argument('--local',type=Path,help='Parent folder of VCSL and VSCO-2-CE checkouts.')
group.add_argument('--fetch',action='store_true',help='Download the 35 pinned upstream WAVs into memory.')
cli.add_argument('--out',type=Path,default=root/'notes.npz')
args=cli.parse_args()
records=json.loads((root/'source-map.json').read_text(encoding='utf8'))
if args.out.exists():raise FileExistsError(args.out)
bank={}
for name,rec in records.items():
    lib=rec['repository'].rsplit('/',1)[1]
    if lib not in ['VSCO-2-CE','VCSL']:raise ValueError(lib)
    if args.fetch:
        url='https://raw.githubusercontent.com/sgossner/'+lib+'/'+rec['commit']+'/'+quote(rec['path'])
        with urlopen(url,timeout=90) as f:
            data=f.read()
    else:
        data=(args.local/lib/rec['path']).read_bytes()
    if hashlib.sha256(data).hexdigest()!=rec['sha256']:raise RuntimeError('Wrong upstream sample '+name)
    with warnings.catch_warnings():
        warnings.simplefilter('ignore',wavfile.WavFileWarning)
        fs,x=wavfile.read(io.BytesIO(data))
    if fs!=44100 or x.ndim!=2 or x.shape[1]!=2:raise ValueError('Expected stereo, 44100 Hz')
    m=int(name.removeprefix('pno') if name.startswith('pno') else name[2:])
    x=x.astype(float)/-float(np.iinfo(x.dtype).min)
    cutoff=min(145.,.53*440*2**((m-69)/12))
    x=signal.sosfilt(signal.butter(2,cutoff,fs=fs,btype='highpass',output='sos'),x,axis=0)
    x=x[rec['cutIn']:rec['cutIn']+rec['frames']]
    x=np.rint(x*30720/np.max(np.abs(x))).astype('<i2')
    if hashlib.sha256(x.tobytes()).hexdigest()!=rec['pcm16le_sha256']:
        raise RuntimeError('Derived PCM mismatch '+name+'; check version and source')
    bank[name]=x
    print('Verified:',name)
with args.out.open('xb') as f:
    np.savez_compressed(f,**bank)
