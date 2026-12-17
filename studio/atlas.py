"""ATLAS. The star library on tide gate, with a murmuration of paper migratory birds."""
from metal import *
from atmosphere import heavens,bounce
from supper import recipes,chair
from fittings import fern
from basilica import palette,polar
N=24
A=tau/N
R=17.072
H=5.531
K=5
def volumes():
    palette();recipes()
    surface('parchment',0xf6dbac,.62,0,'~',(23,23,591),.00073,.116)
    surface('sodalite',0x174460,.267,0,'marble_cliff_02',.46,.018,.131,Coat_Weight=.29)
    surface('library',0x076745,.251,0,'~',16,.0013,.115,Coat_Weight=.411,glow=.236)
    surface('wings',0xffe8c7,.654,0,'~',79,.00061,.17,Sheen_Weight=.26,glow=.27)
    for j,c in enumerate([0x402a29,0x1c3738,0x6d2e1e,0xa4532b,0x846435,0x382f25,0x644f37,0x38181b,0x705743,0x312c25,0x612e25,0x25403d,0xa37b57,0x2e3c4f]):
        surface('hide'+str(j),c,.433,0,'~',81,.00087,.143,Coat_Weight=.113)
def shelves(seed):
    g=Geo('Maps and charts • stack '+str(seed));B=g.box;T=g.tube;C=g.cyl
    rr=random.Random(5921+seed)
    B('oak' if 'oak' in mats else 'walnut',0,0,2.48,4.552,.682,5.312)
    B('ink',0,-.344,2.521,4.283,.134,4.751)
    for j in range(4):
        x=(j-1.5)*1.345
        B('walnut',x,-.466,2.434,.106,.567,4.771)
        B('brass',x,-.754,2.466,.039,.018,4.773)
    for j in range(11):
        z=.22+.448*j
        B('cherry',0,-.539,z,4.123,.493,.067)
        B('oldgold',0,-.793,z+.027,4.12,.013,.009)
        if j==10:break
        for k in range(3):
            x=(k-1)*1.345
            u=x-.612
            tone=rr.randrange(14);high=rr.uniform(.255,.366)
            while u<x+.511:
                w=rr.uniform(.04,.094)
                if rr.random()<.167:
                    high=rr.uniform(.267,.374);tone=rr.randrange(14)
                h=high*rr.uniform(.845,1.031)
                y=-rr.uniform(.673,.752)
                X=u+w*.5
                B('hide'+str(tone if rr.random()<.766 else rr.randrange(14)),X,y+.131,z+.037+h*.5,w-.0033,.264,h)
                if rr.random()>.25:
                    v=rr.uniform(.61,.788)
                    B('oldgold' if rr.random()<.84 else 'book',X,y-.004,z+.04+h*v,w*.861,.007,.026)
                    B('dusty',X,y-.004,z+.04+h*.14,w*.831,.007,.008)
                    if rr.random()<.34:B('brass',X,y-.004,z+.04+h*.856,w*.912,.009,.006)
                u+=w
                if rr.random()>.975:u+=rr.uniform(.051,.168)
    for h,w,d,m in [(.121,.269,.87,'walnut'),(.211,.027,.934,'brass'),(4.747,.19,.867,'walnut'),(4.891,.058,.98,'oldgold'),(5.019,.152,1.13,'cherry'),(5.174,.073,1.267,'brass'),(5.302,.178,1.343,'walnut')]:
        B(m,0,-.336,h,4.561,d,w)
    B('frost',0,-.861,4.779,3.99,.016,.048)
    for s in [-1,1]:
        X=s*2.201
        C('cherry',X,-.654,2.536,.18,4.887,16)
        for j in range(10):
            t=tau*j/10
            C('wood',X+.178*cos(t),-.654+.178*sin(t),2.431,.033,3.743,8)
        for h in [.34,.521,4.454,4.61]:C('brass',X,-.654,h,.224,.097,16)
        B('sodalite',X,-.857,2.594,.091,.106,2.143)
        C('goldline',X,-.942,2.563,.113,.671,12)
    return g.finish()
def gallery():
    g=Geo('Curved library • inner cortex')
    B=g.box;C=g.cyl;M=g.beam;T=g.tube
    for k in range(K):
        z=k*H
        g.rim('dark',0,0,z+2.421,17.671,.323,H,96)
        if k:
            for r,w,m,h,q in [(16.068,3.516,'walnut',-.178,.386),(14.221,.316,'oldgold',-.289,.082),(14.218,.311,'wood',-.148,.196),(14.135,.177,'or',-.018,.071),(14.29,.113,'brass',.14,.063),(14.29,.095,'cherry',.914,.059),(14.29,.129,'gold',1.04,.062),(14.29,.182,'walnut',1.136,.134),(14.251,.083,'lobby',-.406,.023)]:g.rim(m,0,0,z+h,r,w,q,144)
    for z,r,w,h,m in [(-.104,16.368,3.052,.216,'cherry'),(27.373,16.02,3.31,.532,'walnut'),(27.671,14.211,.484,.14,'oldgold'),(27.798,14.161,.221,.049,'goldline'),(27.97,14.011,1.175,.222,'jade'),(28.114,13.499,.171,.088,'brass')]:
        g.rim(m,0,0,z,r,w,h,144)
    for j in range(N):
        t=A*j
        x,y,_=polar(R,t,0)
        for k in range(1,K):
            z=k*H
            for i in range(14):
                a=t+(i-7)*A/14
                C('brass' if i%2==0 else 'iron',*polar(14.28,a,z+.579),.027 if i else .054,1.133,8)
                if not i%2:
                    g.lathe('oldgold',polar(14.29,a,z+.66),[(.182,.027),(.204,.018),(.207,-.015),(.186,-.018)],14,(cos(a),sin(a),0))
            a=t+A*.5
            M('walnut',polar(R-.86,a,z-1.689),polar(14.366,a,z-.236),.286,.263)
            M('oldgold',polar(R-.91,a,z-1.763),polar(14.241,a,z-.351),.117,.212)
            g.ball('goldline',*polar(14.151,a,z-.183),.142,n=11,k=7)
            for i in range(4):
                z1=z-.519
                g.box('frost',*polar(15.257,t+(i-1.5)*.057,z1),.116,.741,.049,t)
    g.finish()
    sets=[shelves(i)for i in range(7)]
    for k in range(K):
        for j in range(N):
            t=A*j
            obj=sets[j] if k==0 and j<len(sets) else copy(sets[(j*5+k*2)%len(sets)])
            obj.location=polar(R,t,k*H);obj.rotation_euler.z=t-pi/2
    # Vertical bays with rolling ladders.
    g=Geo('Tracks and rolling ladders')
    for k in range(K):
        z=k*H
        g.tor('brass',0,0,z+4.647,15.97,.051,133)
        for i in range(4):
            t=tau*i/4+.643*k+.367
            for s in [-1,1]:
                a=t+.023*s
                M('walnut',polar(14.86,a,z+.03),polar(15.972,a,z+4.731),.106)
                g.ball('oldgold',*polar(15.972,a,z+4.731),.123,n=8)
            for j in range(14):
                u=(j+1)/15
                g.box('wood' if j%4 else 'brass',*polar(14.86+1.112*u,t,z+4.73*u),.128,.776,.0651,t)
    g.finish()
def dome():
    g=Geo('Luminous cartouche • sky')
    B=g.box;C=g.cyl;T=g.tube;M=g.beam
    z=28.05
    def cap(r):return 33.6-5.56*(r/13.52)**1.53
    for r,w,d,m in [(1.6,.152,.198,'brass'),(2,.263,.237,'oldgold'),(3.966,.169,.211,'brass'),(7.141,.136,.18,'brass'),(9.241,.14,.182,'oldgold'),(11.593,.15,.131,'aurum'),(13.4,.246,.287,'brass')]:g.rim(m,0,0,cap(r),r,w,d,144)
    for i in range(72):
        a=i*tau/72
        b=(i+1)*tau/72
        for j in range(10):
            r=2+j*1.15;R=r+1.15
            def p(t,v,z=0):return polar(v,t,cap(v)+z)
            if i%3==0:
                M('jade',p(a,r),p(a,R),.269,.234)
                T('brass',p(a,r,-.144),p(a,R,-.144),.059,7)
            else:M('brass',p(a,r),p(a,R),.081)
            if j!=3 and j!=7:g.sheet('skylight',[p(a,r),p(a,R),p(b,R),p(b,r)])
            if i%3!=1:
                T('brass',p(a,r),p(b,R),.037)
                T('brass',p(b,r),p(a,R),.037)
        if not i%3:
            T('oldgold',p(a,13.36,-.143),p(a,4.413,-1.426),.16)
            T('gold',p(a,4.413,-1.426),(0,0,32.963),.098)
            T('oldgold',p(a,4.413,-1.426),p(a,4.413),.123)
            g.ball('way',*p(a,4.413,-1.491),.241)
    C('goldline',0,0,33.357,1.82,.102,96)
    for i in range(16):
        x,y,_=polar(11.63,tau*i/16,0)
        h=18.1+4.67*sin(5.71*i)
        C('oldgold',x,y,(28.531+h)*.5,.039,28.8-h,9)
        C('shade',x,y,h,.319,1.793,20)
        for q in [-.914,-.81,.744,.89]:C('brass',x,y,h+q,.389,.054,20)
        g.ball('goldline',x,y,h-.929,.251)
    g.finish()
def flooring():
    g=Geo('Flight • mosaic')
    C=g.cyl;B=g.box;T=g.tube
    C('obsidian',0,0,-.206,17,.405,108)
    C('sodalite',0,0,-.103,7.414,.207,95)
    for r,w,m in [(1,.046,'or'),(1.16,.105,'brass'),(2.715,.19,'fret'),(2.97,.602,'agate'),(3.22,.061,'brass'),(4.64,.031,'brass'),(6.65,.68,'nacre'),(6.28,.074,'gold'),(6.115,.197,'fret'),(7.311,.082,'brass'),(9.8,.074,'fret'),(10,.271,'walnut'),(10.24,.144,'brass'),(14,.23,'nacre')]:
        g.rim(m,0,0,.013,r,w,.018,132)
    for i in range(72):
        a=tau*i/72
        B('oldgold',*polar(5.78,a,.024),.54 if i%3==0 else .213,.057,.013,a)
        if not i%3:
            B('gold',*polar(8.612,a,.012),3.762,.043,.007,a)
            R=5.81 if i%9==0 else 4.133
            g.sheet('brass',[polar(.416,a,.017),polar(.822,a-.25,.017),polar(R,a,.026)])
            g.sheet('oldgold',[polar(.416,a,.017),polar(.822,a+.25,.017),polar(R,a,.026)])
        if not i%9:
            g.cyl('agate',*polar(6.58,a,.02),.518,.023,32)
            g.tor('brass',*polar(6.58,a,.03),.529,.052,24,6)
    g.finish()
def folio(g,x,y,z,w,h,t,a,shade='book'):
    def p(u,v,q):return x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),z+q
    g.box('parchment',x,y,z+t/2,w*.946,h*.952,t*.895,a)
    for b in [.047,.953]:
        g.box(shade,x,y,z+t*b,w,h,.092*t,a)
    g.tube(shade,p(-w*.5,-h*.5,t*.5),p(-w*.5,h*.5,t*.5),t*.513,12)
    for s in [-1,1]:
        g.box('oldgold',*p(w*.436*s,0,t+.00043),w*.012,h*.887,.00089,a)
        g.box('oldgold',*p(0,h*.444*s,t+.00043),w*.883,h*.011,.00089,a)
        for v in [.357,.405]:
            g.tube('brass',p(-w*.5,(v*h-.002)*s,t*.5),p(-w*.5,(v*h+.002)*s,t*.5),t*.534,12)
    g.tor('gold',x,y,z+t,.26*w,.002,26,6)
    for i in range(8):
        b=pi*i/4
        g.tube('oldgold',p(0,0,t),p(.24*w*cos(b),.24*w*sin(b),t),.0018,5)
def bankers(g,x,y,z):
    C=g.cyl;T=g.tube;B=g.box
    for r,k,h,m in [(.15,.009,.018,'brass'),(.127,.028,.031,'jade'),(.101,.047,.019,'brass'),(.043,.063,.026,'fret'),(.022,.251,.351,'brass'),(.03,.362,.032,'brass'),(.039,.418,.031,'brass')]:
        C(m,x,y,z+k,r,h,26)
    for s in [-1,1]:
        T('brass',(x,y,z+.411),(x+s*.196,y,z+.413),.013)
        T('gold',(x+s*.196,y,z+.413),(x+s*.196,y-.086,z+.489),.014)
        g.ball('brass',x+s*.196,y-.085,z+.487,.027)
        C('brass',x+s*.189,y-.084,z+.488,.023,.121,12,'x')
        g.rim('gold',x+s*.165,y-.108,z+.451,.113,.008,.018,22,'x',pi,0)
    for j in range(26):
        def q(i,c):return (x+c,y-.108+.113*cos(pi*i/26),z+.451+.112*sin(pi*i/26))
        g.sheet('library',[q(j,-.161),q(j,.161),q(j+1,.161),q(j+1,-.161)])
        for s in [-1,1]:g.sheet('library',[q(j,s*.161),q(j+1,s*.161),(x+s*.161,y-.108,z+.451)])
    C('warm',x,y-.113,z+.459,.029,.28,15,'x')
    T('brass',(x+.144,y-.157,z+.47),(x+.147,y-.154,z+.257),.002)
    g.ball('gold',x+.147,y-.154,z+.251,.007)
def desks():
    rr=random.Random(123)
    g=Geo('Reader’s oak table • west gallery')
    B=g.box;C=g.cyl
    B('cherry',0,0,.776,3.541,1.382,.083)
    B('oldgold',0,0,.731,3.547,1.385,.017)
    B('walnut',0,0,.653,3.373,1.226,.158)
    for x in [-1.531,1.531]:
        for y in [-.443,.443]:
            g.lathe('cherry',(x,y,0),[(.072,0),(.062,.06),(.041,.169),(.061,.402),(.093,.442),(.076,.557),(.093,.622)],16)
            for z,r in [(.081,.065),(.14,.052),(.431,.089),(.581,.099)]:C('brass',x,y,z,r,.022,16)
    for i in [-1,1]:
        B('jade',.75*i,0,.82,1.038,1.162,.006)
        bankers(g,.811*i,0,.824)
    ob=g.finish((0,0,0),.004)
    seat=chair()
    for j in range(10):
        a=j*tau/10+pi*.5
        x,y,z=polar(9.118,a,.024)
        o=ob if j==0 else copy(ob)
        o.location=(x,y,z);o.rotation_euler.z=a-pi/2
        for i in [-1,1]:
            X,Y,_=polar(9.118,a-i*.089,0)
            for d in [-1,1]:
                loc=(X+1.121*d*cos(a),Y+1.121*d*sin(a),z)
                copy(seat,loc,a+pi/2 if d>0 else a-pi/2)
            area('Reading light',(X,Y,1.273),(X,Y,.84),4.51,0xffc073,.193)
        g=Geo('Ground floor • folios')
        for d in ([-1,1,0] if j!=5 else [-1,1]):
            H=.842
            for k in range(rr.randint(3,7)):
                w=rr.uniform(.231,.34);t=rr.uniform(.048,.085)
                folio(g,d*1.512,rr.uniform(-.032,.042),H,w,w*1.316,t,rr.uniform(-.219,.216),rr.choice(['book','walnut','jade','red','teal']))
                H+=t
        for d in ([-1,1] if j!=5 else []):
            folio(g,d*.756,d*.378,.851,.283,.396,.046,.163+d*1.371,'walnut')
        o=g.finish();o.location=(x,y,0);o.rotation_euler.z=a-pi/2
    bpy.data.objects.remove(seat,do_unlink=True)
    for j in range(8):fern(*polar(13.73,j*tau/8+.129,.02),.978,j)
def crane(g,phase,shade):
    # Folded breast, keel, jointed neck, opposing valleys in each wing.
    O=(.197,0,.009);U=(.006,0,.059);L=(-.206,0,-.026)
    for s in [-1,1]:
        side=(.011,.076*s,0);hip=(-.073,.061*s,.038)
        for m,face in [(shade,[L,side,O]),('paper',[O,side,U]),(shade,[L,hip,U]),('wings',[side,hip,U]),('wings',[side,L,hip]),('wings',[U,O,(.235,.027*s,.203)]),('paper',[O,(.235,.027*s,.203),(.256,0,.203)]),('paper',[(.235,.027*s,.203),(.256,0,.203),(.357,0,.123)]),(shade,[L,(-.34,.012*s,.222),U]),('wings',[L,(-.34,.012*s,.222),(-.28,0,.114)])]:g.sheet(m,face)
        a=side;b=hip;c=(-.103,.146*s,.066)
        u=.457*cos(phase);z=.456*sin(phase)
        p=(-.235,s*(.116+u),z+.062)
        v=(.034,s*(.112+u*.55),.041+.551*z)
        q=(-.161,s*(.109+u*.52),.097+.583*z)
        m=(-.141,s*(.102+u*.78),.073+.839*z)
        for mat,f in [(shade,[a,b,v]),('wings',[b,c,v]),('parchment',[v,c,q]),('wings',[q,c,m]),(shade,[m,q,p]),(shade,[v,q,p]),('wings',[m,v,p]),('tissue',[q,v,m])]:g.sheet(mat,f)
        g.tube('oldgold',a,v,.004,4)
        g.tube('oldgold',v,p,.003,4,.0005)
def flock():
    rr=random.Random(674)
    birds=[]
    for i in range(7):
        m=['paper','wings','wings','paper','wings','parchment','wings'][i]
        f=Geo('Folio • '+str(i));crane(f,-.39,m)
        ob=f.finish()
        ob.shape_key_add(name='Downstroke')
        u=Geo('Air');crane(u,1.067,m)
        k=ob.shape_key_add(name='Upstroke');k.data.foreach_set('co',np.asarray(u.v,dtype=np.float32).ravel())
        k.driver_add('value').driver.expression=f'0.51+0.475*sin(frame*{.263+i*.012}+{i*.899})'
        birds.append(ob)
    for j in range(106):
        height=2.904+j*.227
        r=min(8.65,3.21+j*.143)+rr.uniform(-1.27,1.24)
        a=.151*j-.04+rr.uniform(-.052,.052)
        speed=.412+.043*sin(j*.134)
        b=birds[j] if j<len(birds) else copy(birds[j%7])
        b.scale=(rr.uniform(.57,1.14),)*3
        dz=rr.uniform(-.154,.166)
        for k in range(3):
            f=b.driver_add('location',k)
            f.driver.expression=[f'{r}*cos({a}+(frame-201)*{speed/24})',f'{r}*sin({a}+(frame-201)*{speed/24})',f'{height+dz}+(frame-201)*.038+.11*cos({a}+frame*.161)'][k]
        b.rotation_euler=(rr.uniform(.054,.501),rr.uniform(-.419,-.122),a+pi*.5)
        b.driver_add('rotation_euler',2).driver.expression=f'{a+pi*.5}+(frame-201)*{speed/24}'
def build(a,air):
    volumes();gallery();dome();flooring();desks();flock()
    import leaf
    leaf.starbook();leaf.bookmark()
    heavens(a,.91,1.37,.62)
    for k in range(K):
        z=k*H+3.1
        for i in range(9):
            t=tau*i/9+.31
            area('Reader’s gallery',polar(12.631,t,z+.579),polar(16.218,t,z),112.4,0xffc988,3.36,2.46)
    for i in range(8):
        t=tau*i/8+.013
        area('Sky fill',polar(6.114,t,31.45),polar(4.05,t,8),1184,0x75b2fc,5.717)
    area('Cupola key',(0,0,30.934),(2,1,0),2229,0xc8e3ff,14)
    air((0,0,16),(38.2,38.2,42),a.density,0xeef4ff,.413)
cams={'01':(-2,-13.43,2.61,0,3,11,20),'02':(2,-11.52,7.66,-.58,1.7,13.8,18),'03':(5,-12.72,20.127,-.5,.53,7,19),'04':(7.16,-9.447,13.741,-3.2,.38,10.328,23),'05':(2.261,-7.213,2.884,-.91,1.61,14.38,19),'06':(-6.88,-7.12,1.47,-1.74,5,10.36,17),'07':(1.87,-9.08,1.236,-3.75,-8.76,1.4,34,2.03,2.43),'08':(4.961,-1.985,1.16,-3.73,4.93,3.5,26,6.3,2.4),'09':(2.38,3.67,21.616,-2,-1,2,19),'10':(-1.625,-2.06,1.36,-2,1.11,25,21),'11':(5,-6.82,4.49,3,4.72,12.42,23),'12':(-1,-11,22,1,4,24,19)}
