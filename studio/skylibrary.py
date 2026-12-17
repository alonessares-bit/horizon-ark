"""Atlas. Backlit stained glass, illuminated stacks and fluted bronze on the arrival court."""
from metal import *
def build():
    for i,(c,g) in enumerate([(0x5d98bc,1.15),(0x23475e,.83),(0x22384a,.71),(0xc17e45,.873),(0xb46139,.348),(0x4f99a7,.854),(0xffcc7a,.616)]):
        surface('petal'+str(i),c,.31,.25,'~',1.47,.017,.197,glow=g).cycles.emission_sampling='NONE'
    g=Geo('Rose of the sidereal library')
    B,C,T,M=g.box,g.cyl,g.tube,g.beam
    def pos(t,r,y=106.7):
        return r*sin(t),y,55.+r*cos(t)
    for r,w,m in [(31,.451,'carbon'),(30.41,.37,'lobby'),(29.17,.451,'oldgold'),(27,.74,'fret'),(24.73,.22,'or'),(18.731,.651,'brass'),(17.63,.218,'lobby'),(12.17,.232,'copper'),(10.85,.454,'brass'),(9.69,.113,'lobby'),(4.63,.653,'or'),(3.87,.291,'fret')]:
        g.rim(m,0,105.83,55,r,w,.861,124,'y',pi,-pi)
        if r<12.17:g.rim(m,0,106.21,55,r,w,.423,124,'y',pi,0)
    for i in range(60):
        t=tau*i/120-pi/2;u=tau*(i+1)/120-pi/2
        M('oldgold' if i%3 else 'or',pos(t,.3,106.22),pos(t,29.49,106.22),.207 if not i%6 else .357,.396)
        for k,(r,R) in enumerate([(.51,4),(4,9.74),(9.74,11.9),(11.9,18.2),(18.2,24.6),(24.6,27.),(27.,31.)]):
            c=([6,4,0,1,2,0,5] if i%6 in (2,3) else [3,2,0,5,1,2,2] if i%6 in (1,4) else [4,0,3,0,2,3,0])[k]
            g.sheet('petal'+str(c),[pos(t,r),pos(t,R),pos(u,R),pos(u,r)])
            if k in (1,3,4):
                T('fret',pos(t,(R+r)*.5,106.318),pos((t+u)*.5,R,106.318),.074,7)
                T('fret',pos(u,(R+r)*.5,106.31),pos((t+u)*.5,R,106.31),.074,7)
            if k==5:
                g.ball('lobby',*pos((t+u)*.5,25.892,105.97),.188,n=8,k=6)
        if not i%6:
            for j in range(2):
                a=t+(j+.5)*pi/20
                x,y,z=pos(a,21.38,105.931)
                g.tor('brass',x,y,z,2.736,.168,26,7,'y')
                g.tor('oldgold',x,y,z,2.39,.098,26,7,'y')
                C('goldline',x,y-.016,z,.322,.456,9,'y')
                for l in range(8):
                    th=l*pi/4
                    M('brass',(x,y,z),(x+2.43*sin(th),y,z+2.43*cos(th)),.092,.189)
    for m,r,d,w in [('oldgold',4.19,104.16,1.827),('jade',3.84,103.76,2.13),('goldline',3.31,103.59,2.19)]:
        C(m,0,d,55,r,w,64,'y')
    C('nave',0,102.63,55,3.047,1.531,64,'y')
    for i in range(16):
        t=i*tau/16
        M('aurum',pos(t,.45,101.69),pos(t,2.861 if i%2 else 3.51,101.69),.151,.493)
        g.ball('or',*pos(t,3.583,102.28),.185,n=8,k=5)
    g.ball('brass',0,101.41,55,.87,n=18,k=9)
    for z in (48.23,49.29,51.1,53.03,53.98):
        B('walnut',0,109.44,z,77,.891,.711)
        B('aurum',0,108.87,z+.137,77,.221,.118)
    # A brass fire door with the same panes as the reading tables.
    for s in (-1,1):
        for j in range(2):
            x=s*(1.296+2.54*j)
            B('walnut',x,102.039,4.462,2.432,.43,6.559)
            B('brass',x,101.804,5.033,2.034,.118,5.215)
            B('petal5',x,101.741,5.246,1.897,.087,4.451)
            for u in [-1,1]:B('brass',x+u*.637,101.649,5.415,.081,.093,4.369)
            for k in range(5):B('oldgold',x,101.685,3.331+.887*k,2.014,.104,.067)
            B('or',x+.461,101.516,3.132,.093,.143,1.87)
        for z in (7.947,8.217,11.431,11.677,13.074):
            B('aurum',0,101.745,z,12.683,.437,.131)
        x=6.31*s
        for i in range(4):C('aurum',x+s*.329*i,102,7.312,.122,14.638,12)
        for z in (2.893,8.41,13.62):C('lobby',x,101.292,z,.219,2.717,10)
        # Reveals of the deep stacks just beyond the central instrument.
        rr=random.Random(766+s)
        for i in range(33):
            x=s*(i*.721+.289)
            for k in range(8):
                z=2.932+6.473*k
                if i%2==0:B('walnut',x,115.331,z+1.727,.088,.605,4.335)
                for j in range(2):
                    B('plate',x,115.089,z+j*.591,.741,.447,.076)
                    for n in range(5):
                        h=rr.uniform(.193,.494)
                        B(rr.choice(['teal','red','merlot','oldgold','wood','hull','copper','iron','nave','fret']),x+n*.132-.282,115.11,z+j*.591+h*.5,.12,.311,h)
            if i in (2,13,22,25,31):
                for j in range(7):
                    z=4.91+j*6.41
                    C('oldgold',x,111.278,z,.195,3.314,8)
                    C('goldline',x,111.27,z,.271,1.466,9)
        for i in range(10):
            a=tau*i/10
            xx=s*12+1.91*sin(a);zz=32.66+1.91*cos(a)
            g.ball('or',xx,94.387,zz,.114,n=9,k=5)
        C('nave',12*s,94.398,32.66,1.734,.614,32,'y')
        C('aurum',12*s,94.034,32.66,1.396,.278,32,'y')
        g.ball('fret',12*s,93.799,32.66,1.073,n=28,k=14)
    g.finish()
    promenade()
def promenade():
    g=Geo('Cabinetmakers of the west gate')
    B,C,T,M=g.box,g.cyl,g.tube,g.beam
    for side in [-1,1]:
        X=17.73*side
        for j in range(-7,10):
            y=j*9.4
            for k in range(2):
                x=side*(9.816+.297*k)
                for z,r,h,m in [(1.6,.117,.42,'or'),(2.18,.138,.147,'fret'),(3.23,.209,.188,'brass'),(3.765,.208,.055,'oldgold'),(3.918,.196,.033,'oldgold'),(4.348,.214,.047,'brass'),(4.71,.205,.125,'fret'),(4.924,.162,.311,'oldgold')]:
                    C(m,x,y,z,r,h,16)
                for m in range(5):
                    t=tau*m/5
                    C('fret',x+.175*cos(t),y+.175*sin(t),3.923,.017,1.477,6)
                g.ball('or',x,y,5.19,.069,.069,.161,n=9,k=5)
            if j%2==0:
                for i in range(8):
                    t=tau*(i+.5)/8
                    r=1.327
                    for w in (.221,-.221):
                        u=t+w
                        M('oldgold',(X+r*cos(u),y+r*sin(u),10.21),(X+r*cos(t),y+r*sin(t),11.061),.081,.081)
                        M('brass',(X+r*cos(u),y+r*sin(u),14.96),(X+r*cos(t),y+r*sin(t),14.083),.08,.082)
                for z,r in [(16.87,1.72),(17.46,1.33),(18.15,.68)]:
                    C('fret',X,y,z,r,.127,8)
                g.ball('or',X,y,19.473,.213,.213,.364,n=12,k=9)
            else:
                for k in range(4):
                    g.tor('aurum',X,y,8.937,1.783,.043,48,7,(sin(tau*k/8),cos(tau*k/8),.0))
                for k in range(54):
                    t=tau*k/54
                    g.ball('lobby' if k%6 else 'way',X+1.892*sin(t),y+1.892*cos(t),8.94,.047,n=7,k=4)
            for k in (-1,1):
                x=side*15.898
                B('fret',x,y+.992*k,3.794,.27,.093,2.79)
                for t in range(6):
                    C('or',x-side*.174,y+.983*k,2.717+t*.435,.042,.211,8,'x')
        for j in range(12):
            y=-31+j*8.2
            for z,w,m in [(.034,.172,'aurum'),(.063,.062,'brass')]:
                g.rim(m,side*6.31,y,z,.778,w,.013,42)
                B(m,side*6.31,y,z,.151,1.493,.034,pi/4)
                B(m,side*6.31,y,z,.151,1.493,.034,-pi/4)
    g.finish()
