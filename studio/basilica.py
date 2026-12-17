"""The tidal observatory. Modular iron and vitreous ribs, colonnades and girders."""
from metal import *
import capital
from atmosphere import set_micro,heavens
X,Y=2194.,-166.
H,R=394.,624.
def palette():
    capital.palette()
    if 'aurum' in mats:return
    surface('aurum',0xe4bc72,.254,1,'rusty_metal_02',.17,.091,.21)
    surface('or',0xffd386,.278,.72,'~',.81,.065,.125,glow=.116)
    surface('nave',0x35576b,.231,.66,'~',.067,.232,.17,Coat_Weight=.773,Coat_Roughness=.068)
    surface('nave2',0x234057,.263,.74,'~',.047,.183,.11,Coat_Weight=.62,Coat_Roughness=.103)
    surface('span',0x13242e,.36,.43,'~',.065,.169,.173)
    surface('nacre',0xddd1aa,.357,0,'old_sandstone_02',.043,.177,.238)
    surface('aqua',0x266367,.41,0,'rusty_metal_02',.085,.16,.22)
    surface('fret',0x977348,.422,.79,'rusty_metal_02',.168,.121,.247)
    surface('way',0xffc680,.28,0,glow=3.02).cycles.emission_sampling='NONE'
    surface('arclamp',0x85c3ff,.32,.13,glow=1.61).cycles.emission_sampling='NONE'
    surface('lobby',0xffdb97,.2,.09,glow=1.08).cycles.emission_sampling='NONE'
def polar(r,t,z):return (r*cos(t),r*sin(t),z)
def pointg(r,t,z):return (X+r*cos(t),Y+r*sin(t),z)
def deploy(obj,i,N,x=X,y=Y,z=0,theta=0):
    t=tau*i/N+theta
    obj.location=(x,y,z);obj.rotation_euler.z=t;return obj
def array(variants,N,x=X,y=Y,z=0,theta=0):
    for i in range(N):
        p=variants[i%len(variants)]
        deploy(copy(p) if i>=len(variants) else p,i,N,x,y,z,theta)
def dome():
    # The close-up has a true pane and a second, recessed service skin behind its ribs.
    N=40;ARC=tau/N;half=ARC*.5
    pack=[]
    g=Geo('Mother shell')
    g.lathe('span',(X,Y,H),[((R-7)*cos(a),(R-7)*sin(a))for a in np.linspace(0,1.534,54)],320)
    g.finish()
    for seed in range(4):
        rr=random.Random(186+seed)
        g=Geo('Celestial observatory • curtain '+str(seed));B=g.box;M=g.beam;T=g.tube
        def p(t,b,r=R):return V((r*cos(b)*cos(t),r*cos(b)*sin(t),H+r*sin(b)))
        high=1.479
        for i in range(68):
            u=high*i/68;v=high*(i+1)/68
            k=12 if i<47 else 6 if i<60 else 3
            for j in range(k):
                t=ARC*j/k;f=ARC*(j+1)/k
                col='nave' if (j//3+i//8+seed)%4 and rr.random()>.092 else 'nave2'
                g.sheet(col,[p(t,u),p(f,u),p(f,v),p(t,v)])
                if j:
                    M('span',p(t,u-.0003,R+.221),p(t,v+.0003,R+.221),.631,.492)
                    if not j%3:M('fret',p(t,u,R+.476),p(t,v,R+.476),.372,.263)
                M('span',p(t,u,R+.227),p(f,u,R+.227),.53,.88)
                if i%4==0:
                    M('aurum',p(t,u,R+.86),p(f,u,R+.86),.822,.454)
                if rr.random()>.82:
                    t1=lerp(t,f,.14);t2=lerp(t,f,.75)
                    M(rr.choice(['lobby','low','lobby','mist','arclamp']),p(t1,.47*u+.53*v,R+.26),p(t2,.47*u+.53*v,R+.26),rr.uniform(.57,1.36),.271)
                elif not ((3*i+j)%5):
                    a=p(f,u,R+.92);T('aurum',a,a*1.001,.396,6)
            for x,r,w,h,m in [(0,R+1.5,5.561,4.313,'span'),(0,R+3.2,4.39,2.481,'fret'),(-.00341,R+4.9,1.641,1.618,'aurum'),(.00341,R+4.9,1.641,1.618,'aurum'),(0,R+4.,.586,2.411,'or')]:
                M(m,p(x,u-.0014,r),p(x,v+.0014,r),h,w)
            for x in [.0123,ARC-.0123]:
                M('aurum',p(x,u,R+1.121),p(x,v,R+1.121),1.147,.813)
                if i%3==0:
                    T('or',p(x,u,R+1.24),p(.0 if x<.05 else ARC,u,R+5.42),.411,6)
            if i%8==0:
                M('way',p(0,u,R+5.613),p(0,v,R+5.613),.67,.48)
            if i in (0,17,34,51,66):
                for j in range(8):
                    t=ARC*j/8;e=ARC*(j+1)/8
                    for r,m,w in [(R+3.051,'span',6.037),(R+6.067,'aurum',3.931),(R+7.261,'or',1.21)]:
                        M(m,p(t,u,r),p(e,u,r),w,w)
                a=p(0,u,R+5.524)
                g.tube('aurum',p(0,u,R+.31),p(0,u,R+10.16),6.194,10)
                g.tube('fret',p(0,u,R+9.96),p(0,u,R+15.193),5.113,10,3.177)
                g.ball('way',*p(0,u,R+14.367),2.18,n=10,k=6)
        pack.append(g.finish())
    array(pack,N)
    g=Geo('Crown • astronomy needle')
    for r,z,h,m in [(95,1016,17,'span'),(101,1024,5,'aurum'),(92,1028,4,'way'),(86,1033,7,'span'),(71,1043,18,'nave'),(78,1055,4,'or'),(63,1061,9,'fret'),(59,1068,7,'aqua'),(52,1072,4,'aurum'),(38,1085,23,'span'),(41,1092,3,'way'),(21,1103,22,'aurum')]:
        g.cyl(m,X,Y,z,r,h,96)
    for i in range(48):
        a=tau*i/48
        g.cyl('aurum',*pointg(71,a,1044),2.739,26,8)
        if not i%3:
            g.cyl('or',*pointg(89,a,1041),1.483,54,9,'z',.473)
            g.ball('way',*pointg(89,a,1069),1.475,n=9,k=5)
    g.cyl('aurum',X,Y,1144,19,95,22,'z',3.)
    g.cyl('fret',X,Y,1203,2.966,114,16,'z',.708)
    g.ball('signal',X,Y,1258,1.95)
    g.finish()
def base():
    g=Geo('Caldera • city foundation')
    for r,z,h,m in [(670,158,502,'span'),(749,14,261,'hull'),(767,-55,195,'span'),(700,191,122,'nave2'),(807,-76,87,'carbon'),(886,-118,96,'quay')]:
        g.cyl(m,X,Y,z,r,h,256)
    for r,z,h,m in [(636,415,7,'aurum'),(632,407,11,'or'),(676,394,14,'fret'),(672,381,8,'way'),(694,377,8,'span'),(697,359,14,'fret'),(702,353,4,'or'),(677,291,83,'fen'),(707,249,6,'aurum'),(711,238,6,'way'),(714,227,11,'span'),(709,209,13,'fret'),(723,182,19,'nave'),(742,168,17,'span'),(744,162,5,'lobby'),(758,146,18,'or'),(766,131,13,'span'),(775,112,11,'fret'),(821,37,11,'aqua'),(832,33,7,'way'),(849,19,11,'fret'),(861,9,13,'span'),(867,-11,4,'or'),(901,-66,11,'aurum'),(918,-73,6,'lobby')]:
        g.rim(m,X,Y,z,r-53,108,h,288)
    g.finish()
    variants=[]
    for k in range(5):
        g=Geo('Split bays • arcades')
        B=g.box;M=g.beam;T=g.tube;C=g.cyl
        N=80;arc=tau/N
        rr=random.Random(7318+k)
        def f(m,t,r,z,w,d,h):B(m,*polar(r,t,z),d,w,h,t)
        for i in range(3):
            t=arc*i/3
            x,y,_=polar(688,t,0)
            C('nacre',x,y,301,3.931,111,14)
            for z,r,h,m in [(258,5.437,11,'fret'),(262,5.763,2.87,'or'),(270,4.441,2,'fret'),(335,4.558,2.8,'aurum'),(342,5.284,9.181,'fret'),(348,6.933,4.211,'or')]:
                C(m,x,y,z,r,h,16)
            c=t+arc/6
            f('nave',c,678,304,13.981,2.039,104)
            for j in range(5):
                for z in (281,310,329):
                    a=t+arc/3*(j+1)/6
                    f(rr.choice(['lobby','low','low','mist','nave2']) if rr.random()>.44 else 'nave2',a,679.42,z,1.06,.584,rr.uniform(5,16))
                f('fret',a,680,301,.341,.987,97)
            for j in range(10):
                def q(v):
                    return polar(689,c+8.829*cos(v*pi/10)/689,328+8.951*sin(v*pi/10))
                M('aurum',q(j),q(j+1),1.591,1.456,(1,0,0))
            f('hull',t,686,229,6,18,37)
            f('nacre',t,735,103,9,25,72)
        for r,z,h,M in [(666,373,46,36),(706,198,34,36),(749,83,68,49),(816,-7,52,44),(873,-35,29,58)]:
            for i in range(M):
                t=arc*(i+.5)/M
                f('aqua' if i%6==0 else 'span',t,r+1,z,1.31,5.04,h)
                if i%4==0:f('fret',t,r+4.06,z,1.1,2.6,h+2.91)
                for j in range(3):
                    if rr.random()<.26:continue
                    f(rr.choice(['way','lobby','lobby','low','arclamp','nave2']),t,r+5.038,z+(j-1)*.251*h,r*arc/M*.73,.692,rr.uniform(1.7,h*.148))
        for i in range(14):
            c=(i+.51)*arc/14
            f('fret',c,866,52,1.3,11.08,112)
            f('nave',c,861,57,5.07,5.38,92)
            if rr.random()>.45:f('or',c,871,89,1.3,1.06,25)
        for j in range(4):
            a=j*arc/4
            f('span',a,812,56,6.07,96.7,143)
            f('aurum',a,869,52,4.347,4.98,116)
            f('way',a,872,58,1.015,1.971,88)
        for m,z,r,w,d,h in [('nacre',281,698,10,37,203),('span',208,716,22,53,48),('fret',143,749,24,69,31),('nacre',77,818,19,105,123),('span',43,871,18,21,156),('aurum',73,884,12,8,109),('or',71,889,9,8,89),('way',77,893,3,3,84)]:
            f(m,0,r,z,w,d,h)
        for i in range(11):
            f('aurum',0,690+i*2.06,281,14,3.4,191-i*9.27)
        C('nave',710,0,397,11.83,39.77,18)
        C('aurum',710,0,429,10.1,24.182,18,'z',2.781)
        C('or',710,0,447,2.607,16.829,12)
        g.ball('way',710,0,459,1.815)
        variants.append(g.finish())
    array(variants,N)
def edifice():
    palette();dome();base()
def build(a,air):
    set_micro(a);heavens(a,.957,1.221,.573)
    from atmosphere import bounce, vapor
    bounce((-.617,.483,.851),0x78b6eb,3.6,.719)
    bpy.context.scene.cycles.volume_max_steps=81
    edifice()
    from lantern import lanterns
    lanterns()
    import wards
    wards.basin(True)
    wards.bridges();wards.arcade();wards.freight();wards.trim()
    for k,(t,z,r0,l,w,h) in enumerate([(1.42,344,1620,2620,920,308),(3.96,174,1674,2230,1900,364),(.31,122,1302,1240,1820,321),(4.78,617,1863,2680,967,314),(2.861,93,1141,861,1863,216),(.723,551,2433,2914,1341,356),(5.431,194,1168,1590,1061,291)]):
        vapor(pointg(r0,t,z),(l,w,h),.00657,732+k,1.36,.006)
    capital.land()
    import breakwater,firmament,terminus,locks
    firmament.paint()
    breakwater.ringwall(False);breakwater.pinnacles()
    g=Geo('Harbour beyond the old dock')
    g.cyl('bay',X,Y,-123,breakwater.W+71,2,480)
    g.finish()
    terminus.shore();terminus.glint();locks.cores()
    orb=firmament.ark(False)
    orb.rotation_euler=(MX.Rotation(.239,3,'Z')@MX.Rotation(.074,3,'Y')@orb.rotation_euler.to_matrix()).to_euler()
    firmament.lumen(air,a,False)
    bpy.context.scene.render.motion_blur_shutter=.175
    for k,(r,t,z) in enumerate([(4326,.42,487),(5244,-.209,258),(6329,1.16,555),(6578,.735,1987),(7824,1.53,2302)]):
        vapor(pointg(r,t,z),(3135,2261,647),.00147,6173+k,1.32,.0016,ambient=.127)
    air((X,Y,1440),(17884,17453,4982),a.density,0xdceaff,.325)
cams={
'01':(487,412,1892,X,Y,391,32),
'02':(672,-334,1037,X,Y,564,28),
'03':(1493,-194,432,X,6,757,21),
'04':(1376,-71,100,1791,-576,541,23),
'05':(1761,-660,683,X,-303,897,23),
'06':(943,33,-29,X,-530,331,26),
'07':(1214,-637,-14,1615,-452,332,18),
'08':(795,806,164,X,0,303,32),
'09':(1191,-269,508,X,441,493,28),
'10':(492,372,461,X,-126,481,35),
'11':(160,-3,81,X,-370,228,32),
'12':(1811,1018,332,X,-79,834,20)}
