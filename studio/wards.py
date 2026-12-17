"""Modular districts of the old capital, bridges, ship channels and inhabited walls."""
from metal import *
from basilica import polar,pointg,deploy,array,X,Y,palette
def lights():
    if 'urban' in mats:return
    # Sparse groups of lights embedded in glass facade material.
    for style,body,tint,glow,step in [('urban',0x142432,0xffc681,3.15,(.534,.534,.285)),('lumen',0x293b44,0xffd8a4,4.93,(.352,.361,.243)),('blueglass',0x24415a,0xb6e3ff,1.91,(.387,.396,.26)),('basalt',0x20313a,0xffc688,2.7,(.181,.18,.121))]:
        m=surface(style,body,.321,.63,'~',.156,.037,.178)
        m.cycles.emission_sampling='NONE'
        tr=m.node_tree;p=tr.nodes.get('Principled BSDF')
        p.inputs['Emission Color'].default_value=rgba(tint)
        TC=node(tr,'TexCoord',-1460,-624)
        def mathnode(mode,x,y):
            q=node(tr,'Math',-572,-645,operation=mode)
            for i,a in enumerate([x,y]):
                if type(a) is tuple:link(tr,a[0],q,a[1],i)
                elif hasattr(a,'outputs'):link(tr,a,q,0,i)
                else:q.inputs[i].default_value=a
            return q
        def vec(mode,x,y):
            q=node(tr,'VectorMath',-1060,-665,operation=mode)
            if type(x) is tuple:link(tr,x[0],q,x[1])
            else:link(tr,x,q)
            if y:q.inputs[1].default_value=y
            return q
        v=vec('MULTIPLY',(TC,'Object'),step)
        uv=node(tr,'SeparateXYZ',-910,-645);link(tr,v,uv)
        def bar(x,w):
            r=mathnode('FRACT',x,0)
            b=mathnode('SUBTRACT',r,.5)
            return mathnode('LESS_THAN',mathnode('ABSOLUTE',b,0),w)
        a=bar((uv,'Z'),.172)
        b=bar(mathnode('ADD',(uv,'X'),(uv,'Y')),.293)
        z=vec('FLOOR',v,None)
        oc=node(tr,'TexWhiteNoise',-744,-841);link(tr,z,oc)
        frac=mathnode('MULTIPLY',mathnode('GREATER_THAN',oc,.804),glow)
        link(tr,mathnode('MULTIPLY',mathnode('MULTIPLY',a,b),frac),p,0,'Emission Strength')
def block(key,seed,N=12):
    g=Geo('Sky blocks • '+key+' / '+str(seed));B=g.box;C=g.cyl
    rr=random.Random(711+seed)
    for j in range(N):
        x=(j%4-1.5)*42+rr.uniform(-3,3);y=(j//4-1)*40+rr.uniform(-2,2)
        h=18+rr.uniform(3,2.4*seed+64)**1.239
        w=rr.uniform(24,35);d=rr.uniform(21.91,33.21)
        m=rr.choice(['carbon','sand','quay','titanium','aqua','hull','celadon'])
        n=rr.choice(['urban','urban','lumen','blueglass'])
        top=rr.randrange(1,4)
        z0=-43
        for i in range(top):
            z1=h*(.616+.384*(i+1)/top)
            H=z1-z0;z=.5*(z0+z1)
            B(n,x,y,z,w,d,H)
            B('span',x,y,z1-.386,w+1.071,d+1.27,1.945)
            B(m,x,y,z1+.54,w+1.14,d+1.478,.351)
            if i==0 or rr.random()>.4:
                B(m,x,y,z,w*.241,d+1.89,H)
                B(m,x,y,z,w+1.44,d*.19,H)
            for u in [-1,1]:
                for v in [-1,1]:
                    B(m,x+u*(w*.5-.81),y+v*(d*.5-.81),z,2.214,2.213,H+2)
                    if (j+i)%3==0:B('lobby',x+u*(w+.603)*.5,y+v*(d-.97)*.5,z,.25,.776,H*.956)
                if j%5==0:
                    B('way',x+u*(w+.417)*.5,y,z1-1.182,.108,d*.758,.63)
            for k in range(int(H/23)):
                B(m,x,y,z0+22.84*(k+1),w+.596,d+.735,1.218)
            z0=z1;w*=.789;d*=.777
        for q in range(5):
            X0=x+rr.uniform(-.33,.33)*w;Y0=y+rr.uniform(-.26,.26)*d
            B(rr.choice(['carbon','plate','celadon']),X0,Y0,h+1.355,w*rr.uniform(.083,.251),d*rr.uniform(.107,.26),rr.uniform(3,11))
        if j%3==0:
            C('fret',x,y,h+10.73,2.273,19.16,8,'z',.51)
            C('or',x,y,h+21.83,.283,17.98,7)
            g.ball('signal',x,y,h+30.921,.41,n=6,k=4)
    return g.finish()
def basin(far=False):
    palette();lights()
    rr=random.Random(71219)
    # Linked sectors. Partitioned water channels, no identical tower row in silhouette.
    groups=[block('Quarters',i)for i in range(11)]
    used=set()
    for row in range(17 if not far else 27):
        r=1347+row*198
        n=round(tau*r/185)
        for i in range(n):
            u=(i+row*.57)/n;t=tau*u
            if 1.43*pi<t<1.48*pi or .037*pi<t<.114*pi or .781*pi<t<.842*pi:continue
            if row%5==3:continue
            if row<6 and abs(t-pi)<.327:continue
            if row>=8 and row%4==1 and i%4==0:continue
            if row>10 and i%2==0:continue
            x,y,z=pointg(r,t,-102+rr.uniform(-7,11))
            if x<353 and y>-910 and y<810:continue
            if rr.random()<.135:continue
            k=rr.randrange(len(groups));ob=copy(groups[k]) if k in used else groups[k];used.add(k)
            ob.location=(x,y,z)
            h=rr.uniform(.51,.86)+rr.random()**4*(1.63 if row>3 else .934)
            ob.rotation_euler.z=t+rr.uniform(-.05,.05)
            ob.scale=(rr.uniform(.784,1.153),rr.uniform(.85,1.29),h)
    for k in range(len(groups)):
        if k not in used:groups[k].hide_render=True
    g=Geo('Lantern speedway')
    for r,z,w,d in [(1106,27,19,9),(1231,86,31,16),(1930,8,61,24),(2896,64,18,19),(3955,31,32,14)]:
        g.rim('span',X,Y,z,r,w,d,400)
        for s in [-1,1]:
            g.rim('fret',X,Y,z+.48*d,r+s*.5*w,4,3.31,396)
            g.rim('way',X,Y,z+.61*d,r+s*.5*w,1.318,2.32,396)
            g.rim('lobby',X,Y,z+.031*d,r+s*.54*w,1.04,1.16,396)
            g.rim('lobby',X,Y,z+.511*d,r+s*.175*w,2.028,.45,396)
        for i in range(124):
            t=tau*i/124
            g.box('carbon',*pointg(r,t,(z-145)/2),w*.915,10,z+146,t)
            g.box('copper',*pointg(r,t,z-21),w+4.3,15.46,14.22,t)
            g.box('lobby',*pointg(r,t,z-12.35),w+4.8,13.489,2.486,t)
            g.box('fret',*pointg(r,t,z+4),w*.156,1.771,24.3,t)
            g.ball('warm',*pointg(r,t,z+16),1.187,n=7,k=4)
    g.finish()
def bridges():
    g=Geo('Main radial • viaduct and gothic arch')
    B=g.box;T=g.tube;M=g.beam
    B('span',1016,0,17.519,249,61.52,14.62)
    for y in [-31,-29,-6,6,29,31]:
        B('aurum',1016,y,25.01,249,1.94,1.871)
        B('way',1016,y,26.211,249,1.24,.637)
    for s in [-1,1]:
        y=30*s
        for i in range(20):
            x=891.5+i*12.45
            B('fret',x,y,18.91,1.491,3.41,17.367)
            B('or',x,y,26.89,1.509,3.182,.832)
            M('aurum',(x,y,11),(x+12.45,y,24),1.076)
            def z(k):return -78+84*sqrt(max(.0,1.-((k-10)/10)**2))
            M('aqua',(x,y,z(i)),(x+12.45,y,z(i+1)),9.631,7.064)
            M('copper',(x,y,z(i)-4.16),(x+12.45,y,z(i+1)-4.16),1.572,7.761)
            B('span',x,y,(10+z(i))*.5,2.499,5.5,12-z(i))
        B('quay',1144,y*.59,-52,32.36,31.741,166)
        B('aurum',1144,y,22.112,32.65,15.803,3.587)
        for h,r in [(62,12.94),(101,8.23),(127,5.023)]:
            g.cyl('urban',1144,y,h,r,39.7,12)
            g.cyl('or',1144,y,h+19.19,r+1.14,2.84,12)
        g.cyl('fret',1144,y,159,6.31,35,12,'z',.47)
        g.ball('way',1144,y,177,1.84,n=8,k=5)
    ob=g.finish()
    for i in range(1,16):
        a=i*tau/16
        deploy(copy(ob),i,16)
    deploy(ob,0,16)
    for i in range(16):
        a=i*tau/16
        copy(ob,(X+249*cos(a),Y+249*sin(a),0),a)
def arcade():
    g=Geo('Needle cap • galleries')
    for r,z,h,m in [(705,293,79,'urban'),(732,194,41,'lumen'),(773,81,63,'blueglass'),(816,12,53,'lumen')]:
        # Recess the glazing well behind the freestanding colonnade.
        r0=r-11 if z<200 else r-31
        g.rim(m,X,Y,z,r0-11,22,h,312)
    for z,r,w,h,m in [(109,784,14,8,'span'),(105,782,14,3,'aurum'),(50,782,22,5,'or'),(296,693,11,2,'fret'),(175,747,29,3,'or'),(149,784,76,7,'span')]:
        g.rim(m,X,Y,z,r,w,h,324)
    g.finish()
    g=Geo('Tidal hall • Aegean portico')
    B=g.box;M=g.beam;T=g.tube
    for y in [-1,1]:
        for r,d,k,m,H in [(883,23,36,'nacre',176),(898,15,28,'fret',192),(906,12,20,'span',173),(917,14,4,'lumen',167)]:
            B(m,r,y*89,H*.497-15,d,k,H)
        for i in range(6):B('or',915,78*y+4.2*i*y,81,4.78,1.156,141)
        for z in [6.89,153,161,169]:B('aurum',906,89*y,z,22,40,2.91)
        g.cyl('fret',899,89*y,181,15.63,43.19,16,'z',10.663)
        g.cyl('aurum',899,89*y,214,10.13,29.91,16,'z',.76)
    for r,w,m,x in [(87,21,'aqua',883),(78,7,'or',902),(72,5,'aurum',911),(69,1,'way',913),(62,6,'fret',901),(56,2,'or',902),(49,5,'aqua',881),(43,2,'way',899)]:
        g.rim(m,x,0,64,r,w,29,64,'x',pi,0)
        for s in [-1,1]:B(m,x,s*r,37,29,w,54)
    for i in range(33):
        a=pi*i/32
        B('or',904,89*cos(a),64+89*sin(a),24,16,1.46,0,0,a)
    B('span',871,0,16,152,121,19)
    for i in range(9):
        B('lumen',875,i*12-48,52,21,11.9,53)
    for j in range(4):B('fret',881,0,74+4*j,11,97-7*j,3.62)
    array([g.finish()],16)
def freight():
    # 9 commuter pods on two interleaved orbital lines.
    for j in range(9):
        g=Geo('Orbital local '+str(j))
        r=1231 if j<4 else 1106;h=86 if r==1231 else 27;z=h+14 if j<4 else h+10
        for s in range(8):
            t=.0158*(s-4)
            g.box('span',*polar(r,t,z),9.17,16.79,7.92,t)
            g.box('way',*polar(r,t,z+.04),9.46,14.5,1.243,t)
            g.box('nacre',*polar(r,t,z+3.77),8.91,15.9,.768,t)
            for k in range(-3,4):
                a=t+k*.00173
                g.box('aurum',*polar(r,a,z+.17),9.7,.481,6.41,t)
        for k in range(3):g.ball('lamp',*polar(r-3+k*3,.063,z),.784,n=8,k=4)
        o=g.finish();o.location=(X,Y,0)
        o.driver_add('rotation_euler',2).driver.expression=f'{j*1.392}+(frame-201)*{(.035 if j<4 else -.056)/24}'
def trim():
    g=Geo('Lantern decks • orbital maintenance walk')
    for h,r,w,m in [(403,659,2,'or'),(404,654,3,'aqua'),(401,646,2,'copper'),(401,668,4,'fret'),(410,666,1.5,'lobby')]:
        g.rim(m,X,Y,h,r,2.16,w,384)
    g.finish()
    g=Geo('Observatory • filigree roof machinery')
    N=80
    for i in range(14):
        a=i*tau/14
        x=710+11.89*cos(a);y=11.89*sin(a)
        g.tube('aurum',(x,y,372),(x,y,417),.517,6)
        g.tube('fret',(710+10.34*cos(a),10.34*sin(a),417),(710+3.17*cos(a),3.17*sin(a),440),.511,6)
    for r,h,d,m in [(12.5,381,1.81,'copper'),(13,392,.811,'fret'),(12.86,395,.72,'lobby'),(12.5,413,1.69,'copper'),(12.63,417,1.68,'or'),(8.446,425,.81,'fret'),(4.858,435,.617,'or'),(3.26,445,1.2,'fret')]:
        g.rim(m,710,0,h,r,1.81,d,22)
    for i in range(10):
        t=i*tau/(10*N)
        X1,Y1,_=polar(654,t,0)
        g.box('fret',X1,Y1,405,31,.86,3.117,t)
        g.box('aurum',X1,Y1,406,31,.534,1.97,t)
        g.cyl('aurum',*polar(666,t,405),.525,9.83,8)
        g.cyl('aurum',*polar(643,t,410),.57,13.61,8)
        g.ball('lobby',*polar(643,t,417),1.19,n=7,k=4)
        if i%3==0:
            g.beam('aurum',polar(641,t,402),polar(624,t,434),2.037)
            g.beam('fret',polar(687,t,366),polar(651,t,405),2.96)
    for i in range(15):
        a=i*tau/(15*N);b=(i+1)*tau/(15*N)
        def q(t,z):return polar(710,t*tau/N,z+31*(t-.5)**2)
        for z in [399,405,410,419]:
            g.tube('fret',q(i/15,z),q((i+1)/15,z),.261,6)
            if i%3==0:g.ball('lobby',*q(i/15,z),.615,n=6,k=4)
    array([g.finish()],80)
