"""Florist's street cart and morning papers. All stock is instanced from individual rosettes."""
from metal import *
from supper import bloom
def roses():
    rr=random.Random(725)
    units=[]
    for k in range(5):
        g=Geo('Bouquet • '+str(k))
        for j in range(15):
            a=j*2.39996+rr.uniform(-.085,.085);c=cos(a);s=sin(a)
            h=.572-.127*(j/14)**.87+rr.uniform(-.037,.047)
            r=.052*(j+.3)**.505
            p=V((r*c,r*s,h));co=V((0,0,.11))
            n=V((c,s,0));t=V((-s,c,0))
            g.tube('bloomleaf',co,p,.004,5)
            for i in range(2):
                u=co.lerp(p,.52+.125*i)
                end=u+n*rr.uniform(.091,.167)+t*rr.uniform(-.09,.09)+V((0,0,rr.uniform(-.117,.136)))
                mid=u.lerp(end,.53)+V((0,0,.027))
                g.sheet('bloomleaf',[u,mid-t*.042,end,mid])
                g.sheet('bloomleaf',[u,mid,end,mid+t*.042])
                g.tube('bloomleaf',u,mid,.0037,4)
            color=rr.choice([[1,5,0],[2,2,3],[6,2,6],[3,3,2],[5,4,1]][k])
            bloom(g,p,n*(r*2.11)+V((0,0,.74)),rr.uniform(.052,.081),color,False,rr.random()*6)
        g.lathe('dark' if k==0 else 'fret',(0,0,0),[(.119,0),(.124,.009),(.121,.023),(.156,.284),(.162,.294),(.165,.312),(.153,.318),(.15,.311),(.141,.27)],26,cap=True)
        for z,r in [(.048,.124),(.061,.126),(.246,.153),(.277,.159),(.311,.164)]:g.tor('brass',0,0,z,r,.004,29,5)
        g.cyl('ink',0,0,.273,.154,.014,24)
        units.append(g.finish())
    return units
def florist():
    units=roses()
    g=Geo('Tidal florist • cast iron cart');B=g.box;C=g.cyl;T=g.tube;M=g.beam
    x=-5.56;y=128.349
    B('walnut',x,y,.419,1.642,4.852,.762)
    for i in range(53):
        Y=y+(i-26)*.091
        B('pine',x+.836,Y,.428,.045,.082,.531)
    for z,w,h,m in [(.144,1.76,.053,'brass'),(.735,1.771,.074,'oldgold'),(.829,1.86,.147,'wood'),(.893,1.882,.023,'brass')]:
        B(m,x,y,z,w,4.932,h)
    for s in [-1,1]:
        Y=y+s*2.246
        for X in [x-.782,x+.764]:
            C('jade',X,Y,1.78,.049,3.561,14)
            for h in [.191,.751,1.785,2.761,3.117]:C('oldgold',X,Y,h,.067,.093,14)
            M('brass',(X,Y,2.397),(X,Y-s*.596,3.174),.074)
        B('pine',x,Y+s*.214,.48,1.62,.076,.492)
        B('brass',x,Y+s*.259,.48,1.547,.031,.448)
        B('pine',x,Y+s*.291,.48,1.482,.032,.403)
        B('pine',x,Y+s*.047,2.947,1.913,.163,.492)
        for z in [2.736,3.154]:B('brass',x,Y+s*.124,z,1.894,.071,.041)
        text('F L E U R S','scribe',(x,Y+s*.142,2.923),.272,(pi/2,0,pi if s>0 else 0),'GARA.TTF')
        g.tor('iron',x+.934,y+s*1.97,.468,.441,.046,54,8,'x')
        g.tor('brass',x+.934,y+s*1.97,.468,.409,.016,54,6,'x')
        for i in range(18):
            a=tau*i/18
            T('brass',(x+.934,y+s*1.97,.468),(x+.934,y+s*1.97+.414*cos(a),.468+.414*sin(a)),.011,6)
        C('oldgold',x+.92,y+s*1.97,.468,.071,.293,18,'x')
    B('oldgold',x+1.369,y,2.966,.213,4.871,.628)
    B('pine',x+1.487,y,2.966,.091,4.772,.557)
    text('花  汐','scribe',(x+1.564,y,2.976),.454,(pi/2,0,pi/2),'STSONG.TTF',depth=.006)
    for s,t in [(-1,'F L E U R S'),(1,'D U   P O R T')]:text(t,'ivory',(x+1.564,y+s*1.51,2.961),.183,(pi/2,0,pi/2),'GARA.TTF',depth=.004)
    for i in range(30):
        yy=y-2.551+.172*(i+.5)
        col='moss' if i%3 else 'linen'
        for s in [-1,1]:
            B(col,x+.67*s,yy,3.421,1.443,.173,.053,0,.292*s)
            B(col,x+s*1.34,yy,3.104,.051,.176,.203)
            C(col,x+s*1.34,yy,3.012,.083,.049,10,'x')
        if i%3==0:g.ball('warm',x+1.37,yy,3.15,.038,n=9,k=5)
    for j in range(-4,5):
        Y=y+j*.517
        C('brass',x+.268,Y,2.908,.018,.833,8)
        g.ball('bulb',x+.268,Y,2.489,.079,.079,.112)
        if abs(j)%2==0:
            C('oldgold',x+.241,Y,2.601,.183,.184,20,'z',.052)
            point((x+.283,Y,2.391),3.2,0xffb066,.137)
    g.finish(bevel=.006)
    g=Geo('Rose tiers');B=g.box
    rr=random.Random(355)
    used=set()
    for j,dx,h in [(0,.627,.911),(1,.035,1.193),(2,-.523,1.547),(3,1.324,.172),(4,1.901,.026)]:
        if j in [1,2,3]:
            B('wood',x+dx,y,h-.029,.519,4.414,.051)
            B('oldgold',x+dx+.256,y,h-.014,.042,4.51,.042)
            for s in [-1,1]:B('pine',x+dx,y+s*1.78,h*.5,.472,.053,h-.033)
        for i in range(-4,5):
            if j>=3 and (i==0 or abs(i)>3):continue
            k=(i+2*j+(1 if i>1 else 0))%5
            o=units[k] if k not in used else copy(units[k])
            used.add(k)
            o.location=(x+dx+rr.uniform(-.034,.034),y+i*.478+rr.uniform(-.071,.071),h)
            o.rotation_euler.z=rr.uniform(-pi,pi)
            o.scale=(rr.uniform(.714,1.119),)*3
    for i,c in enumerate(['ROSE','ALBA','TEA','MOSS','GALLICA']):
        Y=y+(i-2)*.877
        B('oldgold',x+.914,Y,.488,.094,.651,.343)
        B('black',x+.967,Y,.488,.047,.62,.304)
        text(c,'paper',(x+1.016,Y,.49),.118,(pi/2,0,pi/2),'GARA.TTF',depth=.003,space=1.471)
    from rainwork import scatter
    scatter(g,x,y)
    g.finish()
    area('Flowers',(x+1.033,y,2.533),(x+.173,y,1.033),57,0xffd899,3.7,.294)
    area('Petal rims',(x-1.136,y+.955,2.483),(x+.073,y,1.297),36,0xffb973,2.14,.344)
    area('Cobalt bounce',(x+2.22,y-1.237,2.941),(x+.443,y-.417,.524),18,0xaccff4,1.742)
    area('Gilded letters',(x+2.284,y-1.071,3.277),(x+.723,y,2.56),9.82,0xfec891,2.65,.418)
def cycle():
    g=Geo('Telegram bicycle • brass and rubber');T=g.tube;C=g.cyl;B=g.box
    for s in [-1,1]:
        X=.587*s
        for r,w,m in [(.327,.023,'rubber'),(.302,.012,'nickel'),(.297,.006,'oldgold')]:g.tor(m,X,0,.351,r,w,52,7,'y')
        C('oldgold',X,0,.351,.037,.137,18,'y')
        for j in range(30):
            t=tau*j/30
            T('nickel',(X,.036*(1 if j%2 else -1),.351),(X+.298*cos(t),0,.351+.298*sin(t)),.0026,4)
        T('merlot',(X,s*.046,.351),(.452,s*.016,.865) if s>0 else (-.119,0,.815),.018)
    for p,q in [((-.58,0,.351),(0,0,.302)),((-.12,0,.821),(.448,0,.835)),((.448,0,.835),(0,0,.302)),((0,0,.302),(-.139,0,.918))]:
        T('red',p,q,.024,12)
    T('nickel',(.427,0,.841),(.429,0,1.032),.019)
    T('nickel',(.427,-.281,1.046),(.427,.281,1.046),.017)
    g.ball('walnut',-.162,0,.911,.153,.078,.045)
    g.tor('steel',0,0,.302,.127,.013,24,6,'y')
    for s in [-1,1]:
        T('steel',(0,s*.11,.302),(s*.109,s*.11,.224),.01)
        B('black',s*.109,s*.156,.224,.074,.122,.02)
        T('walnut',(.427,s*.268,1.052),(.281,s*.268,1.105),.022)
        T('black',(.817,s*.081,1.08),(.587,s*.061,.351),.012)
    for i in range(11):B('wood',.744,0,.862+i*.021,.316,.411,.015)
    for s in [-1,1]:
        for q in [-1,1]:B('brass',.744+s*.147,q*.204,.971,.021,.019,.256)
    B('oldgold',.739,0,1.092,.321,.413,.023)
    B('dark',.739,0,1.103,.289,.381,.015)
    ob=g.finish()
    ob.location=(-3.312,125.423,.036)
    ob.rotation_euler=(.097,.0,-1.23)
def displays():
    florist();cycle()
    area('Evening wash',(0,119.76,15.56),(0,136.811,1),1943,0x7da3ff,10.4,13)
    area('Blue hour',(0,93.661,14.89),(0,107.128,2),2068,0x7195e6,8.441,12.6)
