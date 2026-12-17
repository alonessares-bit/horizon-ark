"""The balcony opens on the whole city, then the lens drops to the rim. Times are frames at 24."""
from sequence import Clip
from sight import vista
from math import sin,cos,pi
from math import tan
def aim(x,y,z,az,pitch,mm,roll=0,ev=0):
    return (x,y,z,x+30000*cos(az),y+30000*sin(az),z+30000*tan(pitch),mm,0,0,roll,ev)
class Sweep(Clip):
    def pose(self,t):
        x,y,z,az,v,m,r,ev=self.start
        a,b,c,az2,v2,m2,r2,ev2=self.end
        w=.93*t*t*(3.-2.*t)+.07*t
        s=t+self.speed*(t*t-t)
        p=sin(t*pi)
        u=self.curve
        return aim(x+(a-x)*s+u[0]*p,y+(b-y)*s+u[1]*p,z+(c-z)*s+u[2]*p,az+(az2-az)*w+u[3]*p,v+(v2-v)*w+u[4]*p,m+(m2-m)*t,r+(r2-r)*w,ev+(ev2-ev)*t)
class Push(Clip):
    def pose(self,t):
        # The slowest point is the instant the clip starts. Let the instrument define the height.
        a=.298*t+.34*t*t+.362*t*t*t
        b=.262*t+.738*t*t
        x=.303+.263*t+.128*sin(t*pi)
        y=-2.787+3.736*a
        z=2.161+.051*sin(t*pi)-.19*b
        return vista(x,y,z,.020-.106*b,-.061-.184*b,13.948+3.618*b,-.28+.92*b,.024*b)
def opening():
    p=Push('V01','overlook',64,(),(),'The first observatory • from the eyepieces to the whole harbour',181)
    p.start=p.pose(0);p.end=p.pose(1)
    # Follow the curvature at the west lock. Accelerate along the wall, turn into the sun.
    q=Sweep('V02','dive',44,(-5108,1125,2447,-1.693,-.327,20.37,5.71,.061),
          (-4436,-1167,844,-.413,-.015,18.83,-4.36,.088),
          'West lock • a plunge past the inhabited astrolabe',201,.415,(-216,76,-13,-.172,-.142))
    r=Clip('V03','underway',36,(-940,-256,235,2040,211,1018,19.5,0,0,2.5,.04),
          (-17,-208,222,1992,57,1034,20.2,0,0,.37,.095),
          'Through the high arcade • the ark rises beyond the cupola',201,.327,(-34,-28,-27))
    return [p,q,r]
