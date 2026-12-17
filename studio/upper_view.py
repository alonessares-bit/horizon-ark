"""Render the high station view. Run using spheres.py or supply the folder containing the two layers."""
from pathlib import Path
from skyline import Sky,plate,layers,write
from sight import vista
import sys
def develop(out):
    sky=Sky('meridian360.comp')
    fg=plate(out/'observatory-near.exr')
    raw=layers(out/'observatory-below.exr')
    assert fg.shape==raw.shape and fg.shape[1]==2*fg.shape[0]
    final=fg.shape[1]>4096
    c=sky.composite(raw,vista(.303,-2.787,2.161,0.,0.,14.),exp=-.334,amount=-.09,taps=7 if final else 3,walkSteps=481 if final else 240,sun=(.827,-.626,.094),height0=2510.,fg=fg)
    write(out/'observatory.png',c)
    print('Spherical capture',c.shape)
if __name__=='__main__':develop(Path(sys.argv[1]))
