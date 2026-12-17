"""The water gate. The scissor viaduct opens into the municipal star library."""
from metal import *
from basilica import palette
from atmosphere import heavens
from wards import lights
from fittings import railing
def arch(g,m,x,y,z,R,width,depth,n=72):
    g.rim(m,x,y,z,R,width,depth,n,'y',pi,-pi)
    for s in [-1,1]:g.box(m,x+s*R,y,z/2,width,depth,z+.04)
def gate():
    g=Geo('The floating stacks • tide gate');B=g.box;T=g.tube;C=g.cyl;M=g.beam
    # Wall pierced by a vault facing south. Uninterrupted concave coffers on the soffit.
    for i in range(72):
        a=pi*i/72;b=pi*(i+1)/72
        for y in [74,86]:
            g.sheet('nacre',[(37*cos(a),y,41+37*sin(a)),(37*cos(b),y,41+37*sin(b)),(37*cos(b),y,114),(37*cos(a),y,114)])
            M('fret',(37*cos(a),y-.15,41+37*sin(a)),(37*cos(a),y-.15,114),.576)
        for j in range(6):
            y=63+3.4*j
            def loc(t,r,d):return r*cos(t),y+d,41+r*sin(t)
            M('walnut',loc(a,22.1,0),loc(b,22.1,0),.721,3.39)
            M('aurum',loc(a,21.61,-1.565),loc(b,21.61,-1.565),.341,.143)
            T('oldgold',loc(a,21.69,-1.692),loc(a,21.69,1.681),.145,7)
            if (i%4==0 and j%2==0):g.ball('way',*loc(a,21.36,.0),.283,n=7,k=5)
    # Deep fluted surround. Only hairline inlay is luminous.
    for y,r,w,d,m in [(77,32.,17,23,'hull'),(77,25.18,4.96,27,'aqua'),(72,36.186,2.41,14,'pale'),(69,32.9,1.63,9,'plate'),(68,31.74,1.34,8,'fret'),(66,28.946,3.181,14,'nacre'),(63,27.192,.44,3,'aurum'),(64,25.793,1.341,12,'span'),(62,25.112,.31,10,'brass'),(61,24.78,.28,8.81,'or'),(61,24.03,.92,8.346,'oldgold'),(63,23.136,.97,8.171,'carbon'),(63,22.48,.283,9.111,'lobby'),(64,22.13,.626,8.811,'gold'),(78,21.493,.267,1.51,'or'),(88,21.411,1.29,1.671,'fret'),(91,20.931,.41,1.931,'way')]:
        arch(g,m,0,y,41,r,w,d,92)
    for i in range(97):
        a=pi*i/96;c=cos(a);s=sin(a)
        M('or' if i%4==0 else 'oldgold',(c*29.18,58.73,s*29.18+41),(c*(39.36 if i%4==0 else 35.51),64.176,s*(39.36 if i%4==0 else 35.51)+41),1.061 if i%4==0 else .596)
        g.tor('brass',28.54*c,58.327,41+28.54*s,.321,.111,16,6,'y')
        g.ball('oldgold' if i%4 else 'way',28.54*c,58.26,41+28.54*s,.183,n=8,k=5)
        B('oldgold',26.11*c,57.69,41+26.11*s,.87,.93,.18,0,-a)
        if i%4==0:
            C('fret',31.06*c,61.31,41+31.06*s,.811,1.51,14,'y')
            C('or',31.06*c,60.51,41+31.06*s,.44,.417,12,'y')
    for side in [-1,1]:
        X=side*61
        B('pale',X,86,121,49,46,295)
        B('span',X,56,81,45,16,187)
        B('urban',X,45,84,37,16,221)
        for k in range(12):
            x=X+(k-5.5)*3.68
            B('nacre',x,39.32,57,1.94,12,153)
            B('oldgold',x,33.259,61,.813,1.316,141)
            B('fret',x,36,146,1.41,13,56+22*cos(k*.57))
            B('aurum',x,29.431,152,.561,.541,48+22*cos(k*.57))
        for i in range(6):
            z=i*19.49+13
            B('titanium',X,39.317,z,45,12.46,3.14)
            B('oldgold',X,32.612,z+.827,46,1.65,.88)
            B('or',X,32.08,z+.29,44,.41,.16)
        for j in range(4):
            x=side*(33.14+4.2*j);y=55-5.12*j
            B('quay',x,y,42,6.82,8.78,102)
            for z,h,w,m in [(1,2,7.92,'granite'),(5.5,6.51,7.23,'nacre'),(9,1.37,7.7,'fret'),(9.67,.31,7.99,'brass'),(62,5.53,7.362,'hull'),(64.71,2.4,7.83,'fret'),(66.47,.28,8.19,'or'),(71.41,7.6,7.32,'nacre'),(89,5.17,7.2,'aqua')]:B(m,x,y,z,w,w+3.81,h)
            for k in range(7):
                xx=x+side*(k-3)*.851
                C('nacre',xx,y-4.53,35.12,.468,50.118,12)
                C('aurum',xx,y-4.969,35.158,.108,49.69,8)
            B('black',x,y-5.54,35.49,3.02,1.591,24.178)
            for t in [-1,0,1]:
                C('shadeGate',x+t*.721,y-6.256,35.57,.314,22.617,10)
            for z in [23.76,24.52,46.69,47.53]:B('brass',x,y-6.051,z,3.471,1.22,.38)
            C('nave',x,y,102,3.962,27.41,20,'z',1.116)
            C('aurum',x,y,122,1.21,21.71,12,'z',.14)
        for j in range(19):
            t=(j-9)*.122;z0=side*21.8
            for h in [0,6.23,12.48,18.68,24.91,31.14,37.37]:
                B('fret' if j%4 else 'aurum',z0,64.293+t*6,h+3.05,.282,.441,6.16)
        for j in range(6):
            X=side*65
            B('oldgold',X,44+j*3,126,8,1.391,42)
        for i in range(25):
            X=side*(i+37)
            h=(136-abs(i-12)*3.14)
            B('or',X,31.89,h,.393,.426,57)
    B('pale',0,80,98,81,23,37)
    B('basalt',0,85,214,78,12,211)
    for i in range(-6,7):
        x=i*5.931
        B('carbon',x,69,157,4.98,9.92,141)
        B('nacre',x,62,213,2.986,12.1,258-21.4*abs(i))
        B('plate',x,55.846,187,1.97,3.51,206-12.51*abs(i))
        B('or',x,54.036,187,.71,.339,185-12.51*abs(i))
    for m,r,w in [('fret',7.741,1.04),('aurum',6.611,.416),('oldgold',5.45,.517),('or',3.69,.163),('brass',1.531,.444)]:
        g.rim(m,0,56.712,81,r,w,2.115,72,'y')
    for i in range(24):
        a=i*tau/24
        B('brass',4*sin(a),55,81+4*cos(a),.222,.673,12.96 if i%4==0 else 7.291,0,a)
    g.ball('nave',0,55.191,81,3.014,n=27,k=18)
    # Inner reading room silhouettes seen through the vault.
    B('span',0,132,46,132,21,153)
    for j in range(-16,17):
        x=j*2.32
        B('mist' if j%4 else 'low',x,120,29,2.01,1.024,55)
        B('brass',x,119,28,.287,3.431,53)
    for i in range(8):
        B('walnut',0,118,6.51*i+1,88,7,1.681)
        B('gold',0,114,6.51*i+2,87,.751,.414)
        B('oldgold',0,114,6.51*i+2.66,87,.237,.152)
    for j in range(-4,5):C('walnut',j*8,110,31,.827,69,20)
    B('jade',0,103,7.41,11,1.08,13.13)
    for h in [1.6,12.3,14.41]:B('brass',0,102.1,h,13.41,1.019,.51)
    g.finish()
    text('A T L A S','ivory',(0,102.04,9.71),2.113,depth=.043)
def causeway():
    g=Geo('Causeway • stone compass')
    B=g.box;T=g.tube;C=g.cyl;M=g.beam
    B('granite',0,21,-6.13,49,225,11.931)
    for i in range(-9,9):
        for j in range(-26,40):
            B('floor'+str(rng.randrange(5)),(i+.5)*2.4,j*2.87,-.117,2.384,2.84,.221)
    for r,w,m in [(3,.84,'obsidian'),(5,.194,'fret'),(5.4,.042,'brass'),(6,.147,'or'),(7,.083,'brass'),(7.44,.51,'obsidian'),(7.69,.059,'brass'),(9.763,.309,'dark')]:g.rim(m,0,56,.012,r,w,.016,120)
    for s in [-1,1]:
        for m,x,w in [('obsidian',4.94,.774),('brass',4.531,.059),('copper',5.328,.06),('fret',8.113,.211),('or',8.393,.04)]:
            B(m,x*s,18,.004,w,205,.02)
        B('dark',s*14,18,.051,6.51,219,.132)
        B('quay',s*21.39,12,.44,1.817,177,.942)
        B('copper',s*21.39,12,.891,2.164,178,.113)
        B('lobby',s*20.414,12,.735,.192,177,.083)
        for j in range(-7,10):
            y=j*9.4
            B('obsidian',17.73*s,y,2.897,3.17,3.186,5.91)
            for z,w,h,m in [(.264,4.063,.521,'granite'),(1.23,3.3,1.38,'nacre'),(2.117,3.37,.265,'brass'),(5.49,3.53,.512,'fret'),(5.69,3.79,.081,'or'),(6.16,4.164,.51,'dark')]:B(m,17.73*s,y,z,w,w,h)
            X=s*17.73
            if j%2==0:
                C('span',X,y,11.31,1.32,10.41,8)
                C('fret',X,y,7.62,1.93,2.41,8)
                C('shadeGate',X,y,12.37,1.421,7.44,8)
                for h in [8.91,9.51,15.57,16.15,16.71]:C('brass',X,y,h,1.662,.173,8)
                for i in range(8):
                    t=tau*i/8
                    C('oldgold',X+1.463*cos(t),y+1.463*sin(t),12.41,.151,8.48,8)
                C('aurum',X,y,17.341,1.634,1.78,8,'z',.641)
                C('oldgold',X,y,18.36,.374,1.91,8)
            else:
                C('aurum',X,y,7.19,1.431,1.32,13)
                g.ball('nave',X,y,8.937,1.823,n=25,k=18)
                for a in [(1,0,.793),(0,0,1)]:g.tor('brass',X,y,8.91,1.911,.114,40,7,a)
            for k in range(2):
                x=s*(9.816+.297*k)
                C('quay',x,y,1.897,.092,3.85,14)
                C('fret',x,y,.621,.228,1.298,18)
                C('brass',x,y,3.37,.152,.313,13)
                C('goldline',x,y,3.927,.177,1.42,18)
                C('brass',x,y,4.637,.211,.172,16)
    ob=g.finish(bevel=.021)
    for x in [-10.52,10.52]:railing(x,-49,0,140,True,1.27,True)
def build(a,air):
    palette();lights()
    surface('pale',0xb6b6a6,.44,0,'concrete_wall_007',.116,.083,.19)
    surface('shadeGate',0xffbc66,.39,glow=1.46)
    heavens(a,.91,1.16,.5)
    gate();causeway();drapery();carving();iris()
    import skylibrary
    skylibrary.build()
    air((0,52,83),(427,631,248),a.density,0xebf5ff,.43)
    for x in [-13,13]:
        area('Atrium key',(x,110,23),(x,59,9),15811,0xffc08a,21,19)
        area('Relief',(x*2.23,23,23),(x,64,51),8390,0xffdba2,14,24)
cams={'01':(0,-17,3,0,67,28,23),'02':(2,-4,1.6,0,64,26,22),'03':(1,19,4.1,0,67,30,19),'04':(-5.4,-27,5.3,4,71,34,19),'05':(4,6,2.1,9,71,53,19),'06':(1,43,3.1,4,66,36,17)}
def drapery():
    g=Geo('Windlass')
    for i in [-1,1]:
        g.tube('fret',(i*39,27,68.24),(i*15.17,27,68.24),.553,9)
        g.ball('gold',i*15.17,27,68.24,1.114,n=14)
        g.tube('brass',(i*21.77,27,68.24),(i*42.6,34,89.71),.29,8)
        g.tube('aurum',(i*21.02,27,68.24),(i*46.1,33,124.389),.143,7)
        for j in range(7):g.tor('gold',i*(16.826+2.472*j),27,68.24,.686,.113,11,7,'x')
    g.finish()
    surface('crimson',0x75192b,.647,0,'~',2.761,.037,.17,Sheen_Weight=.43)
    for s in [-1,1]:
        def build(t):
            g=Geo('Wind pennant')
            def p(u,v):
                a=1/(1+math.exp(7-10*v))
                f=2.431*sin(u*10-v*2.18+t*1.31+s)+.841*sin(32.42*u-3.4*v-.62*t)+.64*sin(22.19*u+.49*t-v)
                return (s*(16.771+14.671*u)+v**1.54*(5.29+1.221*sin(t+v*4)),27+.836*sin(u*35.4)+v**.78*f+4.73*v**1.4,67.931-v*(42+4.41*(1-abs(2*u-1)))+a*(.614*cos(u*24+t+v*5)+.53*sin(u*11-v+3*t)))
            for i in range(64):
                u=i/64;b=(i+1)/64
                for j in range(70):
                    v=j/70;w=(j+1)/70
                    g.sheet('crimson' if i not in (1,3,60,62) and j not in [2,67] else 'oldgold',[p(u,v),p(b,v),p(b,w),p(u,w)])
            def q(u,v):return V(p(u,v))-V((0,.116,0))
            for r,tube in [(.33,.058),(.29,.112),(.217,.04),(.111,.051)]:
                def c(j):return q(.5+r*sin(tau*j/64),.39+r*.328*cos(tau*j/64))
                for j in range(64):g.tube('or',c(j),c(j+1),tube,6)
            for i in range(24):g.tube('or',q(.5,.17+i/45),q(.5,.17+(i+1)/45),.124,6)
            for j in range(16):
                a=tau*j/16
                g.tube('brass',q(.5+.229*sin(a),.39+.079*cos(a)),q(.5+.31*sin(a),.39+.101*cos(a)),.093)
            for u in [.13,.29,.55,.73,.92]:
                g.tube('oldgold',q(u,1),q(u,1.046),.063,6)
                g.tube('or',q(u,1.046),q(u,1.08),.188,8,.39)
            return g
        g=build(0);ob=g.finish()
        ob.shape_key_add(name='Wind at slack tide')
        for k in range(1,6):
            h=build(k*.827)
            m=ob.shape_key_add(name='Wind '+str(k))
            m.data.foreach_set('co',np.asarray(h.v,dtype=np.float32).ravel())
            for j in [-1,0,1]:
                m.value=float(j==0);m.keyframe_insert(data_path='value',frame=160+16*(k+j))
def carving():
    g=Geo('Perforated stone • frontage filigree')
    B=g.box;C=g.cyl;T=g.tube;M=g.beam
    for s in [-1,1]:
        x=s*17.73
        for j in range(-7,10):
            y=j*9.4
            for u in range(10):
                for v in [-1,1]:
                    X=x+1.617*v
                    B('plate',X,y+(u-4.5)*.273,3.842,.18,.131,2.813)
                    B('copper',x+(u-4.5)*.273,y-1.614,3.842,.132,.18,2.813)
            if j%2==0:
                for h in [9.11,10.13,10.341,14.96,15.171,15.76]:
                    g.rim('fret',x,y,h,1.482,.116,.111,8)
                for i in range(8):
                    t=tau*i/8
                    T('or',(x+1.674*cos(t),y+1.674*sin(t),8.38),(x+1.674*cos(t),y+1.674*sin(t),9.631),.086)
                    T('or',(x+1.708*cos(t),y+1.708*sin(t),15.63),(x+1.708*cos(t),y+1.708*sin(t),17.11),.087)
            else:
                for i in range(10):
                    t=tau*i/10
                    g.tor('fret',x,y,8.937,1.828,.013,32,5,(sin(t),cos(t),.32))
        for i in range(24):
            x=s*(22+i*.397)
            B('iron',x,58.03,14.021,.294,.51,29)
            B('fret',x,57.79,15,.111,.141,28.)
        for j in range(7):
            z=j*5.81+.67
            x=s*25.418
            B('fret',x,57.411,z,7.22,.762,.581)
            B('aurum',x,57.141,z+.291,7.462,.914,.177)
            g.rim('brass',x,57.156,z+2.97,1.774,.334,.367,36,'y')
            C('nave2',x,57.321,z+2.97,1.572,.518,30,'y')
            for i in range(8):
                a=i*tau/8
                M('or',(x+.611*cos(a),57,z+2.97+.611*sin(a)),(x+1.5*cos(a),57,z+2.97+1.5*sin(a)),.119)
    g.finish()
def iris():
    from atmosphere import bounce
    bounce((-.53,-.292,.9),0x569bff,1.164,1.)
    g=Geo('The first constellation')
    B=g.box;C=g.cyl;T=g.tube
    for i in range(3):
        z=19+i*6.49
        for j in range(-21,22):
            B('oldgold',j*1.947,113,z-.246,.103,.191,2.08)
        B('titanium',0,113,z+.673,84,.326,.326)
        B('goldline',0,113,z+.269,84,.057,.142)
    for r,w,m in [(11.362,.765,'brass'),(10.616,.298,'lobby'),(9.47,.546,'oldgold'),(9,.119,'or'),(7.41,.161,'brass'),(5.29,.441,'fret'),(4.815,.08,'way')]:
        g.rim(m,0,95,32.66,r,w,.861,88,'y')
    C('teal',0,95.,32.66,4.678,.218,72,'y')
    for j in range(32):
        a=tau*j/32
        B('aurum',6.614*cos(a),94.27,32.66+6.614*sin(a),8.516 if j%4==0 else 5.817,.518,.223,0,-a)
        g.ball('goldline' if j%4==0 else 'oldgold',10.748*cos(a),94.166,32.66+10.748*sin(a),.396,n=8,k=6)
    for i in [-1,1]:
        T('fret',(7.982*i,95.37,40.674),(9.183*i,89.967,78),.207)
        T('oldgold',(13*i,94.81,32.66),(34.113*i,94,32.65),.311)
        C('brass',i*12,95,32.66,2.41,.861,20,'y')
    text('M','ivory',(0,94.513,32.66),6,face='GARA.TTF',depth=.17)
    g.finish()
    g=Geo('Cast shadow of the adjoining arcade')
    for i in range(-4,5):B=g.box;B('quay',104,21*i-67,27.2,17,12,69)
    ob=g.finish();ob.visible_camera=False;ob.visible_glossy=False
    area('Atrium interior dust',(0,99,25),(0,48,43),32176,0x98c8ff,44,18)
