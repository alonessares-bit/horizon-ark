"""Second unit: dolly-scale wall components. The close-pass gets a real air-side apron,
heat exchangers, four inhabited floors, cable guides, bayonet shims and hatch lights."""
from metal import *
def parure():
    surface('umber',0x565b5f,.426,.711,'rusty_metal_02',.0444,.308,.182)
    surface('verdi',0x265765,.286,.552,'rusty_metal_02',.0268,.743,.211)
    surface('alabaster',0xb8ac98,.451,.271,'old_sandstone_02',.022,.316,.237)
    surface('carved',0x8e714e,.413,.807,'rusty_metal_02',.0671,.34,.211)
    surface('cinder',0x272426,.534,.426,'concrete_wall_007',.084,.351,.16)
    surface('throat',0x111e28,.314,.79,'concrete_wall_007',.137,.08,.157,Coat_Weight=.286)
    surface('smoked',0x144c60,.164,.731,'~',.082,.043,.117,Coat_Weight=.862)
    for k,c,l in [('neonwhite',0xbfeaff,2.783),('nightrail',0xf6a84d,3.96),('neongold',0xffd99f,1.263),('brake',0xf54321,7.31)]:
        surface(k,c,glow=l).cycles.emission_sampling='NONE'
def clock(g,x,y,z,r,N=96):
    # Local coords reverse X, clock is watched from the centre of the basin.
    B=g.box;T=g.tube;M=g.beam;R=g.rim;C=g.cyl;D=g.tor
    rr=random.Random(166)
    for m,d,b,s in [('throat',.089,1.069,.009),('carved',.088,1.119,.012),('verdi',.107,1.131,.007),('umber',.017,1.113,.021),('nightrail',.083,1.093,.004),('brun',.091,.957,.012),('oldgold',.136,.91,.013),('cinder',.134,.812,.031),('carved',.171,.759,.033),('radial',.216,.726,.008),('alabaster',.156,.629,.021),('carved',.197,.562,.044),('neongold',.216,.511,.003),('umber',.249,.237,.061),('aurum',.288,.288,.007),('verdi',.347,.198,.039),('neonwhite',.381,.184,.007)]:
        D(m,x-r*d,y,z,b*r,s*r,136,7,'x')
    C('blueglass',x-.36*r,y,z,.186*r,.086*r,72,'x')
    C('throat',x-.412*r,y,z,.177*r,.033*r,72,'x')
    C('neongold',x-.42*r,y,z,.157*r,.025*r,72,'x')
    # Electroplated centre, nested optical port
    g.ball('smoked',x-.428*r,y,z,.093*r,.146*r,.146*r,61,24)
    for i in range(6):
        q=i*.219
        D('fret',x-(.425+.093*sin(q))*r,y,z,.148*r*cos(q),r*.004,56,5,'x')
    for j in range(N):
        t=tau*j/N
        def p(w,u,h=0):return (x-u*r,y+r*w*cos(t+h),z+r*w*sin(t+h))
        def panel(m,w,u,a,b,d,off=0):B(m,*p(w,u,off),a*r,b*r,d*r,0,0,t+off)
        if not j%2:
            panel('throat',.49,.204,.042,.499,.021)
            panel('alabaster' if j%4 else 'verdi',.485,.235,.036,.451,.017)
            panel('nightrail' if not j%6 else 'aurum',.476,.258,.009,.266,.006)
            C('carved',*p(.655,.251),.013*r,.052*r,8,'x')
            C('umber',*p(.655,.282),.008*r,.021*r,8,'x')
            M('verdi',p(.69,.192),p(.923,.14,.059),.01*r,.019*r,(1,0,0))
            M('umber',p(.292,.217),p(.516,.219,.071),.017*r,.021*r,(1,0,0))
            M('fret',p(.37,.219),p(.565,.221,-.081),.009*r,.013*r,(1,0,0))
            M('carved',p(.183,.422),p(.322,.268),.019*r,.008*r,(1,0,0))
        m=rr.choice(['umber','verdi','throat','fret','rib'])
        panel(m,.964,.162,.038,.116,.044)
        panel('throat',.972,.189,.016,.076,.041)
        panel('neongold' if j%3!=0 else 'brake',.964,.196,.008,.034,.007)
        panel('cinder',.746,.182,.027,.063,.028)
        panel('verdi' if j%3 else 'fret',1.073,.063,.094,.157,.021)
        C('umber',*p(.735,.231),.009*r,.017*r,9,'x')
        C('oldgold',*p(.291,.294),.006*r,.012*r,7,'x')
        if not j%8:
            panel('ferric',1.041,.129,.083,.196,.057)
            panel('carved',1.076,.174,.036,.151,.048)
            panel('neonwhite',1.105,.201,.012,.048,.015)
            M('carved',p(1.,.154),p(.967,.221,.073),r*.021)
            M('umber',p(1.,.154),p(.967,.216,-.074),r*.018)
        for i in range(3):
            a=t+(i-1)*.019
            B('carved' if i else 'throat',*p(.893,.138,(i-1)*.019),.041*r,.082*r,.008*r,0,0,a)
            B('radial' if i==2 else 'gold',*p(.632,.196,(i-1)*.019),.03*r,.019*r,.004*r,0,0,a)
def modules(g,x,y,z,r,top=True):
    B=g.box;T=g.tube;M=g.beam;C=g.cyl;rr=random.Random(int(z*13))
    # The crown has four occupied levels at a module of 4.13 m.
    for j in range(8):
        a=.18+j*.089
        b=1.239 if j>1 and j<7 else 1.372
        C('cinder' if j%3 else 'carved',x,y,z+r*a,r*b,r*.021,96)
        C('alabaster' if j%3 else 'verdi',x,y,z+r*(a+.014),r*(b+.014),r*.012,96)
        if j%2:g.tor('neongold',x,y,z+r*(a+.024),r*(b+.011),r*.006,96,5)
    for j in range(192):
        t=tau*j/192
        def p(a,b,off=0):return (x+r*b*cos(t+off),y+r*b*sin(t+off),z+r*a)
        def box(m,a,b,u,v,w,off=0):B(m,*p(a,b,off),r*u,r*v,r*w,t+off)
        m=rr.choice(['carved','umber','alabaster','brun','ferric'])
        box(m,.49,1.237,.013,.009,.641)
        if not j%3:
            box('carved',.517,1.287,.075,.024,.682)
            box('alabaster',.473,1.337,.041,.01,.538)
            box('fret',.366,1.375,.043,.013,.427)
            M('verdi',p(.164,1.418),p(-.411,1.031),r*.043,r*.061)
            M('carved',p(.175,1.448),p(-.245,1.184),r*.023,r*.036)
            M('umber',p(.895,1.337),p(1.314,.997),r*.033,r*.062)
            box('throat',.892,1.299,.233,.074,.148)
            box('fret',.865,1.422,.014,.042,.073)
            box('neongold',.866,1.441,.017,.013,.048)
        for i in range(6):
            h=.226+i*.091
            box(rr.choice(['smoked','smoked','throat','verdi']),h,1.211,.014,.032,.079)
            if rr.random()>.54:
                box(rr.choice(['neongold','nightrail','umber','smoked']),h+.012,1.219,.011,.023,.012)
        if j%12==0:
            C('verdi',*p(.98,1.311),r*.069,r*.298,9)
            C('carved',*p(1.291,1.311),r*.043,r*.336,9,'z',r*.007)
            C('brake',*p(1.473,1.311),r*.012,r*.03,8)
    for j in range(19):
        u=.092*j-.391;rad=.976
        C('throat' if j%4 else 'ferric',x,y,z+r*(u-1.13),r*(rad-.052),r*.016,80)
        if j%2: C('fret',x,y,z+r*(u-1.139),r*(rad-.043),r*.009,80)
    for j in range(60):
        t=j*tau/60
        B('umber',x+r*.882*cos(t),y+r*.882*sin(t),z-1.981*r,.066*r,.045*r,3.13*r,t)
        B('verdi' if j%3 else 'fret',x+r*.953*cos(t),y+r*.953*sin(t),z-3.171*r,.083*r,.021*r,5.197*r,t)
        for h in range(18):
            if rr.random()<.35:continue
            B('radial' if j%5 else 'bluewire',x+r*.938*cos(t),y+r*.938*sin(t),z-r*(2.17+h*.263),.019*r,.018*r,.044*r,t)
    for a,b in [(.117,1.384),(.901,1.377),(-1.875,.91),(-2.942,.923)]:
        for ht,th in [(.03,.007),(.048,.004),(.061,.004)]:
            g.tor('umber',x,y,z+r*(a+ht),r*b,r*th,104,4)
        for j in range(96):
            t=j*tau/96
            B('fret',x+r*b*cos(t),y+r*b*sin(t),z+r*(a+.025),.009*r,.009*r,.086*r,t)
    if top:clock(g,x-1.266*r,y,z-.874*r,r*.661,72)
def lock_crown():
    from locks import A,W
    from basilica import X,Y
    parure();g=Geo('Interlocking towers • near west')
    clock(g,A-182,0,2208,126)
    rr=random.Random(71622)
    B=g.box;T=g.tube;M=g.beam;C=g.cyl
    for s in [1,-1]:
        modules(g,A,216*s,1968,99)
        modules(g,A-122,295*s,1106,58)
        for i in range(131):
            y=(47+1.96*i)*s
            z=2282+rr.uniform(7,45)
            w=rr.uniform(5,30);x=rr.uniform(-117,30)
            B(rr.choice(['verdi','cinder','umber','carved','blueglass']),A+x,y,z-22,w,rr.uniform(2,18),44)
            if not i%3:
                B('rib',A+x-1,y,z+3,w*.231,4,8)
                C('fret',A+x-4,y,z+11,1,19,6)
                C('brake',A+x-4,y,z+21,.61,1.31,6)
        for z,h,w,x in [(2281,5,18,116),(2274,4,12,149),(2260,3,23,141),(2253,7,25,133),(2243,3,31,152),(2140,9,21,123),(2126,8,14,136),(2113,2,22,126)]:
            B('verdi' if z%2==0 else 'umber',A-x,s*181,z,w,362,h)
            B('neongold' if z in [2281,2126] else 'fret',A-x-w*.5,s*181,z,1.211,358,.713)
        for i in range(46):
            y=s*(31+i*7)
            B('throat',A-149,y,2197,11,3.1,81)
            B(rr.choice(['carved','alabaster','verdi']),A-166,y,2197,20,.86,82)
            B('ferric',A-165,y,2263,23,1.721,34)
            B('umber',A-132,y,2140,36,1.32,42)
            for k in range(12):
                if rr.random()>.66:
                    B(rr.choice(['carved','nightrail','throat','smoked']),A-172,y+2,2166+6*k,5.5,1.41,2.9)
            M('umber',(A-170,y,2246),(A-95,y,2298),2.94,1.16)
            if i%4==0:
                C('fret',A-149,y,2296,3.61,33,10)
                C('brake',A-149,y,2318,1.41,11,8)
        for i in range(93):
            z=310+19.38*i
            for j in range(3):
                B(rr.choice(['throat','verdi','umber']),A-21,103*s+s*j*11,z,98,1.29,3.661)
            B('umber',A-36,87*s,z+4,68,21,4)
            B('carved' if i%6 else 'alabaster',A-75,83*s,z,28,18,12.181)
            B('nightrail' if i%11 else 'bluewire',A-91,84*s,z,4,7,2)
            B('carved',A-3,s*69,z,36,25,2.41)
            M('brun',(A-33,98*s,z+19),(A-124,146*s,z-29),4.91)
            M('fret',(A-33,96*s,z+24),(A-113,146*s,z-22),2.37)
        for j in range(6):
            x=A+19-j*9
            T('umber' if j%3 else 'brun',(x,88.3*s,0),(x,88.3*s,2144),4.38)
            T('fret' if j%2 else 'verdi',(x-5,58.1*s,0),(x-5,58.1*s,2144),2.76,9)
            T('bluewire' if not j%4 else 'radial',(x-5,55.3*s,0),(x-5,55.3*s,2144),.62,7)
    ob=g.finish();ob.location=(X,Y,0);ob.rotation_euler.z=pi
def orbiting_dials():
    from locks import A
    from basilica import X,Y
    # The moving arcs run just clear of the brass face.
    for j in (0,1,-1):
        r=126 if j==0 else 99*.661
        x=X-A+(182 if not j else 1.266*99);y=Y+j*216;z=2208 if not j else 1968-.874*99
        g=Geo('Eclipse ring')
        for i in range(3):
            t=i*tau/3
            for b,th,d,m,span in [(.808,.013,.244,'carved',1.5),(.832,.01,.254,'oldgold',1.488),(.811,.005,.267,'neongold',.891),(.838,.004,.279,'neonwhite',.283)]:
                g.tor(m,x+d*r,y,z,b*r,th*r,48,6,'x',span,t)
            g.ball('carved',x+.277*r,y+r*.807*cos(t+.04),z+r*.807*sin(t+.04),.042*r,n=26,k=12)
            g.ball('neongold',x+.308*r,y+r*.807*cos(t+.04),z+r*.807*sin(t+.04),.024*r,n=22,k=12)
        ob=g.finish(origin=(x,y,z))
        ob.driver_add('rotation_euler',0).driver.expression=f'{.0121 if j==0 else -.0147}*(frame-170)+{.47*j}'
