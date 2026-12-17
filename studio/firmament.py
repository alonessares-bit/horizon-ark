"""Orbital habitat. A perforated sphere, with concentric inhabited terraces inside its bore."""
from metal import *
from atmosphere import heavens,set_micro,bounce,vapor
from basilica import palette,polar
from wards import lights
ORG=V((47400.,13700.,17480.))
D=V((-.851,-.321,-.271)).normalized()
U=V((0,0,1)).cross(D).normalized()
UP=D.cross(U)
R=20700.
A=.489
J=R*sin(A)
H=R*cos(A)
def paint():
    if 'palladium' in mats:return
    palette();lights()
    surface('toll',0x1e292f,.456,.53,'rusty_metal_02',.00069,22,.22)
    surface('rim',0x8c826e,.46,.608,'concrete_wall_007',.006,3.27,.186)
    surface('pressure',0x365163,.49,.29,'rusty_metal_02',.006,5.71,.261)
    surface('relay',0xeaa263,.617,.1,glow=.462).cycles.emission_sampling='NONE'
    surface('filament',0xffce97,.531,glow=2.261).cycles.emission_sampling='NONE'
    surface('signalwhite',0xc4d6fa,.42,.11,glow=.68).cycles.emission_sampling='NONE'
    surface('magnesium',0xffd2ae,.4,glow=4.171).cycles.emission_sampling='NONE'
    # Project two material scales onto the machined moon. Voronoi boundaries are
    # thermal seams, and folded high-frequency noises break the polar ice line.
    for i,(col,r) in enumerate([(0x617884,.452),(0x395661,.52),(0x81929c,.409)]):
        m=surface('palladium'+('' if i==0 else str(i)),col,r,.341)
        n=m.node_tree;b=n.nodes.get('Principled BSDF')
        m.cycles.emission_sampling='NONE'
        tc=node(n,'TexCoord',-1300,60)
        def mathnode(mode,a,c):
            q=node(n,'Math',operation=mode)
            for j,u in enumerate([a,c]):
                if type(u)==tuple:link(n,u[0],q,u[1],j)
                elif hasattr(u,'outputs'):link(n,u,q,0,j)
                else:q.inputs[j].default_value=u
            return q
        mul=lambda a,c:mathnode('MULTIPLY',a,c)
        add=lambda a,c:mathnode('ADD',a,c)
        sub=lambda a,c:mathnode('SUBTRACT',a,c)
        def mix(a,c,f):
            m=node(n,'MixRGB')
            link(n,f,m)
            for j,u in [(1,a),(2,c)]:
                if hasattr(u,'outputs'):link(n,u,m,0,j)
                else:m.inputs[j].default_value=rgba(u)
            return m
        def noise(scale,rough,d,dist):
            v=node(n,'TexNoise');link(n,tc,v,'Object')
            for k,val in [('Scale',scale),('Detail',d),('Roughness',rough),('Distortion',dist)]:v.inputs[k].default_value=val
            return v
        def line(s,r):
            v=node(n,'TexVoronoi',feature='DISTANCE_TO_EDGE')
            v.inputs['Scale'].default_value=s;v.inputs['Randomness'].default_value=r;link(n,tc,v,'Object');return v
        patina=noise(.000384,.684,9.18,.216);fine=noise(.00351,.591,5.34,.137)
        c=noise(.000139,.657,7.21,.831)
        grooved=mathnode('ABSOLUTE',sub(patina,.455),0)
        limits=mathnode('MINIMUM',mul(grooved,8.1),1)
        edge=mathnode('LESS_THAN',line(.00121,.121),.023)
        edge2=mathnode('LESS_THAN',line(.00416,.048),.031)
        t=mix(0x182b34,col,add(mul(limits,.73),mul(fine,.56)))
        v=mathnode('MINIMUM',mathnode('MAXIMUM',mul(sub(c,.518),9.31),0),.91)
        t=mix(t,0xb3c0c3,mul(v,limits))
        t=mix(t,0x0b1726,add(mul(edge,.71),mul(edge2,.35)))
        link(n,t,b,0,'Base Color')
        link(n,add(mul(fine,.431),.207),b,0,'Roughness')
        h=add(add(mul(grooved,1.41),mul(fine,.207)),mul(v,.641))
        f=node(n,'Bump',-253,-671);f.inputs['Strength'].default_value=.719;f.inputs['Distance'].default_value=317
        link(n,h,f,0,'Height')
        g=node(n,'Bump',118,-516);g.inputs['Strength'].default_value=.421;g.inputs['Distance'].default_value=37.1
        link(n,f,g,0,'Normal');link(n,sub(fine,add(mul(edge,.314),mul(edge2,.213))),g,0,'Height')
        link(n,g,b,0,'Normal')
        spark=mul(mathnode('GREATER_THAN',noise(.018,.49,1.2,.014),.738),mathnode('GREATER_THAN',fine,.551))
        link(n,add(mul(spark,1.87),.0031),b,0,'Emission Strength')
        b.inputs['Emission Color'].default_value=rgba(0xffd1a2)
    surface('graycity',0x476277,.388,.63,'concrete_wall_007',.013,3.37,.223)
    surface('windows',0x16303f,.324,.472,'~',.005,1.48,.213,glow=.051)
def seas():
    g=Geo('Crystalline hull')
    g.lathe('palladium',(0,0,0),[(R*sin(a),R*cos(a))for a in np.linspace(pi-A,A,218)],580)
    g.finish()
    # Equatorial maintenance collars composed of separate radially stepped hull belts.
    rr=random.Random(7817)
    g=Geo('Pressure trenches')
    for a in [.509,.569,.582,.728,.762,.834,1.164,1.336,1.394,1.651,1.67,1.734,1.887,2.21]:
        r=R*sin(a);h=R*cos(a)
        w=rr.uniform(23,121)
        g.tor('toll',0,0,h,r,w,382,7)
        g.tor('pressure',0,0,h+w*.56,r+w*.527,w*.518,382,7)
        g.tor('rim',0,0,h-w*.582,r+w*.561,w*.216,382,5)
        for j in range(40):
            t=rr.random()*tau
            if j%5==0:g.rim('signalwhite' if j%10 else 'relay',0,0,h,r+w,w*.388,11,8,'z',rr.uniform(.012,.044),t)
            g.box('toll',*polar(r+w,t,h),w*rr.uniform(.46,1.29),rr.uniform(54,338),w*1.64,t)
    g.finish()
    # Discontinuous fields of individual ablation tiles and city nodes.
    g=Geo('Continental plates')
    for i in range(15032):
        t=rr.random()*tau
        a=rr.uniform(A+.012,2.126)
        width=rr.uniform(19,291);length=width*rr.uniform(.34,2.613);h=rr.uniform(14,77)
        v=rr.choices(['toll','palladium1','palladium2','pressure','rim'],[2,5,4,3,1])[0]
        g.box(v,*polar(R*sin(a),t,R*cos(a)),width,length,h,t,a)
        if i%7==0:
            g.box(rr.choice(['relay','relay','signalwhite']),*polar((R+h*.54)*sin(a),t,(R+h*.54)*cos(a)),width*.061,length*.483,6,t,a)
    g.finish()
def throat(fine=True):
    # The bare aperture is nine kilometres in radius. There is a real sightline through it.
    rr=random.Random(34152)
    g=Geo('Keel • shadowed core')
    g.rim('toll',0,0,0,J+187,471,2*H,346)
    for s in [-1,1]:
        for r,d,h,m,o in [(J+121,614,413,'toll',17),(J+216,289,417,'palladium2',151),(J+58,71,79,'rim',311),(J-216,247,322,'pressure',0),(J-377,78,75,'rim',111),(J-498,166,93,'toll',-101),(J-568,84,62,'fret',-62),(J-611,23,11,'relay',-88)]:
            g.rim(m,0,0,s*(H+o),r,d,h,452)
        g.rim('toll',0,0,s*(H-1413),J-476,1164,2671,415)
    for i in range(-35,36):
        z=464*i
        r=J-802-rr.uniform(131,494)
        d=rr.uniform(123,741)
        if not i%6:d+=854;r-=821
        g.rim('toll' if i%2==0 else 'pressure',0,0,z,r,d,rr.uniform(125,388),314)
        if i%3==0:
            g.rim('rim',0,0,z+71,r-d*.492,63,81,314)
            g.rim('relay',0,0,z-57,r-d*.51,27,17,314)
    g.finish()
    # Each longitudinal bay has balcony lights, maintenance ribs and a forest of towers.
    N=48
    variants=[]
    for k in range(8 if fine else 3):
        g=Geo('Habitats • '+str(k))
        B=g.box;M=g.beam
        for j in range(25):
            t=tau*j/(N*25)
            z=H+rr.uniform(80,268)
            w=rr.uniform(23,52)
            B(rr.choice(['rim','pressure','toll']),*polar(J-376,t,z),rr.uniform(527,1641),w,rr.uniform(91,344),t)
            if not j%3:
                B(rr.choice(['filament','toll','rim']),*polar(J-475,t,z+182),rr.uniform(181,447),w*.49,21,t)
                B('toll',*polar(J-332,t,z+138),151,163,91,t)
            if not j%2:
                B('rim',*polar(J-635,t,H-279),732,71,534,t)
                B('toll',*polar(J-699,t,H-1667),1095,86,2416,t)
        for i in range(248 if fine else 179):
            t=rr.random()*tau/N
            depth=H-rr.choice([rr.random()*2*H, rr.random()*6187])
            r=J-rr.uniform(90,1291)
            size=rr.uniform(63,413)
            length=rr.uniform(167,1821)
            e=rr.choices(['pressure','graycity','toll','carbon','fret'],[4,2,3,2,1])[0]
            B(e,*polar(r,t,depth),length,size*.373,size,t)
            r0=r-length*.494
            B('rim' if i%4 else 'pressure',*polar(r0,t,depth),126,size*.41,size*.74,t)
            if i%4!=1:
                m=rr.choice(['relay','relay','filament','signalwhite'])
                h=rr.uniform(.08,.36)*size
                B(m,*polar(r0-74,t,depth),10,26,h,t)
                if i%12==4:
                    B('toll',*polar(r0-177,t,depth),386,69,151,t)
                    B('magnesium',*polar(r0-391,t,depth),22,59,23,t)
        for i in range(17 if fine else 7):
            t=rr.uniform(0,tau/N);z=rr.uniform(-13686,14571)
            r=rr.uniform(5531,8389)
            B('graycity',*polar(r,t,z),2322,161,450,t)
            B('rim',*polar(r,t,z+206),2528,183,93,t)
            for j in range(16):
                if rr.random()<.341:continue
                B(rr.choice(['relay','pressure','toll','filament','pressure']),*polar(r+119*(j-8),t,z+260),rr.uniform(13,53),rr.uniform(29,101),rr.uniform(14,34),t)
            B('toll',*polar(r-1214,t,z),146,193,469,t)
            if fine:
                from bore import turret,gothic
                (turret if i%3 else gothic)(g,r-1208,t,z,rr.uniform(151,231),rr)
        if fine:
            from bore import city
            city(g,k,N,H,J)
        variants.append(g.finish())
    from basilica import array
    array(variants,N,0,0,0)
def ark(fine=True):
    paint()
    scene=bpy.context.scene
    existing=set(scene.objects.keys())
    seas();throat(fine)
    if fine:
        from bore import drydocks
        drydocks(R,H,J)
    root=bpy.data.objects.new('Ark • north pole',None);scene.collection.objects.link(root)
    root.location=ORG
    root.rotation_euler=MX((U,UP,D)).transposed().to_euler()
    for ob in scene.objects:
        if ob!=root and ob.name not in existing:
            ob.parent=root
    return root
def sky(a,stars=True,dim=.27):
    set_micro(a)
    d=heavens(a,.969,.571,.392)
    cam=bpy.context.scene.camera
    bpy.context.scene.cycles.volume_max_steps=103
    cam.data.clip_start=.62
    bpy.data.lights['Spring tide • 17:42'].color=color(0xffdfad)
    bounce((-.438,.175,.844),0x8fc9ff,dim*4.36,.897)
    if stars:
        g=Geo('Deep star field')
        rr=random.Random(31571)
        for i in range(6472):
            a=rr.random()*tau;b=rr.uniform(.013,1.191)
            p=V(polar(158000*cos(b),a,158000*sin(b)))
            r=rr.uniform(14,41)+rr.random()**13*62
            u=V((-sin(a),cos(a),0))*r;v=p.normalized().cross(u)
            g.sheet('mist' if i%9 else 'ivory',[p+u,p+v,p-u,p-v])
        g.finish().visible_shadow=False
    return d
def build(a,air):
    sky(a);ark();lumen(air,a)
    mist(a,air)
cams={'01':(90,0,3135,47400,13700,17480,36),'02':(490,759,1500,47400,13571,11316,31),'03':(790,-3801,2336,47400,21888,19141,44),
'04':(16164,-4708,13310,47500,13390,18275,25),'05':(22343,24115,10891,47893,11516,13175,21),'06':(17437,1614,4595,47643,9302,17821,34),
'07':(28011,2155,14985,46961,13611,17135,28),'08':(31029,-3837,21411,37600,11633,20782,19),'09':(-3546,-9717,406,47622,6283,11667,32)}
def mist(a,air):
    if a.density>0:
        air((0,0,5300),(24100,24500,14139),a.density,0xf0f6ff,.18)
def lumen(air,a,scatter=True):
    # A catching rim and a tenuous scattering atmosphere within the hollow core.
    if scatter:
        air(tuple(ORG),(22400,22100,46100),.00000246,0xbed9ff,.049)
        obj=next(ob for ob in bpy.context.scene.objects if ob.name.startswith('Air column'))
        obj.data.transform(MX.Translation(-ORG))
        obj.location=ORG;obj.rotation_euler=MX((U,UP,D)).transposed().to_euler()
    for i in range(8):
        t=i*tau/8
        pos=ORG+D*(11424+sin(t*3)*8603)
        target=pos+U*cos(t)*7311+UP*sin(t)*7311
        area('Interior city bounce',pos,target,9.82e8,0xffb779 if i%3 else 0x75b4ff,3944,6689)
    area('Crescent',ORG+UP*25820+U*24316+D*3536,ORG,4.12e10,0xb5d7ff,9304,24760)
    area('Terminator',ORG+UP*20912+D*21360,ORG,4.87e9,0xb4dcff,12984,18732)
