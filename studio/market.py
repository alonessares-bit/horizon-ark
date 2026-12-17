"""First rain over South Quay. Linen blinds, florist, book shop and the public arcade."""
from metal import *
import capital
from atmosphere import heavens,vapor,bounce
from fittings import bench,trunk,fern
import supper
shops=[
 ('潮汐书店','TIDE BOOKS','teal'),('初霁','TEA HOUSE','olive'),('南岬','SOUTH CAPE','wine'),('星图局','CARTOGRAPHY','navy'),('拾光','DARK ROOM','merlot'),('迴声','RECORDS','teal'),('长庚','EVENING STAR','navy'),('云幕','CIRRUS','olive'),('港口邮局','PORT POST','red'),('花汐','FLEURS','pine'),
 ('燧石','FIRESTONE','teal'),('金线','GOLD LINE','wine'),('暮潮','THE EBB','merlot'),('潮汐','THE EBB','navy'),('孤帆','SAIL MAKER','olive'),('白垩港','ALABASTER','navy'),('虹茶','TEA SALON','olive'),('晚照','SUNDOWN','merlot'),('云海','CLOUD SEA','pine'),('极冠','POLARIS','teal')]
def palette():
    import basilica
    basilica.palette();supper.recipes()
    for m,c in [('wine',0x64212b),('olive',0x424426),('navy',0x20354f),('pine',0x125344)]:
        surface(m,c,.367,0,'~',9.72,.018,.164,Coat_Weight=.28)
    for m,c in [('linen',0xbda47c),('garnet',0x68171c),('moss',0x234033),('taupe',0x50422f)]:
        surface(m,c,.602,0,'~',57,.035,.13,Sheen_Weight=.42)
    for i,c in enumerate([0x291715,0x243336,0x603222,0x3f3434,0x4f2124,0x614339]):surface('spine'+str(i),c,.467,0,'~',64,.003,.19)
    for i in range(5):
        m=surface('rain'+str(i),0x35393d,.224+i*.061,0,'concrete_wall_007',.616,.0221,.209,Coat_Weight=.34,Coat_Roughness=.173)
        n=m.node_tree;b=n.nodes.get('Principled BSDF')
        tc=node(n,'TexCoord');f=node(n,'TexNoise');link(n,tc,f,'Object');f.inputs['Scale'].default_value=.674;f.inputs['Roughness'].default_value=.597;f.inputs['Detail'].default_value=6.78
        v=node(n,'MapRange')
        for j,w in enumerate([.47,.618,.014,.291]):v.inputs[j+1].default_value=w
        link(n,f,v);link(n,v,b,0,'Coat Roughness');b.inputs['Coat Weight'].default_value=.717;b.inputs['Coat IOR'].default_value=1.337
    surface('tram',0x183536,.252,0,'~',5,.012,.173,Coat_Weight=.65)
    for i,c in enumerate([0xd68535,0xffc481,0xbc773e]):surface('back'+str(i),c,.66,glow=.774)
    surface('scribe',0xffdda2,.279,.45,glow=1.52)
    surface('bulb',0xffce85,.312,glow=9.82)
    surface('tramglass',0x172a3c,.136,.39,'~',.771,.026,.096,Coat_Weight=.641,Coat_Roughness=.087)
    thin('vitreous',0xf2f6ff,.071,.029)
def patch():
    for ob in list(bpy.data.objects):
        if ob.type=='FONT' and ob.data.body[:1]=='0' and ob.location.z>8:bpy.data.objects.remove(ob,do_unlink=True)
        elif ob.type=='FONT' and ob.data.body=='M E R I D I A N' and ob.location.z<9:bpy.data.objects.remove(ob,do_unlink=True)
        elif ob.type=='MESH' and ob.name.startswith(('Street • paving','Old Meridian •')):
            for i,m in enumerate(ob.data.materials):
                if m.name.startswith('floor'):ob.data.materials[i]=mats['rain'+m.name[-1]]
                if m.name=='lamp':ob.data.materials[i]=mats['bulb']
                if m.name=='frost':ob.data.materials[i]=mats['back1']
def shelves(kind,seed):
    rr=random.Random(seed+8135)
    g=Geo('Cases • '+kind);B=g.box;C=g.cyl
    for i in range(4):
        y=.284;z=.791+i*.468
        B('walnut',0,y,z,1.686,.459,.044)
        B('oldgold',0,.026,z,1.671,.021,.014)
        B('goldline',0,.074,z-.029,1.544,.021,.034)
        if i==3:continue
        if kind=='books':
            u=-.796
            while u<.729:
                w=rr.uniform(.039,.102);h=rr.uniform(.199,.371);f=rr.uniform(.089,.213)
                B('spine'+str(rr.randrange(6)),u+w*.5,f+.117,z+.023+h*.5,w-.002,.231,h)
                for a in [.23,.7]:B('oldgold' if rr.random()<.66 else 'paper',u+w*.5,f-.002,z+.023+a*h,w*.846,.008,.013)
                u+=w
        elif kind=='bottles':
            for j in range(-6,7):
                if rr.random()>.83:continue
                supper.bottle(g,j*.116,.176+rr.uniform(-.056,.121),z+.025,rr.uniform(.038,.056),rr.uniform(.2,.383),rr.randrange(3),12)
        elif kind=='jars':
            for j in range(-3,4):
                x=j*.23
                a=rr.uniform(.2,.369)
                C(rr.choice(['jade','wine','red','blueglass' if 'blueglass' in mats else 'navy','tram']),x,.21,z+.023+a*.5,.095,a,20)
                for h in [.032,.056,a-.017,a+.032]:C('brass',x,.21,z+h,.098,.014,20)
                C('paper',x,.21,z+.023+a*.5,.0957,a*.414,20)
                C('merlot',x,.112,z+.023+a*.5,.036,.007,14,'y')
        else:
            for j in range(-2,3):
                X=j*.31
                B(rr.choice(['oldgold','pine','cream','cherry']),X,.19,z+.211,.271,.126,.364)
                B(rr.choice(['olive','wine','navy']),X,.121,z+.211,.253,.05,.332)
                C('dusty',X,.09,z+.246,.081,.018,14,'y')
    return g.finish()
def sign(x,y,z,c,side=0,large=False):
    name,sub,m=c
    g=Geo('Enamel • '+sub)
    w,h=(5.772,1.31) if large else (3.16,2.9)
    B=g.box
    for t,dh,r,col in [(0,0,.177,'brass'),(-.073,-.022,.137,m),(-.156,-.122,.084,'oldgold'),(-.242,-.21,.036,m)]:
        B(col,0,r,z,w+t,.048,h+dh)
    for sx in [-1,1]:
        for sy in [-1,1]:
            g.cyl('gold',sx*(w*.5-.182),.009,z+sy*(h*.5-.147),.04,.026,12,'y')
    for i in [-1,1]:
        B('oldgold',i*(w*.5-.563),-.005,z-.136 if not large else z+.052,.472,.023,.033)
        B('brass',i*(w*.5-.791),-.012,z-.136 if not large else z+.052,.112,.023,.112,0,pi/4)
    k=g.finish(bevel=.007);k.location=(x,y,0);k.rotation_euler.z=side*pi/2
    sz=.749 if large else (.86 if len(name)<3 else .568)
    o=text(' '.join(name),'scribe',(0,-.002,z+(.143 if large else .32)),sz,face='STSONG.TTF',depth=.011,space=1.021 if len(name)<4 else .92,limit=w-.396)
    o.parent=k
    t=text(' '.join(sub),'ivory',(0,-.009,z-(.339 if large else .673)),.207 if large else .229,face='GARA.TTF',depth=.007,limit=w-.447)
    t.parent=k
    if not large:
        for s in [-1,1]:
            g.box('oldgold',0,0,z+s*1.024,1.32,.05,.031)
            g.box('brass',0,0,z+s*1.024,.132,.071,.132,0,pi/4)
        g.finish().parent=k
def shopfronts():
    rr=random.Random(393)
    cases={label:[shelves(label,i) for i in range(2)] for label in ['books','bottles','jars','folio']}
    used=set()
    for side in (-1,1):
        for j in range(12):
            if j in (5,8):continue
            X=8.913*side;Y=94+16*j
            place=j%10+(10 if side==1 else 0)
            entry=shops[place]
            if j==2 and side==-1:entry=shops[9]
            if j==4 and side==-1:entry=shops[3]
            sign(side*8.41,Y+2.81,8.934,entry)
            if Y>214:continue
            name,sub,m=entry
            if side==1 and j in (2,3):continue
            sign(side*7.731,Y,3.559,entry,-side,True)
            g=Geo('Enfilade • '+name);B=g.box;T=g.tube;C=g.cyl
            B('walnut',side*9.11,Y,.361,1.136,15.89,.719)
            B('oldgold',side*8.407,Y,.143,.176,15.97,.181)
            B('brass',side*8.424,Y,.691,.116,15.972,.061)
            B('back'+str(j%3),side*9.481,Y,1.901,.163,15.921,2.731)
            B(m,side*8.673,Y,3.47,1.357,15.91,1.432)
            for k in range(-4,5):
                y=Y+1.751*k
                B('oldgold',side*8.546,y-.889,1.614,.138,.106,2.64)
                B('walnut',side*8.552,y+.861,1.779,.31,.122,2.81)
                B('brass',side*8.416,y+.856,1.798,.061,.065,2.761)
                for z in [.292,.539,2.656,2.794,4.027]:B('oldgold',side*8.419,y,z,.1,1.749,.087)
                B('vitreous',side*8.541,y,1.692,.031,1.71,1.95)
                if k==0:
                    B(m,side*8.641,y,1.397,.152,1.667,2.599)
                    for s in [-1,1]:
                        B('tramglass',side*8.502,y+s*.407,1.795,.083,.66,1.413)
                        B('brass',side*8.361,y+s*.106,1.265,.114,.057,.511)
                else:
                    typ=['books','jars','folio','books','folio','bottles','jars','folio','books','bottles'][place%10]
                    k0=rr.randrange(2);ID=typ+str(k0)
                    o=cases[typ][k0]
                    if ID in used:o=copy(o)
                    used.add(ID)
                    o.location=(side*8.602,y,0);o.rotation_euler.z=-side*pi/2
                for q in range(4):B('fret',side*8.49,y+(q-1.5)*.414,2.438,.162,.039,.422)
                B('back1',side*8.605,y,2.476,.067,1.601,.31)
            for y in (Y-5.263,Y+5.263):
                B('gold',side*7.962,y,3.461,.215,3.83,.551)
                B(m,side*7.804,y,3.461,.093,3.72,.511)
                text(sub,'ivory',(side*7.725,y,3.476),.287,(pi/2,0,-side*pi/2),'GARA.TTF',depth=.006,space=1.361,limit=3.314)
            # Linen awnings with scalloped valances and thin copper bracing.
            for k in range(44):
                y=Y-7.96+k*.3618
                col=('garnet' if side<0 else 'moss') if k%4<3 else 'linen'
                B(col,side*7.371,y+.181,4.169,2.461,.364,.041,0,-side*.338)
                for h in range(5):
                    v=(h+.5)/5;d=.235+.106*sin(pi*v)
                    B(col,side*6.194,y+.07236*(h+.5),3.803-d*.5,.057,.074,d)
                if not k%4:T('oldgold',(side*8.531,y,4.496),(side*6.18,y,3.701),.038,7)
            C('brass',side*6.211,Y,3.753,.053,15.927,12,'y')
            for k in [-2,0,2]:
                y=Y+k*2.678
                T('brass',(side*8.34,y,2.834),(side*6.2,y,3.712),.047)
            g.finish()
            for k in [-1,1]:
                for z in [.791,1.257,1.728]:
                    area('Shelf light',(side*8.592,Y+k*3.851,z+.394),(side*8.956,Y+k*3.851,z+.192),38,0xffd693,7.31,.132)
            area('Sign overhead',(side*6.343,Y,3.551),(side*8.513,Y,2.47),128,0xebc693,11.481,.253)
            area('Shop wash',(side*6.557,Y,3.584),(side*5.111,Y,.16),151,0xffc187,1.563,11.264)
    for label,ls in cases.items():
        for i,o in enumerate(ls):
            if label+str(i) not in used:o.hide_render=True
def festive():
    g=Geo('Catenaries • rain district')
    B=g.box;T=g.tube;C=g.cyl
    for j in range(17):
        y=92.981+j*7.972
        def p(t):
            return (18.451*(t-.5),y+.37*sin(t*pi*2.74+j),7.81+8.51*(t-.5)**2+.467*sin(j))
        for k in range(44):
            a=p(k/44);b=p((k+1)/44)
            T('black',a,b,.0184,5)
            if k%2==0:
                x,Y,z=a
                C('oldgold',x,Y,z-.067,.049,.129,8)
                g.ball('warm',x,Y,z-.188,.063,.063,.101,n=7,k=5)
        if j%2==0 and j!=2:
            for k in [-1,0,1]:
                x,Y,z=p(.5+.187*k)
                C('black',x,Y,z-.43,.035,.886,10)
                C('bulb',x,Y,z-1.249,.21,.886,14)
                for h in [-.75,-.841,-1.638,-1.724]:C('brass',x,Y,z+h,.263,.081,14)
                C('oldgold',x,Y,z-1.844,.184,.254,13,'z',.118)
    g.finish()
    # Portico at the diversion. The bilingual enamel is part of the arch.
    g=Geo('Galleria • entrance')
    B=g.box
    y=112.91
    for s in [-1,1]:
        X=5.89*s
        g.cyl('teal',X,y,5.21,.362,10.49,18)
        for z in [.172,.51,.92,2.84,7.53,8.38,10.43]:g.cyl('oldgold',X,y,z,.491,.176)
        g.beam('oldgold',(X,y,6.641),(s*3.46,y,9.941),.167)
        g.tube('brass',(X,y,9.62),(s*9.671,y,15.717),.097)
    B('black',0,y,10.247,12.3,1.043,.564)
    for r,m,w in [(6.18,'oldgold',.176),(5.994,'brass',.144),(5.781,'teal',.27),(5.492,'or' if 'or' in mats else 'goldline',.079)]:
        g.rim(m,0,y,8.17,r,w,.73,48,'y',pi,-pi)
    B('oldgold',0,y-.69,10.35,8.64,.26,1.963)
    B('pine',0,y-.844,10.35,8.45,.116,1.781)
    for i in range(17):
        a=pi*i/16
        g.ball('bulb',5.931*cos(a),y-.511,8.17+5.931*sin(a),.113,n=11)
        if i<4 or i>12:continue
        g.box('oldgold',5.89*cos(a),y,(9.73+8.17+5.878*sin(a))*.5,.068,.11,max(.03,8.17+5.878*sin(a)-9.73))
    g.finish()
    text('穹  顶  市  集','scribe',(0,y-1.021,10.57),1.127,face='STSONG.TTF',depth=.033)
    text('G A L L E R I A     •     W E S T','ivory',(0,y-1.018,9.851),.237,face='GARA.TTF',depth=.012)
def build(a,air):
    palette()
    capital.land();patch()
    heavens(a,.924,1.027,.3)
    bounce((-.13,.071,1),0x648ff3,1.463,.81)
    shopfronts();festive()
    import ebb
    ebb.room()
    import bloommarket
    bloommarket.displays()
    showers();saloon();streetcar()
    for j in range(10):
        for s in [-1,1]:
            if j%3==2 and s>0:continue
            fern(s*5.211,95+j*9.58,.012,.548+.149*sin(j),j+s)
            if j%2:trunk(s*4.341,96+j*9.58,.012,mat='walnut' if s>0 else 'merlot',theta=.256*j)
    air((0,141,19),(71,191,109),a.density,0xd0e4ff,.28)
    air((156,116,114),(2300,2300,943),a.density*.121,0xe0f0ff,.367)
cams={'01':(-.321,86.741,1.574,-.058,143,11,28),'02':(4.151,97.12,1.253,-2.761,149.17,12.42,28),'03':(-4.147,106.124,1.42,-4.31,125.88,3.21,27),'04':(-3.961,118.731,1.552,-5.531,134.76,3.072,24),'05':(2.13,122.41,1.27,10.754,136.631,4.749,26),'06':(1.073,97.51,1.483,1.248,118.21,16.853,19),'07':(-3,90.254,.67,.15,121.512,7.71,26),'08':(4.133,113.16,1.71,-5.301,145.371,5.274,33),'09':(-1.617,118.173,1.721,-8.896,126,2.84,35)}
def showers():
    thin('drip',0xecf6ff,.41,.132)
    rr=random.Random(9471)
    for j in range(4):
        g=Geo('Fine rain over the stalls')
        for i in range(4918):
            x=rr.uniform(-5.863,6.113);y=rr.uniform(86,143);z=rr.uniform(-2,24)
            if abs(y-128.34)<3.91 and x<-3.81:continue
            p=V((x,y,z));u=V((.065,-.047,-.997))
            g.tube('drip',p,p+u*rr.uniform(.027,.088),rr.uniform(.00056,.00192),3,.00017)
        ob=g.finish()
        ob.visible_shadow=False
        for i,d in enumerate((.335,-.243,-5.-.377*j)):ob.driver_add('location',i).driver.expression=f'(frame-174)*{d/24}'
    surface('foam',0xc3d7ff,.152,.91,glow=.079)
    for j in range(62):
        g=Geo('Raindrops on slate')
        for r in [1,.73]:
            g.tor('drip',0,0,.0,r,.022,24,4)
            if r==1:g.tor('foam',0,0,.0,r,.013,10,4,'z',1.1,j)
        o=g.finish(); y=(rr.uniform(91,112) if j<36 else rr.uniform(124,136));x=rr.uniform(-3.4,3.37)
        o.location=(x,y,.004);o.visible_shadow=False
        start=rr.randrange(174,220)
        for t,r,h in [(start-1,.002,-.01),(start,.006,.011),(start+4,.075,.003),(start+8,.147,-.001),(start+13,.202,-.037)]:
            o.scale=(r,r,r*.614);o.location.z=h
            o.keyframe_insert(data_path='scale',frame=t);o.keyframe_insert(data_path='location',frame=t)
    for i in [-1,1]:
        for k in range(7):
            y=95.6+k*8
            if i<0 and k in (4,5):continue
            area('Lantern spill',(5.796*i,y,4.48),(4.161*i,y+1,.0),69,0xffbd79,1.016)
def saloon():
    g=Geo('The Ebb • gilded entry')
    B=g.box;C=g.cyl;T=g.tube;M=g.beam
    B('cherry',8.641,134,4.7,1.864,29.491,3.429)
    for s in [-1,1]:
        for j in range(5):
            Y=134+s*(4.883+j*2.235)
            B('teal',9.01,Y,1.572,1.442,2.196,3.872)
            B('back1',8.251,Y,1.769,.043,1.838,2.176)
            B('vitreous',8.129,Y,1.697,.04,1.934,2.827)
            for i in [-1,0,1]:
                B('brass',8.036,Y+i*.99,1.722,.097,.074,2.571)
            for z in [.451,.586,1.96,2.817]:B('walnut',8.076,Y,z,.139,1.98,.078)
            for i in range(12):
                B('olive',8.209,Y,1.287+i*.117,.079,1.719,.108,0,0,0)
        Y=134+3.683*s
        C('walnut',8.223,Y,2.67,.357,5.382,20)
        for i in range(12):
            a=tau*i/12
            C('oldgold',8.223+.368*cos(a),Y+.368*sin(a),2.776,.051,5.45,8)
        for z in [.181,.44,2.38,3.01,3.71,4.53,4.96]:C('brass',8.223,Y,z,.497,.134,20)
        C('shade',7.717,Y,2.373,.136,1.03,20)
        fern(6.92,Y,0,.84,21+s)
        B('oldgold',7.624,134+s*9,4.144,.173,8.17,.967)
        B('merlot',7.528,134+s*9,4.144,.06,8.094,.911)
        text('T H E    E B B','scribe',(7.479,134+s*9,4.147),.676,(pi/2,0,-pi/2),'GARA.TTF')
        for i in range(2):
            B('brass',7.25,Y,3.32+i*1.36,1.14,1.234,.071)
    B('velour',8.221,134,.017,4.77,6.08,.026)
    for z in [3.196,3.424,4.91,5.33]:
        B('oldgold',7.573,134,z,.486,28.78,.126)
        B('goldline',7.312,134,z,.061,28.78,.042)
    B('brass',7.229,134,4.414,1.537,7.574,2.061)
    B('teal',6.421,134,4.414,.187,7.41,1.939)
    for i in range(31):
        for z in [3.479,5.33]:g.ball('bulb',6.324,130.44+i*.237,z,.054,n=7,k=6)
    text('暮   潮','scribe',(6.293,134,4.571),1.216,(pi/2,0,-pi/2),'STSONG.TTF',depth=.027)
    text('T H E    E B B','scribe',(6.293,134,3.827),.319,(pi/2,0,-pi/2),'GARA.TTF')
    g.finish()
    area('Marquee',(7.112,134,3.292),(5.121,134,.177),213,0xffc580,6.749,.541)
    for s in [-1,1]:area('West doors',(6.765,134+s*9.371,3.89),(7.491,134+s*8.811,.161),95,0xffce89,5.091,.461)
def streetcar():
    from rainwork import track,street_type,street_detail
    track()
    g=Geo('Westbound streetcar');B=g.box
    B('merlot',0,0,1.189,3.429,11.69,1.527)
    B('walnut',0,0,2.822,3.28,11.51,1.791)
    B('obsidian',0,0,.441,3.231,11.19,.496)
    B('tram',0,0,3.921,3.631,11.989,.544)
    B('brass',0,0,3.691,3.721,12.176,.094)
    for i in [-1,0,1]:
        B('oldgold',1.036*i,-5.811,2.784,1.021,.156,1.361)
        B('tramglass',1.036*i,-5.942,2.784,.911,.167,1.238)
        B('frost',1.036*i,-6.038,3.212,.923,.055,.239)
    for h in [.667,1.788,1.982]:B('brass',0,0,h,3.51,11.841,.079)
    for s in [-1,1]:
        g.cyl('gold',1.326*s,-5.83,1.19,.193,.321,20,'y')
        g.cyl('sun',1.326*s,-6.02,1.19,.143,.072,16,'y')
    # Wheels run on the nickel surface, below the side skirt.
    g.cyl('oldgold',0,-6.03,3.958,.323,.173,24,'y')
    g.cyl('lamp',0,-6.19,3.958,.21,.207,24,'y')
    street_detail(g)
    o=g.finish(bevel=.014)
    street_type(o)
    o.driver_add('location',1).driver.expression='169.1-(frame-174)*.314'
    area('Wet track',(0,-6.461,1.062),(0,-12.23,0),361,0xffbf7b,1,spot=.918).parent=o
