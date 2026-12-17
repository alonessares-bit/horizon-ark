"""Local details for the last two streets. Glass reflections, brake gear and labels on the actual stalks."""
from metal import *
def track():
    g=Geo('Gauge • rain-polished running rails')
    B,C,T=g.box,g.cyl,g.tube
    for s in [-1,1]:
        x=s*.849
        for u,r,z,d,m in [(0,.187,.00001,.0103,'iron'),(0,.112,.0066,.0041,'black'),(.037,.058,.0124,.0098,'nickel'),(-.056,.032,.0094,.0087,'oldgold')]:
            B(m,x+s*u,162,z,r,199,d)
        for i in range(61):
            y=71.57+i*2.372
            B('iron',x,y,.004,.252,.143,.008)
            C('oldgold',x+.111*s,y,.008,.012,.011,6)
            if not i%5:
                X=3.331*s
                B('iron',X,y,.001,.361,.888,.009)
                for j in range(15):
                    B('black',X,y+j*.052-.364,.0068,.298,.031,.005)
                for q in [-1,1]:B('brass',X+.173*q,y,.005,.008,.874,.008)
    g.finish()

def street_detail(g):
    B,C,T=g.box,g.cyl,g.tube
    B('iron',0,-5.621,.438,3.294,1.044,.422)
    for j in range(19):
        B('oldgold',(j-9)*.167,-6.19,.376,.055,.101,.443)
    for z in [.174,.622,.741]:B('brass',0,-6.246,z,3.234,.089,.065)
    for side in [-1,1]:
        x=side*1.326
        for r,t,m in [(.231,.033,'brass'),(.176,.013,'iron')]:
            g.tor(m,x,-6.007,1.19,r,t,33,6,'y')
        C('brass',side*.857,-6.226,.496,.116,.343,20,'y')
        C('iron',side*.857,-6.442,.496,.173,.123,20,'y')
        for k in range(11):
            y=k*1.009-5.057
            B('oldgold',side*1.666,y,2.762,.081,1.,1.485)
            B('tramglass',side*1.726,y,2.762,.078,.87,1.318)
            B('back1',side*1.774,y,3.269,.032,.834,.184)
            for d in [.412,-.412]:B('gold',side*1.819,y+d,2.837,.024,.033,1.259)
        B('iron',side*1.734,0,1.611,.083,11.521,.593)
        B('oldgold',side*1.798,0,1.715,.051,11.578,.106)
        for y in [-3.934,-2.522,2.522,3.934]:
            C('iron',side*.884,y,.314,.302,.156,22,'x')
            g.tor('nickel',side*.888,y,.314,.257,.0381,24,6,'x')
        for x0 in [.963,-.963]:
            B('oldgold',x0,-5.997,1.269,.04,.127,1.04)
        for j in range(2):
            X=side*(1.052-j*.881)
            T('iron',(X,-6.077,2.123),(X-.149,-6.078,2.974),.013,8)
            T('iron',(X-.112,-6.101,2.857),(X-.143,-6.101,3.153),.019,7)
        B('gold',side*.993,-6.074,3.978,1.124,.085,.395)
        B('navy',side*.993,-6.122,3.978,1.074,.067,.34)
    C('brass',0,-5.988,1.219,.479,.177,40,'y')
    C('pine',0,-6.087,1.219,.428,.074,40,'y')
    for i in [-1,0,1]:
        B('tram',0,-.87+i*2.144,4.382,2.71,1.561,.486)
        for j in range(5):B('iron',0,-1.381+i*2.144+.243*j,4.637,2.488,.124,.041)
    for side in [-1,1]:
        for a,b in [((0,4.21),(-1.13,4.739)),((-1.13,4.739),(.784,5.487))]:
            T('nickel',(.535*side,a[0]+1.878,a[1]),(.535*side,b[0]+1.878,b[1]),.041,10)
    T('brass',(-1.124,2.662,5.486),(1.124,2.662,5.486),.063,12)

def street_type(ob):
    for L,x,y,z,d in [('17',0,-6.174,1.211,.637),('P I E R',-.993,-6.16,3.979,.216),('Q U A Y',.993,-6.16,3.979,.212)]:
        text(L,'scribe',(x,y,z),d,face='GARA.TTF',depth=.009).parent=ob

def petal_paper(g,x,y,z,idx):
    B,T=g.box,g.tube
    # Pin number • narrow cardstock with a bevelled upper edge.
    for m,u,w,h in [('brass',.004,.228,.146),('paper',.015,.216,.136)]:
        B(m,x+u,y,z,.012,w,h)
    T('oldgold',(x-.082,y,z-.356),(x,y,z+.031),.006)
    for s in [-1,1]:
        B('bistre',x+.022,y,z+s*.059,.0014,.199,.003)
        g.ball('brass',x+.024,y+.086*s,z+.046,.005,n=9,k=6)
    name=['A L B A','C O R A L','G A L L I C A','S O L E I L'][idx]
    text(name,'portink',(x+.023,y,z+.017),.038,(pi/2,0,pi/2),'GARA.TTF',depth=.00026,limit=.143)
    text('N°  '+str(17+idx),'portink',(x+.023,y,z-.027),.029,(pi/2,0,pi/2),'GARA.TTF',depth=.00026)
def scatter(g,x,y):
    rr=random.Random(39843)
    for i in range(79):
        X=x+rr.uniform(.926,2.74);Y=y+rr.uniform(-2.263,2.37);z=.0091
        if -3.02<X<-2.337 and abs(Y-126.931)<1.24:continue
        a=rr.uniform(0,tau);w=rr.uniform(.009,.02)
        def p(d,t,h):return (X+w*(d*sin(a)+t*cos(a)),Y+w*(d*cos(a)-t*sin(a)),z+w*h)
        col=rr.choice(['petal0','petal1','petal2','petal3','petal4'])
        for s in [1,-1]:
            g.sheet(col,[p(0,-.8,.03),p(s*.55,-.18,.23),p(.63*s,.61,.01),p(.36*s,.751,.29),p(0,.62,.56)])
    for i,(u,v,h) in enumerate([(.899,-1.469,1.311),(.905,-.172,1.327),(.884,1.436,1.326),(-.193,.494,1.923)]):
        petal_paper(g,x+u,y+v,h,i)
