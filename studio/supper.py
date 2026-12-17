"""The Ebb. Half a metre of set, built at the scale of the last rim on a glass."""
from metal import *
from vintage import cellar,cru,relief,fine_plate
def recipes():
    if 'crystal' in mats:return
    cellar()
    surface('crystal',0xfffaf6,.032,0,Transmission_Weight=1.,IOR=1.48)
    surface('ruby',0x79151e,.168,0,Transmission_Weight=.43,IOR=1.33,Coat_Weight=.66,Coat_Roughness=.058)
    surface('amber',0xe58a27,.096,0,Transmission_Weight=.67,IOR=1.33)
    surface('greenbottle',0x123028,.123,.035,'~',12,.001,.066,Coat_Weight=.74,Coat_Roughness=.086)
    surface('bottle',0x61240f,.18,.01,'~',17,.001,.081,Coat_Weight=.61,Coat_Roughness=.093)
    surface('satin',0x1b514b,.56,0,'~',390,.00044,.144,Sheen_Weight=.53,Sheen_Roughness=.44)
    surface('tissue',0xeee1c9,.61,0,'~',740,.00058,.121,Sheen_Weight=.33)
    surface('book',0x731f15,.49,0,'~',106,.002,.18,Coat_Weight=.18)
    surface('paper',0xdbc69d,.67,0,'~',383,.0006,.113)
    surface('cherry',0x5c1c0f,.216,0,'lacquered_cherry_wood',(1.65,1.12,6.3),.0014,.102,Coat_Weight=.61,Coat_Roughness=.152)
    surface('shade',0xefbd77,.66,glow=2.58)
    surface('bloomleaf',0x324627,.378,0,'~',35,.0012,.092,Sheen_Weight=.18)
    surface('dusty',0xb38551,.435,0,'~',71,.0004,.18)
    for j,col in enumerate([0x851323,0xc23632,0xeab0a2,0xffe2c4,0x781626,0xb72621,0xe87653]):
        m=surface('petal'+str(j),col,.47,0,'~',130,.0002,.124,Sheen_Weight=.23)
        n=m.node_tree;o=n.nodes.get('Material Output')
        t=node(n,'BsdfTranslucent',220,-200);t.inputs[0].default_value=rgba(col)
        q=node(n,'MixShader',481,67);q.inputs[0].default_value=.23
        link(n,t,q,0,2);link(n,n.nodes.get('Principled BSDF'),q,0,1);link(n,q,o)
def lamp(g,x,y,z,n=64):
    p=x,y,z
    g.lathe('brass',p,[(.089,.0001),(.094,.004),(.094,.01),(.089,.015),(.071,.016),(.064,.022),(.045,.023),(.021,.028),(.016,.048),(.013,.052),(.011,.081),(.009,.315),(.019,.336),(.022,.357),(.041,.37),(.039,.389)],n)
    g.lathe('jade',p,[(.067,.016),(.065,.02),(.048,.027),(.042,.028),(.041,.017)],n)
    for h,r in [(.013,.09),(.032,.022),(.051,.016),(.092,.012),(.304,.011),(.318,.012),(.349,.024),(.387,.039)]:g.tor('gold',x,y,z+h,r,.0024,n,5)
    g.ball('lamp',x,y,z+.409,.038,.038,.055,n=16)
    # Hand pleats and two distinct stitched borders.
    for i in range(96):
        def f(j,h):
            a=tau*j/96;r=.142-(h-.325)*.352+.0054*(j%2)
            return x+r*cos(a),y+r*sin(a),z+h
        for za,zb,m in [(.325,.328,'gold'),(.328,.469,'shade'),(.469,.473,'gold')]:
            g.sheet(m,[f(i,za),f(i+1,za),f(i+1,zb),f(i,zb)])
        if i%12==0:g.tube('brass',f(i,.46),(x,y,z+.485),.0016,5)
    for h,r in [(.323,.145),(.33,.143),(.467,.095),(.473,.094)]:g.tor('gold',x,y,z+h,r,.0018,n,6)
    g.cyl('brass',x,y,z+.489,.008,.037,16)
    g.ball('gold',x,y,z+.511,.011,n=14)
def bottle(g,x,y,z,r=.04,h=.303,style=0,n=34,hero=False):
    def L(m,P):g.lathe(m,(x,y,z),[(r*a,h*b)for a,b in P],n,cap=True)
    L(['greenbottle','bottle','jade','crystal'][style%4],[(.76,0),(.951,.009),(1,.031),(1,.58),(.998,.603),(.968,.649),(.892,.676),(.514,.743),(.408,.768),(.362,.803),(.334,.925),(.396,.948),(.407,.969),(.351,.986)])
    L('gold' if style%2 else 'book',[(.389,.791),(.362,.94),(.419,.945),(.411,.994),(.308,1)])
    L('paper' if style%3!=2 else 'ivory',[(1.005,.149),(1.005,.499)])
    L('oldgold',[(1.006,.129),(1.006,.146)])
    for u in [.19,.203,.246,.413,.457]:g.tor('dusty',x,y,z+h*u,r*1.006,r*.009,n,4)
    if hero:cru(g,x,y,z,r,h,n)
    for u in range(2 if hero else 3):
        a=u*tau/3+.23
        g.tube('red',(x+r*cos(a),y+r*sin(a),z+.333*h),(x+1.017*r*cos(a),y+1.017*r*sin(a),z+.333*h),.295*r,14)
def glass(g,x,y,z,red=True,n=64):
    p=x,y,z
    g.lathe('crystal',p,[(.037,0),(.038,.0006),(.038,.0017),(.034,.0027),(.016,.0032),(.006,.0053),(.0035,.0087),(.0031,.079),(.0035,.091),(.0049,.097),(.014,.102),(.025,.108),(.034,.114),(.041,.124),(.043,.135),(.0425,.144),(.041,.155),(.036,.177),(.031,.198),(.0307,.201),(.0296,.201),(.0295,.198),(.0345,.177),(.0393,.155),(.0411,.144),(.0414,.135),(.0396,.124),(.0326,.115),(.022,.109),(.014,.106),(.004,.104)],n,cap=True)
    g.tor('gold',x,y,z+.199,.03071,.00056,n,5)
    g.lathe('ruby' if red else 'amber',p,[(.008,.104),(.015,.106),(.022,.109),(.0325,.115),(.0395,.124),(.0413,.135),(.04127,.139),(.0408,.1391),(.0396,.1386)],n,cap=True)
    if not red:
        R=random.Random(2301)
        for _ in range(37):
            a=R.random()*tau;r=R.uniform(.006,.028)
            g.ball('crystal',x+r*cos(a),y+r*sin(a),z+R.uniform(.115,.138),R.uniform(.0002,.00072),n=5,k=3)
def china(g,x,y,z,rz,n=64,fine=True):
    def p(u,v,w):return (x+u*cos(rz)-v*sin(rz),y+u*sin(rz)+v*cos(rz),z+w)
    # Gilded service underplate, fine bone china and silk fan.
    g.lathe('satin',(x,y,z),[(.171,0),(.171,.002),(.169,.003)],n,cap=True)
    g.lathe('gold',p(0,0,.003),[(.101,0),(.121,.002),(.148,.008),(.15,.011),(.148,.012),(.12,.006),(.095,.004)],n,cap=True)
    g.lathe('porcelain',p(0,0,.007),[(.078,.0001),(.094,.0013),(.127,.011),(.141,.015),(.143,.0175),(.141,.0195),(.134,.019),(.107,.013),(.095,.007),(.086,.0054)],n,cap=True)
    for r,h,t in [(.1397,.0263,.00156),(.135,.026,.00058),(.105,.01921,.00074),(.097,.0151,.00051)]:
        g.tor('gold',x,y,z+h,r,t,n,5)
    for k in range(14):
        def nap(j,t):
            w=.037+.023*cos(t*1.74)-.025*math.exp(-((t-.672)/.165)**2)
            a=(j/14-.5)
            return p(a*w*1.58,-.096+t*.205,.0179+.006*(t-.5)**2*4+.015*math.exp(-((t-.683)/.17)**2)+.0022*cos(a*3.1)+(.0027+.0026*cos(t*6.3))*(j%2)+.002*a*t)
        for i in range(6):
            g.sheet('tissue',[nap(k,i/6),nap(k+1,i/6),nap(k+1,(i+1)/6),nap(k,(i+1)/6)])
    g.lathe('brass',p(0,.041,.0376),[(.025,-.011),(.025,.011),(.023,.011),(.023,-.011),(.025,-.011)],44,(-sin(rz),cos(rz),0))
    for u,k in [(-.191,0),(.185,1),(.211,2)]:
        for y1,y2,r1,r2 in [(-.113,-.109,.0045,.0076),(-.109,-.072,.0076,.0056),(-.072,.025,.0056,.0028),(.025,.039,.0028,.0036)]:
            g.tube('gold',p(u,y1,.0077+.002*y1),p(u,y2,.0077+.002*y2),r1,10,r2)
        if k==0:
            g.beam('gold',p(u,.039,.011),p(u,.063,.012),.017,.003,(0,0,1))
            for j in range(4):g.tube('gold',p(u+(j-1.5)*.0051,.062,.012),p(u+(j-1.5)*.0059,.111,.017),.0015,6,.00072)
        elif k==1:
            for j in range(23):
                def kt(k):
                    t=k/23
                    return (p(u-.002*(t**.5)+.004*t**8,.039+.081*t,.004+.004*(1-t)),(.005+.009*sin(.36+.71*t))*(1-.918*t**14))
                a,s1=kt(j);b,s2=kt(j+1)
                g.beam('nickel',a,b,(s1+s2)/2,.0027,(0,0,1))
        else:
            for j in range(28):
                def tip(i,b):
                    a=tau*i/28
                    return p(u+b*.016*sin(a),.063+b*.023*cos(a),.00113+.0089*b*b)
                for i in range(5):
                    a=i/5;b=(i+1)/5
                    g.sheet('gold',[tip(j,a),tip(j,b),tip(j+1,b),tip(j+1,a)])
                g.tube('nickel',tip(j,1),tip(j+1,1),.00054,5)
    if fine:
        fine_plate(g,p)
def bloom(g,p,d,r,col=1,detail=True,phase=.2):
    # Nested cups with flared, curling outer lips. No flat flower sprites.
    D=V(d).normalized();A=D.orthogonal().normalized();B=D.cross(A);O=V(p)
    K=26 if detail else 17;U=9 if detail else 5;W=5 if detail else 3
    for j in range(K):
        f=(j+1)/K;t=j*2.399963+phase
        shade=col if (j%5 or col==3) else {0:1,1:5,2:3,4:0,5:1,6:2}.get(col,col)
        m='petal'+str(shade)
        def pt(i,k):
            a=i/U*2-1;v=k/W
            ang=t+a*(1.04-.24*f)*(.49+v*.61)+(.11-.59*v)*(1-f)+v*.063
            rr=(.099+f*.169)+v**.57*(.046+.276*f)+v**1.84*f*.359+.037*v*sin(ang*3.1+j)-a*a*.021
            h=-.174+v*(.992-.69*f*f+.062*sin(j)-.169*a*a)-.14*f*v**5*(.66+.34*sin(a*5.1))-.109*cos(a*pi)*f*sin(v*pi)
            return O+r*((A*cos(ang)+B*sin(ang))*rr+D*h)
        idx=len(g.v)
        g.v.extend([tuple(pt(i,k))for k in range(W+1)for i in range(U+1)])
        for k in range(W):
            for i in range(U):
                h=idx+k*(U+1)+i
                g.face((h,h+1,h+U+2,h+U+1),m,True)
    g.ball('petal'+str(col),*O,.249*r,n=9,k=5)
def bouquet(g,x,y,z,detail=True,seed=11):
    g.lathe('porcelain',(x,y,z),[(.053,0),(.056,.006),(.051,.018),(.07,.066),(.069,.091),(.063,.117),(.048,.138),(.035,.153),(.031,.18),(.04,.19),(.04,.198),(.033,.198),(.026,.186),(.024,.154)],48,cap=True)
    for h,r in [(.009,.055),(.028,.056),(.101,.067),(.173,.034),(.185,.037),(.195,.039)]:g.tor('gold',x,y,z+h,r,.0019,48,5)
    for j in range(24):
        a=tau*j/24
        def q(r,h):return x+r*cos(a),y+r*sin(a),z+h
        g.tube('jade',q(.058,.031),q(.071,.081),.0019,5,.004)
        g.tube('jade',q(.071,.081),q(.066,.108),.004,5,.0008)
    R=random.Random(seed)
    for j in range(10):
        a=j*2.399+.539*seed
        rho=.019+.105*(j/9)**.62
        H=.443-.121*(j/9)**2+.022*sin(a*1.7)
        O=V((x,y,z+.149));F=V((rho*cos(a),rho*sin(a),H-.149))
        E=V((cos(a),sin(a),0));W=V((-sin(a),cos(a),0))
        d=(E*(j/7)+V((0,0,.73))).normalized()
        g.tube('bloomleaf',O,O+F,.0028,7,.0021)
        bloom(g,O+F,d,R.uniform(.047,.067),[1,2,5,0,1,4,3,0,6,1][j],detail,a)
        for i in range(3):
            o=O+F*R.uniform(.314,.533)
            v=(E+W*R.uniform(-1.14,1.14))*R.uniform(.064,.127)+V((0,0,R.uniform(-.038,.069)))
            n=V((0,0,1)).cross(v).normalized()*.026
            def curve(t,k):
                return o+v*t+n*(k*sin(pi*t)**.89*(.85+.08*cos(18*t)))+V((0,0,.027*sin(pi*t)+.011*t-.017*t*t-.006*(abs(k)**.81)*sin(pi*t)))
            for l in range(9 if detail else 4):
                u=l/(9 if detail else 4);w=(l+1)/(9 if detail else 4)
                for b in [-1,1]:
                    g.sheet('bloomleaf',[curve(u,0),curve(w,0),curve(w,b),curve(u,b)])
                    if detail:g.tube('bloomleaf',curve(u,0),curve(w,b),.00041,4)
                g.tube('dusty' if detail else 'bloomleaf',curve(u,0),curve(w,0),.00037,4)
    for i in range(9):
        a=i*2.4039+.261
        O=V((x,y,z+.156))
        v=V((.144*cos(a),.144*sin(a),R.uniform(.161,.273)))
        g.tube('bloomleaf',O,O+v,.0014,5)
        for j in range(5):
            u=O+v*(.735+j*.064);w=u+V((R.uniform(-.028,.028),R.uniform(-.027,.027),R.uniform(.0,.037)))
            g.tube('bloomleaf',u,w,.00087,4)
            for l in range(4):
                g.ball('petal3',*(w+V((.004*cos(l*pi/2),.004*sin(l*pi/2),.001))),.00399,n=5,k=3)
def passcard(g,x,y,z,ang=0):
    def p(u,v,h):return x+u*cos(ang)-v*sin(ang),y+u*sin(ang)+v*cos(ang),z+h
    def ink(txt,u,v,d,material='gold',face='GARA.TTF'):
        relief(g,txt,'goldleaf',d,lambda s,t,dz:p(u+s,v+t,.01055+dz),face,space=1.136,limit=.119,depth=.000071)
    g.box('book',x,y,z+.004,.178,.249,.008,ang)
    g.box('paper',*p(.0007,.0,.009),.165,.237,.001,ang)
    g.box('book',*p(.0009,.001,.00998),.177,.246,.0009,ang)
    for i in [-1,1]:
        for u,w in [(.078,.0005),(.075,.0007),(.073,.00021)]:
            g.box('gold',*p(i*u,0,.01048),w,.228,.000082,ang)
            g.box('gold',*p(0,i*(u+.035),.01048),.154,w,.000082,ang)
        for j in [-1,1]:
            g.tor('gold',*p(.072*i,.107*j,.01048),.009,.00037,26,5)
    for r in [.029,.027,.023,.019,.005,.012]:g.tor('gold',*p(0,.046,.01049),r,.0004,50,5)
    for j in range(16):
        a=j*tau/16
        g.tube('gold',p(0,.046,.01049),p(.026*cos(a),.046+.026*sin(a),.01049),.00033,5)
    ink('T H E   E B B',0,-.004,.0194)
    ink('M E R I D I A N',0,-.031,.0081)
    ink('17',0,-.073,.021)
    ink('D I N N E R',0,.093,.0085)
def table(detail=True):
    g=Geo('Dinner for two • '+('A' if detail else 'B'))
    for h,r,H,m in [(.019,.29,.038,'iron'),(.045,.244,.037,'brass'),(.373,.068,.66,'walnut'),(.113,.093,.117,'gold'),(.646,.116,.143,'brass'),(.698,.546,.064,'walnut'),(.731,.644,.047,'brass'),(.758,.656,.027,'cherry')]:g.cyl(m,0,0,h,r,H,92)
    for h,r,T in [(.039,.29,.007),(.196,.075,.008),(.731,.645,.012),(.746,.65,.006),(.769,.645,.003),(.7716,.598,.002),(.7716,.59,.001),(.7716,.256,.0008)]:
        g.tor('gold',0,0,h,r,T,128,6)
    for j in range(20):
        a=tau*j/20
        g.cyl('oldgold',.068*cos(a),.068*sin(a),.401,.005,.453,8)
    h=.7719
    lamp(g,.067,.369,h)
    bouquet(g,.026,-.021,h,detail)
    bottle(g,.034,-.342,h,n=72 if detail else 27,hero=detail)
    for i in [1,-1]:
        china(g,.397*i,0,h,.5*pi*i,68 if detail else 40,detail)
        glass(g,.205*i,.211*i,h,i==1,76 if detail else 32)
    if detail:passcard(g,-.306,-.36,h,-1.54)
    else:
        for i in [-1,1]:g.box('satin',.331*i,-.323*i,h+.006,.101,.144,.012,.19)
    return g.finish()
def chair():
    g=Geo('Velvet chair')
    for i in [-1,1]:
        for j in [-1,1]:
            A=V((.217*i,.226*j,0))
            B=V((.183*i,.179*j,.451))
            g.tube('walnut',A,B,.017,12,.025)
            g.tube('brass',A,A.lerp(B,.216),.0181,12,.0196)
            if j<0:g.tube('brass',B,(.21*i,-.256,.938),.018,10)
    g.lathe('cherry',(0,0,0),[(.205,.397),(.246,.428),(.247,.454),(.237,.458)],48,cap=True)
    g.lathe('merlot',(0,0,0),[(.212,.439),(.246,.463),(.253,.489),(.236,.511),(.198,.521),(.095,.528)],48,cap=True)
    g.tor('brass',0,0,.448,.246,.005,48,6)
    g.tor('book',0,0,.498,.248,.004,48,6)
    for i in range(16):
        def v(j,y,z):
            a=j/16-.5
            return .523*a,y-.259+.439*a*a,z-.132*a*a
        for m,c,z,w in [('brass',-.009,.694,.012),('cherry',-.006,.729,.063),('brass',-.019,.771,.012),('merlot',0,.878,.211),('brass',-.009,.982,.011),('cherry',-.003,1.001,.031),('brass',-.01,1.019,.006)]:
            g.beam(m,v(i,c,z),v(i+1,c,z),w,.053 if m!='merlot' else .069,(0,1,0))
        for z in [.785,.964]:g.tube('book',v(i,.035,z),v(i+1,.035,z),.004,6)
    for i in range(5):g.ball('oldgold',*v(2+i*3,.034,.869),.0086,n=8,k=5)
    return g.finish(bevel=.0025)
def build(a,air):
    recipes();table();ob=chair();ob.location=(-.814,0,0);ob.rotation_euler.z=-pi/2
    copy(ob,(.833,0,0),pi/2)
    ob=area('Practical',(.071,.379,1.079),(.06,.367,.777),6,0xffbf77,.146)
    area('Window',(2,3.8,2),(0,0,.8),265,0x86cfff,3)
    area('Left',(-1.28,2,1.4),(0,0,1),93,0xffbf83,2)
    g=Geo();g.box('obsidian',0,0,-.061,31,32,.117);g.finish()
cams={'01':(-1.367,-1.371,1.264,-.129,.031,.945,55,1.78,2.38),'02':(-1.074,-.551,1.45,-.179,-.119,.86,60,1.166,3.67),'03':(-.73,-.41,1.681,-.259,-.122,.812,63,.964,5.6),'04':(-.694,.62,1.17,.01,-.06,1.029,58,.899,2.4),'05':(-1.081,.41,1.128,.028,-.019,1.035,69,1.123,3.5),'06':(-.607,-.132,1.123,.03,.015,1.142,62,.642,2.8)}
