"""Concourse escapement. A seven-wheel spur train in metres with a common module.
This is a visual model of the meshing surfaces, not a timekeeping simulator.
"""
from dataclasses import dataclass
from math import pi,tau,atan2,cos,sin,radians,hypot,tan,acos
M=.026
A=radians(20)
@dataclass
class Pinion:
    x:float
    z:float
    count:int
    start:float
    omega:float
    steel:bool
    @property
    def R(self):return M*self.count/2
    @property
    def period(self):return tau/self.count
    def rad(self,f):return self.start+self.omega*f/24
    def drive(self,count,degs,steel=False):
        t=radians(degs)
        step=tau/count
        r=M*count/2
        d=self.R+r
        phase=((t-self.start)/self.period)
        offset=(t+pi-(.5-phase)*step)%step
        return Pinion(self.x+sin(t)*d,self.z+cos(t)*d,count,offset,-self.omega*self.count/count,steel)
    def profile(self):
        root=self.R-1.26*M
        base=self.R*cos(A)
        tip=self.R+.957*M
        v=self.period*.241+tan(A)-A
        flank=[]
        for i in range(12):
            r=max(root,base)+(tip-max(root,base))*(.012+.988*i/11)**1.34
            t=acos(min(1.,base/r))
            flank.append((v-(tan(t)-t),r))
        edges=[(self.period*.5,root),(flank[0][0]+self.period*.0035,root)]
        return [(-a,r)for a,r in edges+flank]+list(reversed(flank))+[edges[-1]]
def train():
    A=Pinion(-.767,-.351,54,radians(.6),radians(-5.79),False)
    B=A.drive(42,105,True)
    C=B.drive(28,-13.8,True)
    D=C.drive(40,83)
    E=A.drive(23,-2.6)
    F=C.drive(22,-4.73)
    G=F.drive(25,-49,True)
    return [A,B,C,D,E,F,G]
def audit():
    import numpy as np
    gears=train()
    tests=[]
    for j,g in enumerate(gears):
        assert hypot(g.x,g.z)+g.R+M<1.695
        for i,h in enumerate(gears[:j]):
            d=hypot(g.x-h.x,g.z-h.z)
            if d>g.R+h.R+M*2:continue
            assert abs(d-g.R-h.R)<1e-6,(i,j,d-g.R-h.R)
            def clearance(a,b):
                mid=atan2(b.x-a.x,b.z-a.z)
                # Sweep a full tooth pitch. Sample each polygon face between the actual vertices.
                t,r=np.asarray(a.profile()).T
                t=np.r_[t,a.period*.5];r=np.r_[r,r[0]]
                dt=np.linspace(0,1,24,endpoint=False)[None,:]
                x0,z0=r*np.sin(t),r*np.cos(t)
                def sample(x):return (x[:-1,None]+dt*np.diff(x)[:,None]).ravel()
                t=np.arctan2(sample(x0),sample(z0));r=np.hypot(sample(x0),sample(z0))
                span=round(.64/a.period)+2
                theta=t[None,:]+np.arange(-span,span+1)[:,None]*a.period
                path,r=theta.ravel(),np.broadcast_to(r,theta.shape).ravel()
                off=round((mid-a.start)/a.period)*a.period
                u,v=np.asarray(b.profile()).T
                u=np.r_[u,b.period*.5];v=np.r_[v,v[0]]
                gap=1.
                for frame in np.linspace(0,a.period/abs(a.omega)*24,181):
                    t=path+a.rad(frame)+off
                    dx=a.x-b.x+r*np.sin(t);dz=a.z-b.z+r*np.cos(t)
                    radial=np.hypot(dx,dz)
                    bearing=(np.arctan2(dx,dz)-b.rad(frame)+b.period*.5)%b.period-b.period*.5
                    gap=min(gap,float(np.min(radial-np.interp(bearing,u,v))))
                return gap
            checks=round(1e3*min(clearance(g,h),clearance(h,g)),4)
            tests.append(dict(pair=[i,j],distance_m=d,min_sampled_radial_gap_mm=checks))
            assert checks>0,(i,j,checks)
    assert len(tests)==6
    return dict(method='181 phases per pitch, 24 samples per flank segment, both directions. Radial gap for teeth only.',module_m=M,count=[w.count for w in gears],joints=tests)
if __name__=='__main__':
    import json
    print(json.dumps(audit(),indent=2))
