"""Dress the rim with stacked habitable setbacks, radial streets and the tidal citadel."""
from metal import *
def palette():
    if 'quay' in mats:return
    surface('quay',0x273641,.33,0,'~',.061,.148,.183,Coat_Weight=.62)
    surface('sand',0xbaa683,.462,0,'old_sandstone_02',.024,.124,.165)
    surface('copper',0xaa7645,.37,1,'~',.16,.143,.177)
    surface('carbon',0x333c41,.324,0,'~',.139,.165,.148)
    surface('hull',0x827f72,.458,0,'concrete_wall_007',.071,.228,.226)
    surface('celadon',0x496669,.409,0,'rusty_metal_02',.08,.154,.185)
    surface('titanium',0x838486,.39,1,'rusty_metal_02',.09,.19,.21)
    surface('fen',0x1d333d,.183,1,'~',.21,.092,.103,Coat_Weight=.73,Coat_Roughness=.142)
    surface('low',0xffb764,.28,0,glow=.55).cycles.emission_sampling='NONE'
    surface('glaze',0x8cabbc,.36,1,'~',.37,.12,.19,Coat_Weight=.43,Coat_Roughness=.098)
    # A continuous metallic ocean beyond the streets.
    surface('bay',0x18404d,.162,.12,'~',(.42,1.41,.8),.38,.081,IOR=1.334,Coat_Weight=.61,Coat_Roughness=.116,Coat_IOR=1.334)
def tower(seed,h=180,w=35,d=31,fine=1):
    rr=random.Random(seed)
    g=Geo('Arcology • '+str(seed));B=g.box;T=g.tube
    pat=rr.choice(['sand','hull','celadon','quay','carbon','hull'])
    casing=rr.choice(['titanium','sand','copper','celadon','hull'])
    ridge=rr.choice(['carbon','hull','copper'])
    flume=rr.choice(['oldgold','copper','plate','titanium'])
    # Vertical bay subdivisions and projecting fins.
    N=rr.randint(2,5)
    H=h
    start=-210
    for i in range(N):
        end=h*(1-.47*(N-i-1)/(N-1)) if i else h*.54
        w0=w*(1.-.58*i/(N-1));d0=d*(1.-.63*i/(N-1));z=(start+end)*.5
        th=end-start
        B(pat,0,0,z,w0,d0,th)
        B('carbon',0,0,end-.28,w0+.78,d0+.81,1.16)
        B(flume,0,0,end+.19,w0+1.28,d0+1.37,.29)
        for k in range(4):
            a=k*pi/2;c=cos(a);s=sin(a);r=.5*(w0 if k%2 else d0);length=d0 if k%2 else w0
            def F(m,u,y,z,w,D,H):
                B(m,c*u-s*y,s*u+c*y,z,w,D,H,a)
            n=max(3,int(length*.209))
            width=length/n
            F('fen',0,r+.02,z,length*.973,.21,th*.984)
            F('black',0,r+.35,end-2.83,length*.96,.47,1.22)
            F('oldgold',0,r+.61,end-2.12,length*.93,.16,.29)
            if k%2==0 and rr.random()>.47:F('frost',0,r+.63,end-2.43,length*.894,.12,.166)
            for j in range(n+1):
                u=(j-n*.5)*width
                pil=pat if j%4 else casing
                dep=.57+rr.random()*.82
                F(pil,u,r+.15,z,width*(.14 if j%4 else .29),dep,th*.98)
                if j%4==0:
                    F(ridge,u,r+.16+dep*.5,z,width*.069,.217,th*.978)
                    if i>0:F('goldline',u,r+.29+dep*.5,end-th*.211,.096,.132,th*.34)
                if j%2==0 and fine:
                    F('copper',u,r+.36,end-1.21,width*.55,1.73,2.63)
            levels=round(th/4.22)
            for leg in range(1,levels):
                y=start+th*leg/levels
                if y<-119 and fine==0:continue
                if fine or leg%3==0:F('carbon' if leg%4 else casing,0,r+.193,y,length,.36 if leg%4 else 1.11,.52 if leg%4 else 1.17)
                if leg%8==0:F(flume,0,r+.78,y+.57,length,.18,.25)
                if rr.random()<.18:continue
                for row in range(rr.randint(0,min(n,4))):
                    u=(rr.randrange(n)-n*.5+.5)*width
                    lit=rr.choices(['low','ivory','mist','frost','goldline'],[4,2,1,3,1])[0]
                    F(lit,u,r+.148,y+1.833,width*rr.uniform(.32,.71),.027,rr.uniform(.87,2.163))
                    if fine:F('carbon',u,r+.182,y+1.83,.163,.107,2.21)
        start=end
    for j in range(14):
        X=rr.uniform(-.184,.184)*w;Y=rr.uniform(-.165,.165)*d;Z=rr.uniform(2.41,11.1)
        B(rr.choice(['hull','iron','plate']),X,Y,h+Z*.5,w*rr.uniform(.04,.147),d*rr.uniform(.045,.149),Z)
    r=w*.123
    if seed%3:
        g.cyl('titanium',0,0,h+6.89,r,18,14,'z',r*.61)
        g.cyl('copper',0,0,h+18.1,r*.79,8.12,18,'z',r*.26)
        for z1 in [10,14,15.5]:g.cyl('goldline',0,0,h+z1,r*.854,.48,14)
        g.cyl('oldgold',0,0,h+32.5,r*.168,23,12,'z',.081)
        g.ball('signal',0,0,h+44,.358,n=8,k=5)
    return g.finish()
def downtown(level=1):
    palette()
    rr=random.Random(12848)
    towers=[]
    for j in range(16):
        full=level and j<7
        ob=tower(11487+j,rr.uniform(132,255),rr.uniform(31,54),rr.uniform(26,47),full)
        towers.append(ob)
    usage=[False]*len(towers)
    def place(i,x,y,z,r,S,V):
        ob=towers[i] if not usage[i] else copy(towers[i])
        usage[i]=True;ob.location=(x,y,z);ob.rotation_euler.z=r
        ob.scale=(S,S,V)
    for j,(x,y,k,S,Q) in enumerate([(-47,35,2,1,1),(-70,115,1,1.4,1.56),(-43,178,5,.75,.81),(49,189,4,.61,.59),(75,250,6,.82,1.32),(-86,230,3,.96,.73),(47,-14,4,1.1,.81),(98,-42,5,1.48,1.43),(-130,-85,2,2.1,.68),(-173,101,0,1.06,.74)]):
        place(k,x,y,-74,0,S,Q)
    for j in range(610):
        x=rr.uniform(-2510,3190);y=rr.uniform(-2250,3220)
        radius=hypot(x-2194,y+166)
        if radius<2360 or abs(x)<85 or (x>-190 and x<176 and y<275 and y>-210) or abs(y-76)<122:continue
        a=rr.randrange(7,16);S=rr.uniform(1.31,3.42)
        # Break the horizon with increasingly massive silhouettes, keep downstage clear.
        V=(.62+rr.random()**2*2.43)*(.54 if y<490 and y>-470 else 1.04)
        place(a,x,y,-98,rr.choice([.271,.014,.021,-.48]),S,V)
    for j in range(32):
        a=tau*j/32
        x=2194+cos(a)*rr.uniform(2240,2360);y=-166+sin(a)*rr.uniform(2250,2340)
        if abs(y-76)<200 or x<360:continue
        place(rr.randrange(7,16),x,y,-42,a,rr.uniform(3.81,5.13),rr.uniform(2.5,5.2))
    for j,v in enumerate(usage):
        if not v:towers[j].hide_render=True
    g=Geo('Dock water');g.box('bay',0,0,-118,14200,14800,1);g.finish()
def deflector(x,y,h=410,r=61,name='Lighthouse • strut'):
    g=Geo(name)
    g.cyl('quay',x,y,(h-169)/2,r*.71,h+169,40,'z',r*.53)
    for i in range(32):
        a=tau*i/32;s=sin(a);c=cos(a);R=r*(.717 if i%4==0 else .663)
        height=h*(.9 if i%4 else .948)
        g.box('sand' if i%4 else 'celadon',x+c*R,y+s*R,(height-169)/2,r*.23,r*.12,height+169,a)
        if i%2==0:
            g.box('goldline' if i%8==0 else 'copper',x+c*(R+r*.122),y+s*(R+r*.122),height*.55,.49,r*.024,height*.837,a)
    for j in range(-3,11):
        p=j*.087*h
        for k,w,h2,m in [(0,.836,4.4,'titanium'),(3,.821,1.57,'oldgold'),(4.31,.81,.613,'low')]:
            g.cyl(m,x,y,p+k,r*w,h2,48)
    for u,d,height,m,R in [(.944,.81,.132,'copper',1.32),(1.031,1.27,.045,'carbon',1.26),(1.062,1.09,.042,'glaze',1.09),(1.099,1.19,.031,'copper',.821),(1.155,.75,.121,'celadon',.255),(1.267,.211,.137,'plate',.029)]:
        g.cyl(m,x,y,h*u,r*d,h*height,72,'z',R*r)
    for u,R in [(.998,1.3),(1.01,1.31),(1.02,1.302),(1.053,1.28),(1.09,1.132)]:
        g.tor('frost' if u!=1.01 else 'warm',x,y,h*u,R*r,.791,80,6)
    g.cyl('nickel',x,y,h*1.429,.643,h*.2)
    g.ball('signal',x,y,h*1.53,1.36)
    return g.finish()
def land(sector=1,hero=False):
    downtown()
    deflector(485,-455,457,62)
    deflector(240,397,378,42)
    deflector(-160,519,410,56)
    deflector(287,852,760,71)
    g=Geo('Substructure')
    g.box('quay',0,134,-66,23,298,131.32);g.box('obsidian',0,172,-.288,21,221,.557)
    g.finish()
    import goldline
    goldline.viaduct();goldline.train(hero)
    inlet();boulevard()
cams={'01':(1,66,1.7,-3,180,37,22),'02':(-22,61,6,-4,76,10.89,24),'03':(12,2,4,250,127,105,26),'04':(-37,68,8.56,-7,76,10,43),'05':(51,-222,97,138,200,69,23)}
def build(a,air):
    land(hero=True);concierge();tender();air((0,240,130),(2015,2220,923),a.density)
def inlet():
    # Landings for the Gold Line, covering the spans where the railway meets the old harbour.
    g=Geo('Aqueduct station')
    B=g.box;M=g.beam
    for x in [-250,254]:
        B('hull',x,76,-58,102,45,130)
        B('carbon',x,76,6,106,50,3)
        for y in [-1,1]:
            B('celadon',x,76+18*y,12,102,8,36)
            B('carbon',x,76+21.2*y,31,111,6.73,3.74)
            B('copper',x,76+22*y,28,111,6.86,.78)
            for i in range(-8,9):
                X=x+6*i
                B('glaze',X,76+22.02*y,15.31,4.56,1.33,18.53)
                B('sand',X+3,76+23.28*y,-47,1.54,6.17,151)
                B('copper',X+3,76+26.44*y,7,.656,.26,39)
        for i in range(-6,7):
            for j in range(13):
                def p(t):return (x+i*8,76+20*cos(t),30+13.68*sin(t))
                M('titanium',p(pi*j/13),p(pi*(j+1)/13),.96,.8,axis=(1,0,0))
                if i<6:M('fen',V(p(pi*j/13))+V((4,0,0)),V(p(pi*(j+1)/13))+V((4,0,0)),.316,8,axis=(1,0,0))
        for i in [-1,1]:
            B('sand',x+51*i,76,22,12,36,7)
            B('carbon',x+51*i,76,18.75,13,35,1.42)
            B('goldline',x+51*i,76,17.89,13.5,29,.31)
    # Horizontal layers on a canal wall give the city a waterline.
    for side in [-1,1]:
        X=-166 if side==-1 else 431
        B('quay',X,201,-81,127,947,108)
        for j in range(59):
            y=-259+j*16
            B('hull',X-side*63,y,-72,5.8,1.83,99)
            B('carbon',X-side*66,y,-81,1.27,2.53,114)
            for z in [-28,-37,-74]:
                B('titanium',X-side*64,y,z,7.65,16,2.57)
                B('low',X-side*68,y,z+.25,1.18,12,.4)
    g.finish()
    # Service decks and a double-height line of windows beneath the playable quay.
    g=Geo('Old Quay • waterline')
    for side in [-1,1]:
        x=11*side
        for z in [-1.8,-5,-12,-31,-46,-78,-95]:
            g.box('iron',x,133,z,3.94,294,1.62)
            g.box('oldgold',x,133,z+.78,4.06,294,.154)
        for i in range(37):
            y=i*8-10
            g.box('hull',x+side*.431,y,-60,2.78,1.95,118)
            g.box('sand',x+side*1.13,y,-14,2.331,2.45,25.6)
            for z in [-8.5,-18,-23,-38,-50,-54,-64]:
                g.box('fen',x+side*.63,y+4,z,1.24,6.17,3.63)
                if (i*31+z*5)%11<4:g.box('frost',x+side*1.29,y+4,z,.18,5.4,1.7)
                for j in range(4):g.box('carbon',x+side*1.48,y+1.5+j*1.6,z,.23,.147,3.64)
    g.finish()
def boulevard():
    g=Geo('Old Meridian • bay houses');B=g.box;M=g.beam;C=g.cyl
    rr=random.Random(237)
    for side in [-1,1]:
        for j in range(12):
            y=94+j*16
            if side>0 and j in [2,3]:continue
            if j in [5,8]:continue
            x=side*17
            h=rr.uniform(24,54)
            m=rr.choice(['hull','sand','celadon','carbon'])
            B(m,x,y,h*.5-60,13.62,15.96,h+120)
            for z in [h-1,13.63,10.31]:
                B('carbon',x,y,z,15.33,16.257,1.14)
                B('copper',x,y,z+.573,15.83,16.57,.294)
            B('black',side*10.25,y,6.8,.5,15.93,12)
            for f in [0,1]:
                for i in range(-3,4):
                    Y=y+2.155*i
                    B(rr.choice(['low','iron','fen','frost']),side*9.961,Y,2.74+4.66*f,.24,2.08,3.818)
                    for k in [-1,1]:
                        B('jade',side*9.711,Y+k*.972,2.62+4.66*f,.393,.153,5.01)
                    B('copper',side*9.763,Y,3.79+4.66*f,.41,2.03,.092)
                    B('brass',side*9.711,Y,1.78+4.66*f,.314,.041,3.082)
            B('plate',side*8.706,y,5.03,3.74,15.91,.427)
            B('oldgold',side*6.84,y,4.825,.17,15.911,.176)
            B('frost',side*6.83,y,4.691,.14,15.37,.112)
            for i in [-1,1]:
                X=side*7.13;Y=y+i*6.55
                C('jade',X,Y,2.43,.226,4.87)
                for z in [.13,.53,3.84,4.45]:C('brass',X,Y,z,.294,.143)
                M('iron',(X,Y,3.31),(side*8.78,Y,5),.178)
                C('oldgold',X,Y+1.21,4.26,.043,1.17,8)
                g.ball('lamp',X,Y+1.21,3.51,.296,.296,.445)
            for i in [-1,1]:
                for k in range(7):
                    X=x+(k-3)*1.718
                    B('fen',X,y+i*8,(h+13.5)*.5,1.45,.24,h-14.6)
                    B('sand',X+.7,y+i*8.16,(h+13.5)*.5,.148,.162,h-14.4)
                for z in np.arange(14,h-1,3.82):
                    B(m,x,y+i*8.13,z,14,.42,.69)
            for i in range(8):
                dy=y+1.95*(i-3.5)
                B('fen',side*10.065,dy,(h+13.5)*.5,.61,1.76,h-14.4)
                B('plate',side*9.68,dy+.88,(h+13.5)*.5,.31,.138,h-14.4)
                for z in np.arange(15,h-1,3.81):
                    if rr.random()>.82:B('ivory',side*9.73,dy,z,.092,1.52,1.51)
                    B(m,side*9.7,dy,z-.96,.29,2.01,.47)
            for u in range(7):
                dx=x+rr.uniform(-5,5);dy=y+rr.uniform(-6,6)
                B('titanium',dx,dy,h,rr.uniform(.7,3.2),1.84,rr.uniform(1.33,8.09))
                C('copper',dx,dy,h+2,.173,7.82)
            B('iron',side*8.41,y+3.3,8.89,3.21,.42,3.51)
            B('oldgold',side*8.41,y+3.04,8.91,3.16,.08,3.49)
            B('teal' if j%2 else 'merlot',side*8.41,y+2.974,8.91,2.964,.083,3.284)
            t='0'+str(1+(8*j+side*5)%9)
            text(t,'ivory',(side*8.41,y+2.87,9.23),1.772,face='GARA.TTF')
            text('M E R I D I A N','frost',(side*8.41,y+2.84,8.177),.285,face='GARA.TTF')
        for i in range(25):
            x=side*6.171;y=84+i*8
            C('iron',x,y,2.2,.107,4.415)
            C('plate',x,y,.69,.204,1.391)
            C('oldgold',x,y,4.61,.186,.555)
            g.ball('lamp',x,y,5.13,.32,.32,.487)
    for y,z in [(117,18),(176,29),(229,22)]:
        B('carbon',0,y,z,25.84,5.25,.781);B('carbon',0,y,z+4.55,25.84,5.25,.621)
        B('oldgold',0,y,z-.39,25.83,5.35,.28);B('goldline',0,y-2.71,z-.28,22,.12,.103)
        B('fen',0,y,z+2,25,4.89,4.21)
        for i in range(-9,10):
            B('plate',i*1.21,y-2.52,z+2,.137,.215,4.52)
            B('brass',i*1.21,y-2.67,z+2,.063,.092,4.71)
        for s in [-1,1]:
            M('iron',(s*9,y,z-4),(s*5,y,z),.68,4.98)
    g.finish()
    g=Geo('Street • paving')
    for i in range(-5,5):
        for j in range(90):
            g.box('floor'+str(rr.randrange(5)),(i+.5)*1.896,62.11+(j+.5)*2.371,-.04,1.886,2.36,.077)
    for i in [-1,1]:
        for x,w,m in [(2.15,.227,'iron'),(2.18,.112,'nickel'),(4.637,.118,'brass'),(4.936,.053,'oldgold')]:
            g.box(m,i*x,168,.004,w,211,.014)
    g.finish(bevel=.008)
def concierge():
    g=Geo('Pension Caspia • oriels');B=g.box;M=g.beam;C=g.cyl;T=g.tube
    rr=random.Random(7328)
    for side in [-1,1]:
        x=17*side
        B('dark',x,85.35,5.95,13.72,1.31,12.04)
        for k in range(-2,3):
            u=x+2.61*k
            for z in [3.26,7.82,12.11,16.89,20.7]:
                if z<13.2:
                    B('sand',u,84.82,z,2.46,.36,3.92)
                    B(rr.choice(['fen','low','fen','frost','black']),u,84.62,z,1.94,.16,3.45)
                    for c in [-1,1]:
                        B('iron',u+c*.955,84.514,z,.076,.14,3.49)
                        B('oldgold',u+c*1.254,84.458,z,.103,.23,4.02)
                    for h in [-1.73,1.112,1.72]:
                        B('iron',u,84.504,z+h,1.936,.14,.082)
                    B('iron',u,84.484,z,.079,.13,3.43)
                    B('plate',u,84.5,z-1.82,2.43,.52,.187)
                    if k%3:
                        for j in range(rr.randint(3,10)):B('clay',u,84.438,z+1.65-.123*j,1.819,.044,.104,0,0,.72)
                if k%2==0:
                    Z=z-1.613
                    B('carbon',u,84.01,Z,2.527,1.596,.174)
                    B('brass',u,83.142,Z,2.53,.178,.104)
                    for i in range(12):
                        H=u-1.168+i*.211
                        B('iron',H,83.23,Z+.56,.034,.036,1.092)
                        g.rim('oldgold',H,83.21,Z+.79,.095,.022,.023,14,'y')
                    for a in [-1,1]:
                        M('iron',(u+a*1.166,84.77,Z-1.14),(u+a*1.166,83.33,Z-.09),.082)
                        B('iron',u+a*1.166,83.945,Z+1.083,.045,1.469,.073)
                    B('oldgold',u,83.23,Z+1.11,2.457,.09,.077)
        for i in range(3):
            X=x+side*(6.438+.248*i)
            C('oldgold' if i==0 else 'iron',X,84.02,10.36,.081 if i else .129,21.3,10)
            for j in range(12):C('nickel',X,84.02,j*1.65+.87,.115 if i else .164,.138,10)
        for z in [5.312,9.794,13.936]:
            B('teal',x,84.13,z,13.91,1.41,.292)
            B('oldgold',x,83.39,z+.14,14.2,.174,.13)
        for i in [-1,1]:
            C('steel',x+3*side+.34*i,82.91,11.49,.038,20.866,10)
        for h in range(58):C('steel',x+3*side,82.91,1.2+h*.358,.025,.7,8,'x')
        X=x+side*4.64
        for j in [5,9,13,17,21]:B('iron',X,83.7,j,.23,4.48,.23)
        B('brass',X,81.6,13,1.894,.607,17.15)
        B('red',X,81.252,13,1.731,.116,16.98)
        for i,l in enumerate('CASPIA' if side<0 else 'TELIOS'):
            text(l,'goldline',(X,81.18,18.463-i*2.064),1.761,face='GARA.TTF',depth=.011)
        for s in [-1,1]:
            for i in range(43):g.ball('warm',X+s*.869,81.15,5+.38*i,.046,n=6,k=4)
        for i in range(3):
            y=81.38+.53*i
            for j in range(32):
                def cable(k):return ((k-16)*.96,y,17+.91*i+2.82*((k-16)/16)**2)
                T('iron',cable(j),cable(j+1),.023,6)
    g.finish()
    g=Geo('Down line • works')
    for x in [20,48,76,104,132]:
        for z in [9.72,10.18]:
            g.cyl('titanium',x,79.1,z,.142,27.98,10,'x')
            for i in range(-6,7):g.cyl('oldgold',x+2*i,79.1,z,.179,.125,10,'x')
    g.finish()
def tender():
    train=bpy.data.objects['Gold Line • global']
    g=Geo('Cast trim and cab number')
    B=g.box
    for s in (-1,1):
        y=s*.787
        for i in (-1,1):
            B('brass',-11.043,y+i*.689,11.508,.045,.038,1.44)
            B('brass',-11.043,y,11.508+i*.707,.045,1.406,.043)
        B('goldline',-11.038,y,12.098,.021,1.255,.029)
        B('red',-10.925,s*1.015,9.749,.046,1.476,.107)
        B('oldgold',-10.962,s*1.015,9.817,.053,1.463,.024)
        for i in range(19):g.cyl('nickel',-10.879,s*1.701,9.799+i*.146,.022,.061,10,'x')
        for r,x,m in [(.275,-10.994,'brass'),(.206,-11.028,'gold'),(.162,-11.029,'steel')]:
            g.tor(m,x,s*1.254,10.206,r,.021,48,7,'x')
        g.cyl('brass',-10.941,s*1.497,10.657,.091,.195,26,'x')
        g.cyl('signal',-11.052,s*1.497,10.657,.056,.054,20,'x')
        B('nickel',-10.908,s*1.612,11.446,.075,.046,1.227)
        for z in [10.843,12.034]:B('brass',-10.882,s*1.612,z,.159,.063,.063)
    from caspia import far_span
    far_span()
    bpy.context.scene.render.motion_blur_shutter=.318
    g.finish(bevel=.006).parent=train
    area('Route light',(-11.417,.212,12.866),(-17,.1,8.43),175,0xffda9b,.56,spot=.81).parent=train
    area('Reflected rail',(-21,-5,13),(-11,0,11.85),1608,0xffc595,4,1.54).parent=train
