"""The Ebb • a copper and vellum dining saloon, on the eastern bank."""
from metal import *
from supper import recipes,table,chair,bottle,lamp,glass
from fittings import fern
import capital
Y=134.
S=(19.,134.,0)
def stage():
    recipes()
    surface('ochre',0xd78f43,.54,glow=1.04)
    surface('oak',0x60331c,.358,0,'lacquered_cherry_wood',(.61,1.04,1.85),.005,.188,Coat_Weight=.35)
    surface('pearl',0xede8c8,.367,0,'marble_cliff_02',1.3,.002,.188)
    surface('velour',0x831f24,.617,0,'~',85,.0052,.146,Sheen_Weight=.61)
    surface('sill',0x35423f,.318,0,'marble_cliff_02',1.69,.009,.193)
    thin('saltglass',0xe9f5fa,.073,.036)
    g=Geo('Ebb • checkered stone and tramline')
    B=g.box;C=g.cyl
    B('hull',17,134,-61.2,14.75,31.98,122)
    for i in range(26):
        for j in range(50):
            x=9.15+(i+.5)*.593;y=119.173+(j+.5)*.593
            B('pearl' if (i+j)%2 else 'obsidian',x,y,-.053,.5905,.5905,.101)
    for X in (10.8,13.273,13.384,20.441,20.552,23.3):
        B('brass',X,134,.001,.04,30,.006)
    B('merlot',11.841,134,.003,2.702,29,.009)
    for X in [10.57,10.64,13.05,13.12]:B('dusty',X,134,.009,.022,29,.003)
    B('black',17,134,7.86,15.404,31.39,.526)
    B('oak',17,134,7.592,14.964,30.77,.093)
    for i in range(21):
        x=9.915+i*.713
        B('cherry',x,134,7.42,.036,30,.31)
        if not i%2:B('brass',x,134,7.24,.03,30,.049)
    for side in [-1,1]:
        x=17.0+side*7.253
        for z,d,h,m in [(7.314,.65,.414,'oak'),(7,.72,.064,'brass'),(6.773,.872,.35,'cherry'),(6.564,.902,.094,'frost'),(6.478,.943,.056,'brass')]:
            B(m,x,134,z,d,30.187,h)
        y=134+side*14.88
        B('oak',17,y,3.74,15,.342,7.481)
        for z in [.381,1.671,5.716,6.629]:
            B('cherry',17,y-side*.341,z,14.99,.381,.284)
            B('brass',17,y-side*.541,z-.094,14.99,.07,.07)
        for i in range(10):
            x=10.78+i*1.371
            B('walnut',x,y-side*.204,3.7,1.254,.128,3.72)
            for s in [-1,1]:B('brass',x+s*.568,y-side*.273,3.7,.018,.029,3.62)
    B('oak',9.85,134,4.611,.272,30,3.862)
    for j in range(8):
        x=9.84;y=120.92+3.75*j
        if j in [3,4]:continue
        B('oak',x,y,1.44,.39,3.746,2.87)
        B('cherry',x+.299,y,1.83,.28,3.355,2.873)
        B('jade',x+.411,y,1.941,.172,3.169,2.35)
        for z in [.5,.676,3.158,3.296,5.411]:
            B('oldgold',x+.558,y,z,.128,3.722,.06)
        B('walnut',x+.749,y,.317,1.53,3.57,.515)
        B('merlot',x+1.15,y,.582,.979,3.54,.197)
        for i in range(16):
            C('merlot',x+.762,y+1.627-i*.218,1.034,.156,.946,16)
    B('oak',9.85,134,6.19,.34,30,2.13)
    for i in [0,1]:
        for j in [-1,1]:
            x=9.85+i*.42;y=134+j*3.61
            C('cherry',x,y,3.39,.313,6.79,32)
            for z in [.293,.81,2.19,2.61,5.89]:C('gold',x,y,z,.321,.064,32)
    g.finish(bevel=.0131)
def apertures():
    g=Geo('Seven seas • fenestration')
    B=g.box;C=g.cyl;T=g.tube;M=g.beam
    X=24.19
    for j in range(-3,4):
        y=134+j*4.24;r=2.12
        B('cherry',X,y,.42,.385,4.24,.841)
        B('brass',X,y,.78,.408,4.27,.067)
        B('wood',X-.118,y,.886,.71,4.342,.125)
        B('saltglass',X,y,3.817,.02,4.24,5.86)
        for i in [-1,1]:
            for d,m,w in [(.89,'iron',.092),(1.86,'walnut',.265),(2.12,'gold',.092)]:
                B(m,X-.09,y+d*i,3.866,.279,w,6.41)
            T('brass',(X-.251,y+.89*i,.931),(X-.251,y+.89*i,5.997),.015,8)
        for z in [2.99,4.233,4.319,6.21]:B('brass',X-.067,y,z,.14,4.192,.065)
        for R,w,m in [(2.09,.237,'cherry'),(1.937,.095,'oldgold'),(1.826,.031,'brass'),(1.671,.078,'wood'),(.621,.059,'gold'),(.518,.05,'brass')]:
            g.rim(m,X-.225,y,4.321,R,w,.193,64,'x',pi,0)
        for i in range(15):
            a=pi*(i+1)/16
            T('oldgold',(X-.205,y+cos(a)*.621,4.321+sin(a)*.621),(X-.205,y+cos(a)*1.68,4.321+sin(a)*1.68),.023)
        for i in range(10):
            a=pi*(i+.5)/10
            g.ball('gold',X-.291,y+.431*cos(a),4.321+.431*sin(a),.042,n=11,k=6)
        # Drapes pulled into the window recess, a tighter knot at the tieback.
        for side in [-1,1]:
            def drape(i,k):
                s=(i/46);t=k/22
                width=.25+.84*(t-.38)**2+.186*t**5
                return X-.514-.102*cos(s*49+.61*t)-.046*sin(s*9+t)*t, y+side*(2.078-s*width),.036+6.71*t+.022*cos(s*47+.07*k)
            for i in range(46):
                for k in range(22):g.sheet('velour' if i not in (42,44,45) else 'oldgold',[drape(i,k),drape(i+1,k),drape(i+1,k+1),drape(i,k+1)])
            g.rim('oldgold',X-.518,y+side*1.931,2.155,.207,.046,.14,20)
    for i in range(8):
        y=134+(i-3.5)*4.24
        B('oak',X-.387,y,3.273,.816,.416,6.651)
        for st in [-1,1]:
            x=X-.724;Y=y+st*.148
            C('oldgold',x,Y,3.099,.087,6.212)
            for h in [.271,1.141,4.221,6.047]:C('brass',x,Y,h,.111,.094)
        C('gold',X-.952,y,3.063,.113,.898,20)
        C('frost',X-1.008,y,3.093,.12,.77,20)
        B('brass',X-.841,y,3.153,.475,.099,.124)
    g.finish()
def stormlights():
    g=Geo('Antares • pendants')
    C=g.cyl;T=g.tube;B=g.box
    for h,r,w,m in [(4.52,.342,.083,'brass'),(4.687,.61,.091,'gold'),(4.91,.864,.11,'brass'),(5.176,1.189,.12,'oldgold'),(5.212,1.22,.041,'gold'),(5.51,1.164,.088,'gold'),(6.267,.499,.097,'brass'),(6.329,.41,.036,'frost'),(7.245,.347,.091,'gold')]:
        g.rim(m,0,0,h,r,.057,w,64)
        g.tor('brass',0,0,h+w*.5,r+.026,.014,64)
    for i in range(56):
        a=tau*i/56;c=cos(a);s=sin(a)
        for h,r,d in [(4.62,.302,.312),(4.791,.542,.326),(5.034,.825,.438),(5.366,1.143,.37)]:
            if i%2 and r<.72:continue
            w=r*(.092 if r>.72 else .176)
            B('shade' if i%3 else 'frost',r*c,r*s,h,.041,w,d,a)
            C('gold',r*c,r*s,h-.5*d,.016,.088,6)
            if i%4==0:g.ball('goldline',r*c,r*s,h-d*.58,.027,.027,.067,n=8,k=5)
        if not i%2:T('gold',(c*1.15,s*1.15,5.52),(c*.512,s*.512,6.258),.017,7)
        if not i%4:
            T('oldgold',(c*.434,s*.434,6.36),(.276*c,.276*s,7.29),.028,7)
            T('oldgold',(c*1.16,s*1.16,5.52),(.513*c,.513*s,7.31),.026,7)
    C('oldgold',0,0,6.313,.047,2.43,14)
    for r,w,m in [(1.94,.23,'brass'),(1.71,.11,'goldline'),(2.11,.042,'brass'),(1.07,.071,'copper')]:
        g.rim(m,0,0,7.127,r,w,.072,76)
    ob=g.finish()
    for j,y in enumerate([134,126.6,141.4]):
        k=copy(ob) if j else ob;k.location=(16.507,y,0)
        area('Chandelier pool',(16.507,y,4.522),(16.507,y,.36),117,0xffc689,1.976)
        area('Canopy',(16.507,y,5.879),(16.507,y,7.64),137,0xffba72,1.846)
    for j in range(8):
        y=134+(j-3.5)*3.683
        for x in [11.25,21.824]:
            g.lathe('brass',(x,y,0),[(.046,5.57),(.052,6.942)],14,cap=True)
            g.cyl('shade',x,y,5.271,.166,.927,18)
            g.ball('frost',x,y,4.818,.152,.152,.091,n=16)
            for z in [4.833,4.921,5.712,5.819]:C('oldgold',x,y,z,.193,.035,18)
    g.finish()
def counter():
    from vintage import cabinet
    R=random.Random(2614)
    g=Geo('Aniseed • counter')
    B=g.box;T=g.tube;C=g.cyl
    X=16.941
    B('cherry',X,145.168,.546,10.224,.889,1.083)
    B('brass',X,145.168,1.11,10.36,1.214,.172)
    B('sill',X,145.168,1.189,10.48,1.293,.091)
    B('jade',X,144.671,.52,10.068,.141,.913)
    B('goldline',X,144.646,.976,10.06,.119,.051)
    for i in range(103):
        x=X+(i-51)*.097
        C('oldgold' if i%10 else 'gold',x,144.596,.54,.024 if i%10 else .053,.871,9)
    for i in [-1,0,1]:
        B('brass',X+4.9*i,144.42,.23,.067,.41,.063)
    C('gold',X,144.228,.237,.043,10.013,18,'x')
    for j in range(-4,5):
        x=X+j*1.022
        if abs(j)<4:
            C('iron',x,143.844,.02,.243,.039,27)
            C('brass',x,143.844,.383,.043,.738,16)
            C('brass',x,143.844,.729,.259,.057,32)
            C('merlot',x,143.844,.789,.254,.083,36)
            g.tor('oldgold',x,143.844,.237,.177,.019,25)
            for a in [0,pi]:T('brass',(x,143.844,.238),(x+.177*cos(a),143.844,.238),.014)
        if j%2:lamp(g,x,145.206,1.236,22)
        else:
            glass(g,x+.154,144.879,1.236,True,20)
            bottle(g,x,145.193,1.236,n=18)
    g.finish(bevel=.013)
    g=Geo('Aniseed • mirrored bottles')
    B=g.box;C=g.cyl
    for j in range(-3,4):
        x=X+j*1.799
        B('walnut',x,148.056,2.872,1.8,1.248,5.742)
        B('ochre' if j else 'merlot',x,147.397,3.212,1.737,.113,4.038)
        for s in [-1,1]:
            C('brass',x+s*.869,147.068,3.06,.054,5.303,12)
            C('oldgold',x+s*.855,147.17,3.06,.054,5.722,12)
        for z in [1.267,1.847,2.427,3.007,3.587,4.167]:
            B('cherry',x,147.139,z,1.722,.425,.078)
            B('brass',x,146.917,z,1.727,.069,.027)
            C('oldgold',x,146.934,z+.146,.011,1.722,7,'x')
            B('frost',x,147.263,z+.051,1.672,.055,.018)
            # Small differences in fill and height. Repetition within a row, variation by case.
            for lot in range(3):
                sku=R.randrange(6)
                rad=R.uniform(.039,.056)
                H=R.uniform(.254,.464)*([1,.92,1,1,.98,.71][sku])
                for offset in range(4):
                    if R.random()<.115:continue
                    b=x+(4*lot+offset-5.5)*.137
                    cabinet(g,b,147.062+R.uniform(-.047,.081),z+.039,rad,H*R.uniform(.973,1.017),sku,16)
        for z in [.4,.486,4.596,4.726,5.416]:B('brass',x,147.068,z,1.783,.738,.07)
    B('teal',X,146.843,5.059,12.855,.239,.697)
    B('cherry',X,146.912,5.976,13.06,.773,1.026)
    for j in range(150):
        x=X+(j-75)*.085
        B('brass',x,146.493,5.98,.032,.249,.966-.81*abs(sin(j*.16)))
    for j in range(11):g.ball('lamp',X+(j-5)*1.24,146.287,6.709,.166,n=12,k=8)
    g.finish()
    text('T H E    E B B','frost',(X,146.65,5.079),.714,face='GARA.TTF',depth=.017)
    for s in (-1,1):
        text('M E R I D I A N' if s<0 else 'P I E R    X V I I','ivory',(X+s*4.384,146.644,5.048),.283,face='GARA.TTF')
    area('Back bar wash',(16.88,146.57,4.68),(16.88,146.663,1.35),201,0xffbe7c,10.84,.477)
    area('Fascia bounce',(16.88,144.46,1.028),(16.88,144.496,.134),64,0xffc076,9.921,.048)
def service():
    center=table();center.location=S
    others=table(False)
    seat=chair()
    count=0
    for X in [14.28,19,22.33]:
        for j in range(-3,3):
            if (X==19 and j==1) or (X<16 and j==-1):continue
            y=134+3.068*j
            if X==19 and j==0:pass
            else:
                ob=copy(others) if count else others
                ob.location=(X,y,0);count+=1
            angle=0 if X==19 else pi*.5
            for side in [-1,1]:
                p=(X+.856*side*cos(angle),y+.856*side*sin(angle),0)
                copy(seat,p,angle+side*pi/2+.13*sin(12*j+side+X))
            area('Pleated silk • pool',(X+.067,y+.369,1.087),(X+.066,y+.369,.774),9.7,0xffbc69,.171)
            if not j or j==2:point((X+.024,y+.306,1.125),1.36,0xffb464,.127)
    bpy.data.objects.remove(seat,do_unlink=True)
    for x,y,k in [(15,121.737,1.52),(11.44,122.472,1.13),(22.269,121.8,1.52),(22.964,143.81,1.19),(11.38,143.84,1.07),(11,138.861,.93),(11,129.171,1.13)]:fern(x,y,0,k,int(y))
    area('North bank rim • scrim',(23.12,135.931,4.285),(18.842,133.769,.827),362,0x91c3fa,2.668,3.621)
    area('A highlight in the stemware',(17.493,132.538,2.42),(19.14,134,.822),46,0xffd8a1,1.33,.32)
def room():
    stage();apertures();stormlights();counter();service();tideclock()
def build(a,air):
    capital.palette()
    room()
    capital.land()
    air((0,240,130),(3405,3020,1043),a.density*.16)
    air((16.91,134,3.88),(14.58,29.75,7.5),a.density)
    s=bpy.context.scene;s.cycles.max_bounces=9;s.cycles.transmission_bounces=7
cams={
'01':(10.25,133.1,1.31,19,136.71,2.59,21,7.27,3.5),
'02':(16.74,125.51,1.49,17.7,145.21,2.72,25,8.82,3.28),
'03':(16.36,133.34,1.356,19.451,134.264,1.221,31,2.6,2.18),
'04':(17.821,132.832,1.276,18.836,133.961,.969,53,1.527,3.35),
'05':(18.233,133.52,1.548,18.771,133.865,.815,54,.954,4.57),
'06':(17.11,135.42,1.28,18.951,133.919,.955,51,2.419,2.8),
'07':(20.04,132.7,1.24,19.096,134.22,1.109,50,1.61,2.6),
'08':(21.272,130.74,1.448,16.19,145.894,2.71,27,7.6,2.91),
'09':(16.393,138.479,1.345,17.801,146.61,2.836,24,7.927,3.2),
'10':(18.277,134.28,1.147,19.021,133.915,1.063,54,.78,3.1),
'11':(16.353,135.76,1.42,19.862,133.124,1.36,41,3.19,2.8),
'12':(14.29,136.515,1.376,19.131,143.471,2.615,23,7,2.8)}
def tideclock():
    from astral import rotor
    origin=V((16.941,146.045,3.056))
    g=Geo('Celestial sphere • engraved meridians')
    surface('lapis',0x14435b,.21,.37,'marble_cliff_02',1.861,.013,.341,Coat_Weight=.55,Coat_Roughness=.094)
    g.ball('lapis',0,0,0,.465,n=64,k=36)
    for i in range(12):
        a=pi*i/12
        g.lathe('brass',(0,0,0),[(.466,-.0036),(.467,.0036)],72,(cos(a),sin(a),.19*cos(a)))
    for i in range(-3,4):
        a=i*.354
        g.tor('brass',0,0,.466*sin(a),.466*cos(a),.0048,72,5)
    g.tube('oldgold',(-.183,0,-.982),(.183,0,.982),.032)
    r=random.Random(644)
    for i in range(124):
        t=r.uniform(0,tau);l=r.uniform(-1.361,1.361)
        g.ball('gold' if i%3 else 'frost',.468*cos(t)*cos(l),.468*sin(t)*cos(l),.468*sin(l),r.uniform(.0037,.013),n=6,k=4)
    sphere=rotor(g.finish(),2,12)
    sphere.location=origin
    g=Geo('Celestial sphere • fixed frame');x,y,z=origin
    for R,w,m in [(.973,.033,'brass'),(1.011,.012,'oldgold'),(1.116,.022,'gold'),(1.17,.027,'brass')]:
        g.tor(m,x,y,z,R,w,96,9,'y')
    for i in range(120):
        a=tau*i/120
        g.box('gold',x+1.062*sin(a),y,z+1.062*cos(a),.013,.054,.168 if i%5==0 else .049,0,a)
    for i,a in enumerate([-1.1,-.45,.52,1.53]):
        n=V((cos(a),.353,sin(a)))
        R=.628+.062*i
        g.tor('brass',x,y,z,R,.013,79,6,n)
        g.ball('goldline' if i%2 else 'gold',*(origin+n.orthogonal().normalized()*R),.057)
    for side in [-1,1]:
        g.tube('oldgold',(x+side*.55,y,z+.981),(x+side*.55,y,4.673),.024,12)
        g.tube('brass',(x+side*.55,y,4.673),(x+side*.55,y+1.21,4.673),.03,10)
    g.finish()
    area('Celestial key',(17.771,144.513,4.29),origin,45,0xaddfff,.84)
    area('Celestial edge',(15.072,146.073,3.761),origin,44,0xffc674,.46)
cams.update({'13':(15.545,143.38,2.615,16.789,146,3.12,56,2.767,2.43),'14':(17.69,144.18,2.726,17.096,146.048,3.125,45,1.661,2.8),'15':(16.268,144.483,2.81,16.954,146.012,3.061,46,1.301,3.6),'16':(18.247,132.632,1.178,18.902,134.045,1.025,55,1.42,2.54),'17':(18.152,133.982,1.498,18.79,133.86,.914,45,.878,3.7),'18':(21.254,132.54,1.181,18.99,134.11,1.207,64,2.726,2.6)})
