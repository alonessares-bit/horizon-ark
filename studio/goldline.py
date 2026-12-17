from metal import *
cams={'01':(-28,60,9.21,-4,76,11,32,20,3.2),'02':(0,61,1.23,-.49,76,9.52,23,17,4),'03':(-42,73,8.22,8,76,10,38),'04':(-17,69,7,-6,76,11,34,11,3.2),'05':(-19,65,17,3,76,9,37),'06':(-6.5,72,8.7,-4,76,9.06,37,4,3)}
def viaduct():
    g=Geo('Gold Line • flanged arch')
    B=g.box;T=g.tube;M=g.beam
    # Each span has its own edge, timber bed and recessed maintenance walkway.
    for z,d,h,m in [(7.82,5.48,.36,'iron'),(8.012,5.43,.085,'oldgold'),(8.103,4.12,.129,'dark')]:
        B(m,0,0,z,28,d,h)
    for j in range(39):B('walnut',-13.71+j*.72,0,8.167,.3,3.67,.124)
    for side in [-1,1]:
        for z,d,h,m in [(8.24,.27,.049,'steel'),(8.32,.081,.21,'steel'),(8.417,.161,.055,'nickel')]:B(m,0,side*1.073,z,28,d,h)
        y=side*2.318
        for z,d,h,m in [(7.57,.44,.21,'oldgold'),(7.06,.21,1.05,'teal'),(6.5,.58,.19,'iron'),(6.325,.61,.15,'brass')]:B(m,0,y,z,28,d,h)
        for j in range(20):
            x=-14+j*1.4
            B('iron',x,y,7.02,.12,.41,1.23)
            B('brass',x,y+side*.218,7.04,.079,.047,1.07)
            M('iron',(x,y,6.51+.97*(j%2)),(x+1.4,y,6.51+.97*(1-j%2)),.096,.34)
            for z in [6.79,7.31]:g.cyl('oldgold',x,y+side*.276,z,.038,.054,8,'y')
        for j in range(28):
            x=j-14
            B('iron',x,y+side*.339,8.392,.073,.073,.806)
        for z in [8.483,8.813]:B('plate',0,y+side*.339,z,28,.072,.071)
        for j in range(24):
            x=-14+j*28/24;d=28/24
            def z(k):return .5+5.29*sqrt(max(.0,1.-(k/14)**2))
            M('iron',(x,y,z(x)),(x+d,y,z(x+d)),.5,.649)
            M('brass',(x,y,z(x)-.232),(x+d,y,z(x+d)-.232),.073,.683)
            B('iron',x,y,(z(x)+6.42)*.5,.186,.387,6.42-z(x))
            M('teal',(x,y,z(x)),(x+d,y,6.42),.103,.314)
        B('clay',14,y,-20,2.71,1.77,52)
        for z in [1.27,4.99,5.36,5.69,6.25]:B('dark',14,y,z,3.41,1.93,.25)
        B('oldgold',14,y,5.91,3.49,1.962,.14)
        for j in [-1,0,1]:B('granite',14+j*.64,y+side*.923,-8,.39,.222,25.59)
    B('dark',14,0,-22.38,2.22,4.02,54.81)
    for j in range(-12,14,2):
        B('iron',j,0,7.43,.563,4.47,.44)
        B('brass',j,0,7.2,.39,4.37,.017)
        M('steel',(j,-2.09,6.71),(j+2,2.09,6.71),.092,.09,(0,0,1))
        M('steel',(j,2.09,6.71),(j+2,-2.09,6.71),.092,.09,(0,0,1))
        B('goldline',j,0,7.14,.116,2.75,.07)
    # Separated power lines above the running surface.
    B('iron',14,2.71,11.79,.25,.23,7.66)
    M('iron',(14,2.71,13.37),(14,.41,15),.109,.089,axis=(1,0,0))
    B('oldgold',14,.945,15.12,.148,4.58,.144)
    for i in [-1,1]:
        y=.35*i
        B('black',0,y,14.48,28,.016,.034)
        for j in range(-7,7):
            def z(k):return 14.59+.55*(k/7)**2
            T('iron',(j*2,y,z(j)),(2*j+2,y,z(j+1)),.012,6)
            T('iron',(j*2,y,14.48),(j*2,y,z(j)),.008,5)
    obj=g.finish()
    obj.location.y=76
    for i in range(-9,10):
        if i:copy(obj,(i*28,76,0))
def train(hero=False):
    # Local origin at the leading axle. Negative X is forward.
    car=Geo('Whistler • body')
    B=car.box;C=car.cyl;T=car.tube
    B('cream',0,0,9.86,21.57,3.575,.41)
    B('jade',0,0,9.598,21.61,3.632,.182)
    B('black',0,0,9.388,20.94,3.42,.22)
    B('iron',0,0,9.094,11.4,2.74,.53)
    B('black',0,0,12.77,21.523,3.66,.148)
    for i in range(12):
        a=-pi/2+i*pi/12;b=a+pi/12
        def p(t):return (0,1.834*sin(t),12.81+.682*cos(t))
        car.beam('jade',p(a),p(b),.101,21.57,axis=(1,0,0))
        if i%3==0:B('brass',0,1.86*sin(a),12.82+.736*cos(a),21.49,.035,.028)
    for j in range(10):
        x=-9.4+j*2.1
        B('steel',x,0,13.535,.52,1.19,.127)
        for i in range(5):B('iron',x+(i-2)*.084,0,13.602,.043,1.05,.03)
    for j in [-1,1]:
        for s in [-1,1]:
            car.beam('oldgold',(-6+j*.14,s*.459,13.54),(-4.91+j*.14,s*.459,13.98),.054)
            car.beam('iron',(-4.91+j*.14,s*.459,13.98),(-6.09+j*.14,s*.459,14.367),.062)
        B('black',-6.09+j*.14,0,14.392,.14,2.06,.111)
    for side in [-1,1]:
        def P(m,x,y,z,w,d,h):B(m,x,y*side,z,w,d,h)
        P('iron',0,1.621,9.223,21.03,.29,.385)
        for z,y,h,col in [(9.64,1.847,.087,'brass'),(9.977,1.812,.468,'teal'),(10.179,1.824,.11,'red'),(10.29,1.837,.065,'brass'),(10.42,1.811,.215,'cream'),(10.571,1.813,.058,'oldgold'),(12.331,1.812,.24,'cream'),(12.46,1.827,.043,'oldgold'),(12.589,1.817,.22,'teal'),(12.711,1.855,.076,'brass')]:
            P(col,0,y,z,21.55,.104,h)
        P('goldline',0,1.844,12.235,21.41,.023,.039)
        P('goldline',0,.74,12.691,20.91,.165,.033)
        for k in range(13):
            x=(k-6)*1.627
            if k in (0,12):
                P('iron',x,1.77,11.33,1.59,.119,1.919)
                for j in [-1,1]:
                    A=x+j*.365
                    P('teal',A,1.846,11.146,.704,.081,2.071)
                    P('brass',A,1.898,11.563,.482,.067,.939)
                    P('frost',A,1.94,11.56,.416,.017,.854)
                    P('nickel',A-j*.282,1.925,10.881,.043,.091,.513)
                continue
            P('iron',x-.79,1.788,11.394,.213,.196,1.733)
            for sz in [-1,1]:
                P('oldgold',x+sz*.69,1.836,11.398,.052,.073,1.67)
                P('brass',x,1.84,11.395+sz*.811,1.478,.09,.046)
            P('iron',x,1.831,11.964,1.483,.05,.05)
            P('wood',x,1.784,12.096,1.443,.07,.194)
            P('brass',x-.799,1.924,11.394,.051,.056,1.699)
            P('pane',x,1.772,11.394,1.465,.017,1.684)
            # Real seats, blinds and moulded banquettes show through the travelling windows.
            if k in (2,4,9):P('fabric',x,1.713,11.771,1.425,.032,.703)
            P('merlot',x+.27,1.021,10.527,.124,1.231,1.124)
            P('merlot',x-.021,1.021,10.169,.638,1.212,.257)
            P('fabric',x+.263,1.018,11.002,.148,.673,.161)
            P('brass',x-.673,.42,11.24,.045,.041,2.368)
        for i in range(15):
            P('plate',-5.33+i*.758,1.406,9.105,.691,.143,.33)
            P('brass',-5.25+i*.758,1.52,9.044,.117,.084,.097)
        for x in [-7.46,7.46]:
            P('black',x,1.474,9.159,3.49,.29,.247)
            for u in [-1,1]:
                xx=x+u*1.073
                C('steel',xx,side*1.073,8.882,.438,.271,28,'y')
                C('black',xx,side*1.221,8.882,.39,.064,28,'y')
                C('oldgold',xx,side*1.291,8.882,.21,.162,24,'y')
                C('iron',xx,side*1.122,8.882,.163,.991,14,'y')
                P('iron',xx,1.481,8.912,.511,.222,.411)
                C('nickel',xx,side*1.618,8.911,.137,.095,14,'y')
                for j in range(6):C('steel',xx-.5*u,side*1.577,8.84+j*.057,.162,.023,12)
            P('iron',x,1.542,8.748,2.661,.158,.153)
            P('brass',x,1.666,8.801,1.92,.048,.053)
        T('plate',(-8,side*1.712,9.19),(8,side*1.712,9.19),.047)
        T('black',(-8,side*1.712,9.051),(8,side*1.712,9.051),.059)
    B('jade',10.694,0,11.527,.22,3.47,2.959)
    B('iron',10.985,0,11.081,.379,2.934,3.313)
    for j in range(6):B('rubber',10.78+j*.083,0,11.101,.06,3.15,3.462)
    obj=car.finish(bevel=.012)
    train=bpy.data.objects.new('Gold Line • global',None);bpy.context.collection.objects.link(train)
    obj.parent=train
    for i in range(1,6):copy(obj,(22*i,0,0))
    g=Geo('Line • Bow');B=g.box
    if hero:
        from caspia import cab
        cab(train)
    else:
        B('teal',-10.7,0,11.25,.3,3.63,3.28)
        B('cream',-10.861,0,11.42,.062,3.476,1.96)
        B('black',-10.911,0,11.513,.092,3.227,1.512)
    for side in [-1,1]:
        if not hero:B('iron',-10.978,side*.787,11.508,.077,1.363,1.392)
        B('pane',-11.026,side*.787,11.508,.02,1.326,1.357)
        for r,d,m in [(.292,.184,'oldgold'),(.218,.257,'black'),(.192,.285,'sun')]:
            g.cyl(m,-10.876,side*1.254,10.206,r,d,36,'x')
        for i in range(4):B('brass',-10.882,0,9.584+i*.09,.07,3.4,.041)
        g.cyl('iron',-11.054,side*1.215,9.254,.21,.567,24,'x')
        B('nickel',-11.336,side*1.215,9.254,.09,.616,.323)
    g.cyl('jade',-10.54,0,12.687,.605,3.426,28,'y')
    g.cyl('oldgold',-11.146,0,12.75,.345,.093,32,'x')
    g.cyl('warm' if hero else 'lamp',-11.19,0,12.75,.283,.079,32,'x')
    for i in range(-9,10):
        u=i*.071
        g.box('brass',-10.901,u,10.176,.061,.035,.415-abs(i)*.019)
    g.cyl('oldgold',-10.954,0,10.179,.323,.049,48,'x')
    g.cyl('teal',-10.991,0,10.179,.282,.034,48,'x')
    g.tor('gold',-11.019,0,10.179,.244,.009,44,6,'x')
    text('17','ivory',(-11.024,0,10.18),.341,(pi/2,0,-pi/2),'GARA.TTF').parent=train
    for i in range(6):
        for side in [-1,1]:
            text('M  E  R  I  D  I  A  N','ivory',(22*i,side*1.894,10.022),.283,(pi/2,0,0 if side==-1 else pi),'GARA.TTF').parent=train
    for y in [-.66,.66]:
        g.tube('black',(-11.052,y+.27,10.77),(-11.052,y-.17,11.471),.019)
        g.tube('nickel',(-11.052,y-.17,11.14),(-11.052,y-.17,11.895),.017)
    g.finish(bevel=.022).parent=train
    for x in [0,22,44,66,88,110]:
        ob=area('Sleeper • warm windows',(x,0,12.43),(x,-.5,10.1),1352 if hero else 410,0xffc18b,18,1.36);ob.parent=train
    train.location=(0,76,0)
    train.driver_add('location',0).driver.expression='-(frame-201)*.75'
    return train
def build(a,air):
    viaduct();train()
    air((0,58,8),(137,138,81),a.density)
