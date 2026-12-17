"""Cloud platform XVII. All measurements here are metres in the observatory's own frame."""
from metal import *
ORIGIN=(-11480.,3232.,7717.)
HEADING=-.092
def datum(rot=0):
    return MX.Rotation(HEADING-pi/2+rot,3,'Z')
def vista(x,y,z,az,pitch,mm,roll=0,ev=0):
    c=V(ORIGIN)+datum()@V((x,y,z))
    d=V((cos(az+HEADING),sin(az+HEADING),tan(pitch)))
    return tuple(c)+tuple(c+30000*d)+(mm,0,0,roll,ev)
def finish(g,base,bevel=0):
    return g.finish(bevel=bevel,parent=base)
def frame(name,at=(0,0,0),parent=None,rz=0):
    ob=bpy.data.objects.new(name,None);bpy.context.collection.objects.link(ob)
    if parent:ob.parent=parent
    ob.location=at;ob.rotation_euler.z=rz
    return ob
def landing(base):
    g=Geo('Bronze set into rain-dark limestone')
    g.box('iron',-3.5,-4.65,-.225,16,9.8,.31)
    rr=random.Random(721)
    for i in range(18):
        for j in range(13):
            g.box('floor'+str(rr.choice([0,0,0,1,2])),-11.1+i*.891,-.259-j*.732,-.048,.885,.725,.091)
    for i in range(25):
        x=-11.36+.65*i
        for y,w,h,z,m in ((.204,.096,.056,.002,'brass'),(.111,.093,.074,.012,'black'),(.004,.085,.054,.004,'steel'),(-.069,.052,.049,.004,'brass'),(-.191,.192,.051,.002,'dark')):
            g.box(m,x,y,z,.644,w,h)
        g.box('lenslight',x,-.192,.029,.116,.038,.012)
        for d in (-.243,.243):
            g.cyl('oldgold',x+d,.182,.035,.014,.011,8)
    for r,m,w in [(1.171,'brass',.025),(1.262,'gold',.008),(1.286,'brass',.019),(1.362,'oldgold',.046),(.846,'oldgold',.007),(.923,'oldgold',.012)]:
        g.rim(m,0,-1.70,.0016,r,w,.009,144)
    for j in range(96):
        a=j*tau/96;d=.084 if not j%4 else .039
        g.box('gold',1.224*cos(a),-1.70+1.224*sin(a),.001,d,.014,.006,a)
    for j in range(8):
        a=j*tau/8
        def p(u,v):return (u*cos(a)-v*sin(a),-1.7+u*sin(a)+v*cos(a),.006)
        for k in [-1,1]:
            g.sheet('brass' if k<0 else 'gold',[p(0,0),p(.23,.09*k),p(1.116 if j%2==0 else .689,0),p(.18,0)])
    finish(g,base,.0023)
def post(g,x,y,lamp=False):
    for r0,r1,z,h,m in [(.134,.132,.054,.066,'black'),(.138,.131,.097,.019,'brass'),(.114,.087,.139,.061,'steel'),(.088,.088,.198,.045,'oldgold'),(.077,.052,.506,.61,'iron'),(.067,.071,.834,.054,'brass'),(.069,.085,.885,.055,'iron'),(.083,.067,.937,.056,'oldgold'),(.075,.072,.98,.04,'iron'),(.081,.079,1.036,.071,'brass'),(.067,.058,1.092,.05,'oldgold')]:
        g.cyl(m,x,y,z,r0,h,32,'z',r1)
    for i in range(14):
        c=cos(i*tau/14);s=sin(i*tau/14)
        g.tube('oldgold',(x+c*.073,y+s*.073,.236),(x+c*.051,y+s*.051,.81),.006,7)
    for z,r in ((.113,.116),(.218,.079),(.245,.076),(.782,.064),(.917,.078),(1.01,.081),(1.097,.062)):
        g.tor('brass',x,y,z,r,.007,32)
    if lamp:
        g.cyl('iron',x,y,1.138,.063,.058,32,'z',.097)
        g.cyl('brass',x,y,1.172,.106,.021,48)
        g.cyl('lenslight',x,y,1.278,.08,.197,32)
        for i in range(8):
            a=i*tau/8
            g.cyl('black',x+.084*cos(a),y+.084*sin(a),1.276,.007,.193,10)
        g.cyl('brass',x,y,1.388,.108,.031,32)
        g.lathe('iron',(x,y,1.404),[(.121,.0),(.117,.016),(.068,.023),(.044,.042),(.022,.067),(.017,.097),(.0,.117)],32)
        g.ball('gold',x,y,1.513,.023)
    else:g.ball('brass',x,y,1.109,.063,.063,.047,24,12)
def rail(base,x,y,count,length=1.48,rot=0,lamps=4):
    anchor=frame('Balustrade',(x,y,0),base,rot)
    g=Geo('Brass newels and bronze handrail')
    for i in range(count+1):
        x=i*length;post(g,x,0,i%lamps==0 and (rot==0 or i>0))
        if i==count:break
        for z,r,m in [(1.037,.053,'brass'),(.964,.013,'oldgold'),(.281,.021,'iron'),(.599,.014,'steel')]:
            g.cyl(m,x+.5*length,0,z,r,length,24,'x')
            for k in (-1,1):
                g.cyl('oldgold',x+.5*length+k*(.5*length-.109),0,z,r*1.18,.082,24,'x')
                g.cyl('gold',x+.5*length+k*(.5*length-.164),0,z,r*1.34,.017,24,'x')
        for side in (-1,1):
            u=x+length*(side+1)*.5
            for d in (.134,.156):
                g.cyl('iron',u-side*d,0,.636,.006,.65,10)
            g.tor('oldgold',u-side*.148,0,.776,.076,.012,32,6,'y')
            g.box('brass',u-side*.148,0,.776,.046,.018,.046,0,pi/4)
        g.cyl('iron',x+.5*length,0,.148,.016,length,16,'x')
    finish(g,anchor)
def binocular(base,x,y,rot):
    root=frame('Fifteen-power stereoscope',(x,y,0),base,rot)
    g=Geo('Ribbed pedestal')
    g.lathe('iron',(0,0,0),[(.306,0),(.31,.037),(.297,.05),(.213,.055),(.18,.093),(.13,.132),(.111,.262),(.081,1.041),(.113,1.107),(.113,1.139),(.067,1.179)],48,cap=True)
    for r,z,h in [(.174,.099,.013),(.125,.145,.032),(.118,.218,.022),(.107,.515,.017),(.094,1.033,.024),(.124,1.122,.037),(.106,1.181,.051)]:
        g.cyl('brass',0,0,z,r,h,48)
    for i in range(22):
        a=tau*i/22
        g.tube('plate',(.108*cos(a),.108*sin(a),.241),(.078*cos(a),.078*sin(a),1.04),.006,8)
    for i in range(12):
        a=tau*i/12;g.cyl('oldgold',.262*cos(a),.262*sin(a),.061,.021,.017,6)
    g.box('bottle',0,0,1.218,.483,.192,.111)
    for s in (-1,1):
        g.box('brass',.214*s,0,1.366,.054,.119,.343)
        g.box('bottle',.214*s,-.06,1.371,.042,.008,.185)
        g.box('bottle',.241*s,0,1.371,.009,.082,.185)
        g.cyl('brass',.217*s,0,1.541,.092,.105,32,'x')
        g.cyl('iron',.269*s,0,1.541,.073,.058,32,'x')
        g.cyl('gold',.298*s,0,1.541,.036,.011,32,'x')
    finish(g,root,.005)
    lens=frame('Ocular pair',(0,0,1.541),root)
    lens.rotation_euler.x=-.268
    g=Geo('Coin operated distance finder')
    g.box('bottle',0,-.046,0,.367,.268,.191)
    for s in (-1,1):
        g.cyl('bottle',s*.091,-.050,.045,.096,.283,48,'y')
        g.cyl('brass',s*.091,-.051,.045,.097,.013,48,'y')
        for j in range(5):
            g.cyl('oldgold',s*.091,-.131+.014*j,.045,.098,.004,48,'y')
        g.cyl('gold',s*.091,-.184,.045,.098,.008,48,'y')
        g.cyl('iron',s*.091,-.197,.045,.083,.031,48,'y')
        g.cyl('obsidian',s*.091,-.215,.045,.065,.01,48,'y')
        g.tor('brass',s*.091,-.217,.045,.062,.009,48,8,axis='y')
    g.box('brass',0,-.189,0,.346,.016,.179)
    g.cyl('brass',0,-.143,.131,.046,.097,28,'x')
    for s in (-1,1):
        x=.098*s
        g.lathe('bottle',(x,0,0),[(.071,.056),(.079,.073),(.079,.206),(.089,.247),(.087,.26),(.082,.302)],48,'y',cap=True)
        for z,r,h,m in [(.096,.081,.031,'brass'),(.23,.084,.022,'brass'),(.272,.095,.036,'gold'),(.298,.095,.025,'oldgold'),(.31,.076,.007,'obsidian')]:
            g.cyl(m,x,z,0,r,h,48,'y')
        x=s*.082
        for z,r,h,m in [(-.221,.052,.066,'iron'),(-.258,.053,.014,'brass'),(-.28,.049,.03,'rubber'),(-.301,.036,.004,'obsidian')]:
            g.cyl(m,x,z,.038,r,h,40,'y')
        g.tor('iron',x,-.294,.038,.045,.014,48,9,'y')
        g.tube('brass',(.113*s,.033,-.07),(.178*s,-.108,-.146),.019,16)
        g.tube('walnut',(.178*s,-.107,-.146),(.191*s,-.283,-.162),.027,16)
        g.ball('oldgold',.191*s,-.283,-.162,.029)
    finish(g,lens,.008)
    crest=text('XVII','brass',(0,-.1,1.216),.097,space=1.126,depth=.002)
    crest.parent=root
def build_deck(a):
    surface('bottle',0x10302e,.293,.48,'~',31.,.0019,.13,Coat_Weight=.38,Coat_Roughness=.147)
    surface('lenslight',0xffbd5e,.31,.12,glow=3.4).cycles.emission_sampling='NONE'
    base=frame('First Light • platform seventeen',ORIGIN,rz=HEADING-pi/2)
    landing(base)
    if a.sphere:
        from pavilion import extend
        extend(base)
    rail(base,-1.593,.074,6,1.539,pi)
    rail(base,2.839,.074,2,.787,0,2)
    binocular(base,-1.615,-.568,-.58)
    area('Overhead skylight',(-.48,-1.161,2.93),(0,.31,.74),26.,0xffddac,2.73,.34).parent=base
    area('Platform reflection',(-2.331,-2.419,.486),(-1.41,.37,1),11.,0xffb652,1.1,.33).parent=base
