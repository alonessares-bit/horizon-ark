"""A continent cut through by a round harbour. Geometry in metres."""
from metal import *
from basilica import X,Y,pointg,polar,array,palette
from wards import lights
W=8464.
L=2276.
N=108
def ringwall(overhead=True):
    palette();lights()
    surface('pale',0x607787,.456,.54,'concrete_wall_007',.0026,2.471,.165)
    surface('diabase',0x212e38,.446,.31,'old_sandstone_02',.011,2.317,.26)
    surface('eddy',0x3d5567,.29,.54,'rusty_metal_02',.0032,3.416,.16)
    surface('sodium',0xff9f41,.535,0,glow=6.23).cycles.emission_sampling='NONE'
    surface('river',0x8cc8ee,.211,.4,glow=2.34).cycles.emission_sampling='NONE'
    g=Geo('Pure cut • sea wall')
    g.rim('diabase',X,Y,L/2-121,W+249,386,L+227,540)
    for r,w,z,h,m in [(0,99,L-56,104,'eddy'),(-5,116,L-7,21,'titanium'),(-11,94,L-93,6,'lobby'),(-49,261,8,91,'eddy'),(-83,436,-112,173,'diabase')]:
        g.rim(m,X,Y,z,W+r,w,h,540)
    g.finish()
    variants=[]
    for k in range(6):
        g=Geo('Interstellar dam • '+str(k))
        arc=tau/N;rr=random.Random(991+k)
        def f(m,t,r,z,w,d,h):g.box(m,*polar(W+r,t,z),d,w,h,t)
        for i in range(10):
            t=arc*(i+.5)/10
            v=rr.choice(['pale','span','eddy','basalt','quay','diabase','titanium','carbon'])
            r=rr.uniform(-31,26)
            f(v,t,r,L*.473,51.38,71.08,L-80.32)
            f('fret' if i%3==0 else 'carbon',t+arc*.046,r-42,L*.443,6.48,17.3,L-219.3)
            mask=rr.randrange(8)
            if rr.random()>.56:f('or' if i%2==0 else 'river',t+arc*.046,r-51.4,L*.577,3.61,2.76,L*rr.uniform(.381,.765))
            for j in range(15):
                z=102+135*j+rr.uniform(-3,3)
                if rr.random()>.5:
                    f('basalt' if rr.random()>.21 else 'eddy',t,r-35,z,36.73,3.314,rr.uniform(28.2,121))
                if j%4==mask%4:
                    f('fret',t,r-43,z-62,50,9.6,6.)
                    if i%3==0:f('lobby',t,r-49,z-65,27,4,3.41)
                if rr.random()>.91:
                    f('pale',t,r-66,z,43,66,32.6)
                    f('lobby',t,r-101,z-8.1,29,1.7,3.46)
            for u in range(4):
                z=rr.uniform(9.4,52)
                f('urban',t+(u-1)*arc*.024,-12+rr.uniform(-9,19),L+z*.43,10.213,29,z)
        for m,r,w,d,z,h in [('span',-79,56,80,1090,2369),('pale',-103,33,78,1251,2021),('black',-131,29,41,1540,1362),('oldgold',-154,18,4,1461,1431),('diabase',-145,82,112,154,551)]:
            f(m,0,r,z,w,d,h)
        for i in range(17):
            z=i*121+155
            f('eddy',0,-139,z,39,39,26)
            if i%5==0:f('lobby',0,-162,z,16,7,5.31)
        if k==1:
            for s in (-1,1):
                for m,t,w in [('sodium',.024,11.42),('way',.041,6.41),('sodium',.061,3.11)]:
                    f(m,s*t*arc,-126,L*.486,w,4.51,L*.93)
            f('or',0,-144,2110,19,72,256)
            f('pale',0,-163,2260,46,62,96)
            f('river',0,-201,2248,19.61,16.1,9)
        variants.append(g.finish())
    array(variants,N)
    # Cables that span the city. Leave clear paths for service vehicles.
    g=Geo('Tethers')
    for j in [1,6,15,21,28,35,40,51,60,69,75,82,90,95,102]:
        t=tau*j/N
        x,y,z=pointg(W-225,t,L+24)
        for s in [-1,1]:
            x1,y1,z1=pointg(W-213,t+s*.0061,L-21)
            g.tube('plate',(x1,y1,z1),(x1*.738,y1*.738,10600) if overhead else (x,y,z+411),2.746,6)
            for i in range(4):
                ij=(121+i*96)/(10600-z1 if overhead else 456)
                g.cyl('way',x1*(1-.262*ij) if overhead else lerp(x1,x,ij),y1*(1-.262*ij) if overhead else lerp(y1,y,ij),z1+121+i*96,3.41,11.4,8)
        g.box('basalt',x,y,z,161,181,318,t)
        g.box('fret',x,y,z+157,193,217,27,t)
        g.box('or',x,y,z+142,207,223,8.3,t)
        g.cyl('titanium',x,y,z+213,46,91,12,'z',31)
        g.cyl('pale',x,y,z+365,24,264,12,'z',2.)
        g.ball('signal',x,y,z+499,4.29,n=9,k=6)
    g.finish()
def pinnacles():
    g=Geo('Heliostat • terraced solar farms')
    C=g.cyl;B=g.box;M=g.beam
    B('basalt',0,0,593,119,102,1392)
    for h,w,d,m in [(355,203,72,'aqua'),(389,193,21,'or'),(980,177,215,'pale'),(1136,213,61,'span'),(1139,222,11,'or'),(1256,94,146,'basalt'),(1338,66,28,'way')]:
        B(m,0,0,h,w,w*.85,d)
    for s in [-1,1]:
        for t in [-1,1]:
            B('pale',56*s,55*t,576,29,31,1421)
            B('or',56*s,72*t,616,6.1,2.39,1211)
            B('basalt',75*s,46*t,1256,17,31,420)
            B('fret',77*s,47*t,1481,9.66,9.66,169)
        for j in range(6):
            B('aqua',0,52*s,951+j*38,167+11*j,59,6)
            B('or',0,83*s,954+j*38,161+11*j,2,3.61)
        for j in [-1,1]:
            g.tube('fret',(78*s,47*j,1412),(181*s,47*j,814),8.21,8)
            g.tube('titanium',(181*s,47*j,814),(55*s,41*j,461),11.821,8)
    for i in range(22):
        C('aqua',0,0,695+i*16,159-i*3.337,5.4,32)
    C('fret',0,0,1412,47,241,18,'z',2.3)
    ob=g.finish()
    for i,a in enumerate([.028,.182,.96,1.19,1.42,1.83,2.469,3.349,3.96,4.293,5.182,5.73]):
        p=ob if not i else copy(ob)
        p.location=pointg(3065+280*sin(i*7.05),a,-32)
        p.rotation_euler.z=a;p.scale=(1.12,1.12,.68+.39*(1+sin(12.127*i)))
