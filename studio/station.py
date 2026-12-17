from metal import *
from astral import clock
cams={'01':(-3,9,1.58,0,31,8.3,21,15,3.2),'02':(3,19,4.2,-1,32,10.1,22,12,2.4),'03':(-7,24,8,4,32.5,9.65,28,9,3.2),'04':(-4,16,1.23,3,33,3.9,24,13,2.8),'05':(2.5,23.6,9,1.3,30,10.85,50,5.95,2.4),'06':(-1.7,26.9,9.9,-.98,30,9.34,55,2.68,3),'07':(0,43,1.43,1,83,11,27,24,4)}
def roof(A=10.8,Z=14.25,H=14.95):
    g=Geo('Carriage shed • transverse')
    def arc(t,r=0,y=0):return ((A+r)*sin(t),y,Z+(H+r)*cos(t))
    B=g.box;M=g.beam;T=g.tube
    for j in range(40):
        a=j*pi/40-pi/2;b=a+pi/40
        for m,r,w,d,y in [('iron',0,.46,.5,0),('brass',-.25,.066,.58,0),('jade',.91,.27,.46,0),('iron',.89,.165,.14,4),('jade',.99,.049,.11,2),('jade',.99,.049,.11,6)]:
            M(m,arc(a,r,y),arc(b,r,y),w,d)
        for y in [-.25,.25]:
            M('oldgold',arc(a,.05,y),arc(b,.05,y),.096,.04)
            M('iron',arc(a,.22,y),arc(b,.84,y),.092,.12)
            M('iron',arc(a,.84,y),arc(b,.22,y),.082,.1)
            T('gold',arc(a,.28,y),arc(a,.97,y),.034)
        x,y,z=arc(a,1.034,4)
        B('iron' if j%4 else 'jade',x,y,z,.105 if j%4 else .22,8,.126,0,-a)
        g.sheet('skylight',[arc(a,1.093),arc(b,1.093),arc(b,1.093,8),arc(a,1.093,8)])
    # A tension tie, decorative wheel and tracery follow the thrust line.
    B('black',0,0,17.96,21,.42,.24)
    for y in [-.235,.235]:B('brass',0,y,17.82,21,.063,.043)
    for i in range(-9,10):
        k=i*.98
        h=Z+(H-.13)*sqrt(1-(k/(A-.19))**2)
        if h<18:continue
        T('oldgold',(k,0,17.9),(k,0,h),.055 if i%4==0 else .025)
        B('jade',k,0,18.39,.105,.26,.95)
        B('brass',k,0,18.46,.17,.32,.12)
        if i%2==0:g.tor('oldgold',k,0,18.93,.88,.062,32,6,'y')
    for r,w,m in [(4.01,.079,'iron'),(3.76,.08,'jade'),(3.66,.031,'brass'),(1.78,.05,'oldgold'),(1.52,.047,'iron'),(.33,.144,'brass')]:
        g.tor(m,0,.0,23.12,r,w,78,7,'y')
    for i in range(32):
        a=tau*i/32
        T('brass' if i%2 else 'iron',(.33*sin(a),-.08,23.12+.33*cos(a)),(3.99*sin(a),-.08,23.12+3.99*cos(a)),.033)
    ob=g.finish()
    for y in range(-10,63,8):
        if y==-10:ob.location.y=y
        else:copy(ob,(0,y,0))
    g=Geo('Ridge • clerestory')
    for x in [-1.68,-.5,.5,1.68]:
        B=g.box;B('iron',x,30,29.43,.26,80,.28)
        B('brass',x,30,29.28,.13,80,.08)
    g.finish()
def pillars(A=10.8):
    g=Geo('Fluted castings')
    B=g.box;M=g.beam;T=g.tube
    for sign in (-1,1):
        x=sign*A
        for s,w,d,h,m in [(0,2.1,2.02,.21,'obsidian'),(.21,1.94,1.87,.13,'agate'),(.34,1.83,1.72,1.67,'obsidian'),(2.01,1.92,1.8,.142,'oldgold'),(2.15,1.83,1.75,.27,'iron')]:
            B(m,x,0,s+h/2,w,d,h)
        for i in [-1,1]:
            B('iron',x+i*.93,0,1.15,.081,1.39,1.39)
            for j in range(5):B('brass',x+i*.98,(j-2)*.222,1.17,.04,.043,1.27)
        g.lathe('iron',(x,0,0),[(.88,2.38),(.87,2.54),(.66,2.77),(.614,3.13),(.58,11.88),(.75,12.09),(.86,12.45),(.87,13.81)],42)
        for a in range(20):
            s=sin(tau*a/20);c=cos(tau*a/20)
            T('jade' if a%4 else 'oldgold',(x+.61*s,.61*c,2.89),(x+.58*s,.58*c,12),.068)
            B('oldgold',x+.832*s,.832*c,12.86,.113,.132,1.52,-a*tau/20)
            g.ball('brass',x+.82*s,.82*c,12.36,.132,.132,.23)
        for h,r,d,m in [(2.45,.91,.07,'brass'),(2.79,.76,.14,'oldgold'),(3.12,.682,.05,'gold'),(3.27,.68,.074,'brass'),(5.86,.67,.086,'brass'),(11.79,.688,.12,'brass'),(11.92,.69,.038,'gold'),(12.08,.84,.2,'jade'),(13.29,.975,.17,'oldgold'),(13.51,1.15,.15,'iron')]:
            g.cyl(m,x,0,h,r,d,36)
        B('jade',x,0,13.87,2.12,2.13,.71)
        for z,w,b,m in [(14.21,1.7,.46,'iron'),(14.49,1.73,.085,'brass'),(14.62,1.72,.14,'oldgold'),(14.94,1.72,.46,'black'),(15.36,1.84,.39,'jade'),(15.54,1.96,.12,'gold')]:
            B(m,x,4,z,w,8,b)
        for i in range(8):
            B('oldgold',x,4+i*.97-3.397,14.9,1.763,.189,.49)
            g.cyl('gold',x-.91*sign,4+i*.97-3.397,14.89,.06,.083,10,'x')
        # Side arches with pierced spandrels connecting successive bays.
        for i in range(24):
            a=pi*i/24;d=a+pi/24
            def p(t,r,o=0):return (x+o,4+r*cos(t),9.95+r*sin(t))
            M('iron',p(a,3.51),p(d,3.51),.37,.82,(1,0,0))
            M('brass',p(a,3.29),p(d,3.29),.073,.93,(1,0,0))
            M('jade',p(a,3.79),p(d,3.79),.12,.86,(1,0,0))
            if i%2==1:
                a0,h0=p(a,3.8)[1:]
                T('oldgold',(x,a0,h0),(x,a0,14.13),.058)
                if i>1 and i<23:
                    g.tor('brass',x,a0,h0+.181,.165,.021,24,5,'x')
        for i in range(5):
            B('brass',x-sign*.8,0,9.32+.23*i,.5+i*.09,1.2+i*.108,.061)
        # Double globe sconces, tethering rods, cabling and cast straps
        X=x-sign*1.3
        M('oldgold',(x,0,6.04),(X,0,6.45),.14,.21)
        T('black',(x,0,6.43),(X,0,6.43),.12)
        for z,r,h,m in [(6.36,.24,.16,'brass'),(6.57,.366,.25,'black'),(6.69,.34,.07,'brass'),(7.64,.37,.082,'brass'),(7.8,.37,.26,'iron')]:
            g.cyl(m,X,0,z,r,h,24)
        g.lathe('lamp',(X,0,0),[(.245,6.7),(.31,6.78),(.31,7.54),(.245,7.65)],22,sm=False)
        g.cyl('brass',X,0,8.01,.32,.28,24,'z',.044)
        for i in range(10):
            a=tau*i/10
            T('oldgold',(X+.317*sin(a),.317*cos(a),6.65),(X+.317*sin(a),.317*cos(a),7.67),.018)
    ob=g.finish(bevel=.01)
    for y in range(-10,63,8):
        if y==-10:ob.location.y=y
        else:copy(ob,(0,y,0))
    for x in [-9.53,9.53]:
        for y in [6,14,22,30,38,46,54]:point((x, y,7.15),150,0xffbb77,.6)
def floor():
    g=Geo('Travertine bazaar');B=g.box
    B('dark',0,31,-.345,27,83,.65)
    for i in range(-10,10):
        for j in range(-10,55):
            x=1.27*(.5+i);y=1.27*(.5+j)
            m='agate' if i in [-4,3] else ('obsidian' if (i+j)%2 else 'floor'+str((i+j)%4)) if i< -4 or i>=4 else pick(['floor0','floor2','floor3','floor1'])
            B(m,x,y,-.052,1.263,1.263,.104)
    g.finish(bevel=.006)
    g=Geo('Inlaid meridian')
    for x in [-5.04,-3.854,-.11,.11,3.854,5.04]:
        g.box('brass',x,29,.006,.062,79,.014)
        g.box('gold',x+.102,29,.006,.017,79,.014)
    for y in [6,30,54]:
        g.cyl('obsidian',0,y,.011,3.68,.018,128)
        for r,t,m in [(3.59,.078,'brass'),(3.381,.021,'brass'),(3.04,.21,'agate'),(2.832,.087,'oldgold'),(2.21,.03,'brass'),(1.272,.071,'brass'),(.56,.052,'brass')]:
            g.rim(m,0,y,.021,r,t,.006,128)
        for j in range(144):
            a=tau*j/144
            g.box('gold',3.476*sin(a),y+3.476*cos(a),.021,.013,.121 if j%4 else .18,.005,-a)
            if j%9==0:
                l=2.812 if j%18==0 else 1.69
                def p(o,r):return (r*sin(a+o),y+r*cos(a+o),.026)
                for s in [-1,1]:g.sheet('brass' if s<0 else 'agate',[p(0,.59),p(s*.16,1.017),p(0,l)])
    g.finish()
def north():
    g=Geo('Arrivals • bays');B=g.box
    B('clay',-11.54,0,7.2,.98,8,14.76)
    B('jade',-10.83,0,3.23,.52,7.22,6.46)
    B('iron',-10.21,0,6.45,2.18,7.95,.75)
    B('brass',-10.17,0,6.23,2.27,7.96,.097)
    B('warm',-9.45,0,5.98,.052,7.86,.016)
    B('walnut',-10.16,0,1.245,.61,6.97,.16)
    for i in range(-2,3):
        p=i*1.31
        B('black',-10.53,p,2.92,.42,1.307,3.24)
        B('frost',-10.323,p,3.42,.021,1.22,2.15)
        B('wood',-10.25,p,2.185,.22,1.18,1.44)
        for s in [-1,1]:
            B('brass',-10.22,p+s*.61,3.2,.16,.063,3.67)
            B('oldgold',-10.21,p+s*.5,2.2,.13,.026,1.19)
        B('brass',-10.22,p,2.2,.13,.972,.02)
        for j in range(7):B('iron',-10.222,p+(j-3)*.148,3.71,.09,.026,1.48)
        for j in [2.96,3.54,4.424]:B('iron',-10.22,p,j,.092,1.25,.067)
        B('dark',-10.92,p,10.02,.38,1.21,5.54)
        B('teal',-10.68,p,10.51,.18,1.015,4.53)
        B('brass',-10.58,p,10.56,.061,.169,2.8)
        for j in range(2):B('cream',-10.57,p+(j-.5)*.81,10.41,.089,.11,4.74)
    for i in range(24):g.cyl('oldgold',-9.27,(i-11.5)*.32,7.31,.036,1.2,8)
    for z in [6.82,7.07,7.69,7.97]:B('brass' if z==7.97 else 'iron',-9.27,0,z,.131,8,.082)
    ob=g.finish(bevel=.017)
    for y in range(-6,61,8):
        if y==-6:ob.location.y=y
        else:copy(ob,(0,y,0))
    g=Geo('Drop rail')
    for y in [*range(-9,-2), *range(3,64)]:
        g.cyl('iron',12,y,.64,.06,1.28)
        for z in [.22,.64,1.15]:g.box('brass',12,y,z,.064,1.013,.058)
    g.finish()
def build(a,air):
    roof();pillars();north();floor();clock();dress()
    # Reflections from a skylight above the main clock, with the narrow return from the facing brass.
    area('Roof strip',(1.61,26.42,11.523),(.024,30,9.762),66,0x9ec5ff,2.21,.541)
    area('Reading light',(-2.37,27.42,9.751),(-.315,30,10.1),32,0xffc88e,1.317,.256)
    from capital import land
    land()
    air((0,25,11),(105,135,71),a.density)
    air((150,280,100),(1875,1940,910),a.density*.19)
def dress():
    from fittings import bench,fern,trunk
    for x in [-8.22,8.22]:
        for y in [10,18,26,34,42,50,58]:
            ob=bench(x,y,.012,4.16)
            if x>0:ob.rotation_euler.z=pi
    for i,p in enumerate([(-8.66,14.7),(-8.66,21.67),(8.55,6.41),(8.68,21.4),(8.51,38.44),(-8.68,46),(8.61,54)]):
        fern(*p,.016,size=1.13+.24*(i%3),variant=i)
    for x,y,t in [(-7.15,11,.11),(-7.1,26.5,.96),(7.11,16.95,-.28),(7.26,24.66,-.04),(-6.73,36.44,.04),(7.38,43.07,-.05)]:
        trunk(x,y,.021,1.26,.673,.64,pick(['wood','red','merlot']),t)
        trunk(x+.089,y,.706,.84,.546,.376,'walnut',t+.173)
        trunk(x-.71,y+.659,.021,.726,.475,.524,'teal',t-.39)
    g=Geo('Copper nosing • shielded markers');B=g.box
    for y in range(-6,59,8):
        B('iron',-10.14,y,6.074,2.29,8.01,.116)
        B('oldgold',-9.004,y,6.169,.135,8.02,.189)
        for z in [6.1,6.6]:B('oldgold',-8.976,y,z,.145,8.04,.019)
        B('brass',-10.03,y,5.804,.96,4.91,1.09)
        B('jade',-9.544,y,5.804,.049,4.821,1.02)
        text('T I C K E T S' if y%24==2 else 'B A G G A G E','ivory',(-9.51,y,5.783),.5,(pi/2,0,pi/2),'GARA.TTF',.004)
    for x,y in [(-6.41,19.85),(6.7,38.7),(-6.28,47.13)]:
        B('iron',x,y,16.75,5.37,.12,.12)
        for r in [-1,1]:
            g.tube('oldgold',(x+1.75*r,y,16.7),(x+1.75*r,y,14.24),.049)
        B('brass',x,y,4.25,4.316,.26,1.53)
        B('teal',x,y-.141,4.25,4.21,.068,1.42)
        for s in [-1,1]:
            g.tube('iron',(s*1.65+x,y,4.89),(s*1.65+x,y,16.75),.037)
            B('goldline',x,y-.18,4.25+s*.593,4.06,.018,.019)
            B('goldline',x+s*1.987,y-.181,4.25,.02,.018,1.203)
        text('PIER    17' if y<30 else 'GOLD  LINE','ivory',(x,y-.187,4.39),.726,space=1.12)
        text('M E R I D I A N    •    H A V E N','frost',(x,y-.187,3.949),.141)
    for y in [6,22,38,54]:
        for side in [-1,1]:
            x=side*8.56
            g.tube('brass',(side*10.76,y,13.45),(side*7.05,y,13.45),.089)
            g.ball('brass',side*7.03,y,13.45,.157)
            for i in range(30):
                dx=(i/30-.5)*2.512;dx2=dx+2.512/30
                def v(t,h):
                    return (x+t,y-.24*sin(5.34*t+.2*h)-.053*sin(12*t)-.04*cos(t*5+h*.64),13.4-h*(5.08+.29*cos(t*2.39)))
                for j in range(8):
                    g.sheet('merlot' if i not in (1,28) else 'oldgold',[v(dx,j/8),v(dx2,j/8),v(dx2,(j+1)/8),v(dx,(j+1)/8)])
            # Embroidered compass. Traced on the folds, not a flat decal.
            for r,th in [(.87,.012),(.77,.016),(.39,.018)]:
                def flagline(t,z):
                    return (x+t,y-.24*sin(5.34*t+.2*z)-.053*sin(12*t)-.04*cos(t*5+z*.64)-.031,13.4-z*(5.08+.29*cos(t*2.39)))
                for j in range(64):
                    a=tau*j/64;b=tau*(j+1)/64
                    g.tube('brass',flagline(r*sin(a),.461+r*.188*cos(a)),flagline(r*sin(b),.461+r*.188*cos(b)),th,6)
            g.tube('oldgold',flagline(0,.116),flagline(0,.861),.061,7)
    g.finish()
    g=Geo('End of platform')
    for x in [-10.8,10.8]:
        g.box('jade',x,70,7.56,1.8,1.8,15.2)
    g.finish()
    for x in [-6,6]:
        area('Pier roof bounce',(x,31,13),(x*.72,34,1),400,0xffdda3,3,14)
