"""The return track is the far side of the same skyway as the lift."""
from metal import *
def arc(base):
    g=Geo('Far meridian, illuminated access tracks')
    # A very broad vertical segment, softened by depth and far behind the leading edge of the moon.
    rr=random.Random(391711)
    for i in range(40):
        b=i/39
        x=rr.uniform(-1621,1322)
        y=2593*(b-.5)
        w=rr.uniform(42,326);d=rr.uniform(61,211)
        m=rr.choice(['titanium','blueglass','toll','pressure','toll','urban'])
        g.box(m,x,y,33800,w,d,67200)
        if i%8==1:
            g.box('relay',x-w*.49,y,34800,w*.171,d*.397,67000)
        for k in range(120):
            z=rr.uniform(3194,59110)
            g.box(rr.choice(['relay','filament','signalwhite','toll']),x-w*.57,y,z,w*.17,d*.661,rr.uniform(7,46))
    for i,x in enumerate((-1,1)):
        for j,m in enumerate(('pressure','relay','toll','graycity')):
            g.box(m,-1086,x*(1430+j*97),32801,[186,76,324,231][j],88,64577)
    for j in range(62):
        z=j*980+2456
        g.box('rim',-1251,0,z,610,2868,42)
        if not j%12:
            g.box('titanium',-1358,0,z,749,3646,198)
            g.box('relay',-1887,0,z,311,3456,24)
    ob=g.finish()
    ob.location=base
    ob.rotation_euler=(.078,.027,.024)
    return ob
def tracks(near=False):
    # Punctuate the continuous tidal avenues with raised stations and rail lights.
    from basilica import X,Y,pointg
    from breakwater import W,L
    rr=random.Random(6901)
    g=Geo('City constellation')
    for i in range(1440):
        t=tau*i/1440
        a=i%120
        for r,z in ((W+127,L+41),(W-547,189),(2560,146)):
            beam=rr.uniform(11.,34.)
            facing=rr.choice(['lumen','rim','rush','toll','sodium','lobby'])
            if near and r==2560 and abs(t-pi)<.386:continue
            g.box(facing,*pointg(r,t,z),beam,beam*.32,10,t)
            if a in (5,6,7,38,39,40,70,71,72,100,101,102):
                g.box('blueglass',*pointg(r,t,z+18),beam*1.63,beam*.61,50,t)
        if a in range(7,104) and i%3:
            r=rr.uniform(4591,7371)
            z=rr.uniform(61,171)
            g.box('lumen',*pointg(r,t,z/2),36,57,z,t)
            if not i%5:g.box('filament',*pointg(r,t,z+4),9,22,6,t)
    g.finish()
    # Low orbital tram lines run through the twelve operating districts.
    for j in range(3):
        r,z,speed=[(W-567,212,101.),(W+70,L+61,-141.),(4311,155,90.)][j]
        g=Geo('Crown lights • '+str(j))
        for h in range(29):
            a=tau*h/29+rr.uniform(-.023,.024)
            for i in range(7):
                t=a+i*30/r
                g.box('urban',*pointg(r,t,z),16,28,15,t)
                g.box('helium' if h%4 else 'signalwhite',*pointg(r,t,z+11),6,19,4,t)
        ob=g.finish((X,Y,0))
        ob.driver_add('rotation_euler',2).driver.expression='(frame-180)*'+str(speed/24/r)
