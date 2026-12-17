"""Analytic sky. The sun, atmospheric scattering and the specular reflection share a direction."""
from metal import *
def heavens(a,blue=.18,brightness=.92,halo=1.0):
    w=bpy.context.scene.world;n=w.node_tree
    emission=n.nodes.get('Background')
    T=node(n,'TexCoord',-1560,190)
    # World input is the unit ray; the camera points outwards.
    D=node(n,'SeparateXYZ',-1350,40);link(n,T,D,'Generated')
    C=node(n,'ValToRGB',-1070,-210)
    def op(code,a,b=0):
        q=node(n,'Math',-510,-420,operation=code)
        for idx,u in enumerate([a,b]):
            if type(u) is tuple:link(n,u[0],q,u[1],idx)
            elif hasattr(u,'outputs'):link(n,u,q,0,idx)
            else:q.inputs[idx].default_value=u
        return q
    z=op('ADD',op('MULTIPLY',(D,'Z'),.5),.5)
    link(n,z,C)
    C.color_ramp.interpolation='EASE'
    C.color_ramp.elements.remove(C.color_ramp.elements[1])
    for j,(p,c) in enumerate([(0.,0x21384c),(.38,0x334b58),(.466,0x8f969a),(.494,0xffddad),(.507,0xb9cfda),(.552,0x688fac),(.642,0x325d79),(.788,0x1c384e),(.975,0x102839)]):
        elem=C.color_ramp.elements.new(p) if j else C.color_ramp.elements[0];elem.position=p;elem.color=rgba(c)
    S=V(tuple(map(float,a.sun.split(',')))).normalized()
    U=node(n,'VectorMath',-850,220,operation='DOT_PRODUCT')
    U.inputs[1].default_value=tuple(S);link(n,T,U,'Generated')
    def mix(id,c,d,f):
        t=node(n,'MixRGB',-20,157,blend_type=id);t.use_clamp=False
        if hasattr(f,'outputs'):link(n,f,t)
        else:t.inputs[0].default_value=f
        for i,v in [(1,c),(2,d)]:
            if hasattr(v,'outputs'):link(n,v,t,0,i)
            else:t.inputs[i].default_value=(*v,1)
        return t
    u=op('MAXIMUM',(U,'Value'),0)
    col=mix('MULTIPLY',C,(1.49*brightness,1.59*brightness,1.79*brightness),1)
    for k,v in [(5,(.512,.231,.043)),(26,(1.22,.429,.091)),(184,(2.65,1.054,.34)),(1789,(6.44,3.616,1.201)),(9286,(39,28,18))]:
        col=mix('ADD',col,tuple(x*halo for x in v),op('POWER',u,k))
    Q=node(n,'LightPath',98,-198)
    wb=node(n,'Background',427,-11)
    link(n,col,wb)
    wb.inputs[1].default_value=a.sky*2.41
    # Preserve Belfast's varied window reflections in the steel.
    emission.inputs[1].default_value=a.sky*.87
    m=node(n,'MixShader',692,0)
    f=op('MAXIMUM',(Q,'Is Camera Ray'),op('MAXIMUM',(Q,'Is Volume Scatter Ray'),blue))
    link(n,f,m);link(n,emission,m,0,1);link(n,wb,m,0,2)
    link(n,m,n.nodes.get('World Output'))
    return S
def set_micro(a):
    s=bpy.context.scene
    s.camera.data.clip_end=230000
    s.camera.data.clip_start=.15
    s.cycles.sample_clamp_direct=12
    s.cycles.max_bounces=4;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=3
    s.cycles.blur_glossy=.3
def bounce(direction=(-.64,.454,.815),tint=0x6ea7f9,strength=2.48,angle=.38):
    sun=bpy.data.lights.new('High arctic sky • fill','SUN')
    sun.energy=strength;sun.angle=angle;sun.color=color(tint)
    sun.specular_factor=.68
    ob=bpy.data.objects.new('Cobalt sky',sun)
    bpy.context.scene.collection.objects.link(ob)
    ob.location=V(direction).normalized()*360
    ob.rotation_euler=(-ob.location).to_track_quat('-Z','Y').to_euler()
def vapor(loc,span,density,seed=0,scale=1,drift=0,label='Rolling cloud',ambient=.244,tint=0xb2cdeb,edge_depth=0):
    # Analytic volume; soft falloff at all six boundaries.
    name='Vapour cores '+str(seed)
    m=surface(name,0x222222)
    t=m.node_tree;t.nodes.remove(t.nodes.get('Principled BSDF'))
    tc=node(t,'TexCoord')
    def scalar(code,a,b):
        q=node(t,'Math',operation=code)
        for j,x in enumerate([a,b]):
            if type(x)==tuple:link(t,x[0],q,x[1],j)
            elif hasattr(x,'outputs'):link(t,x,q,0,j)
            else:q.inputs[j].default_value=x
        return q
    def vector(mode,a,b):
        q=node(t,'VectorMath',operation=mode)
        if type(a)==tuple:link(t,a[0],q,a[1])
        else:link(t,a,q)
        if type(b) is tuple:q.inputs[1].default_value=b
        elif b:link(t,b,q,0,1)
        return q
    offset=vector('SUBTRACT',(tc,'Generated'),(.5,.5,.5))
    fall=vector('LENGTH',offset,None)
    pos=vector('ADD',(tc,'Generated'),(seed*.314,-seed*.413,seed*.296))
    if drift:pos.inputs[1].driver_add('default_value',0).driver.expression=f'{seed*.314} + (frame-201)*{drift/24}'
    mat=vector('MULTIPLY',pos,(3.88*scale,3.92*span[1]/span[0]*scale,1.21*scale))
    f=node(t,'TexNoise');link(t,mat,f)
    f.inputs['Scale'].default_value=1.46;f.inputs['Detail'].default_value=5.6;f.inputs['Roughness'].default_value=.664
    f.inputs['Distortion'].default_value=.18
    edge=scalar('MULTIPLY',(fall,'Value'),1.13)
    a=scalar('SUBTRACT',f,scalar('ADD',edge,.211))
    if edge_depth:
        # Smooth billows and fine-scale erosion. The existing large isosurface clips
        # the fine turbulence; no disconnected specks outside the bank.
        cell=node(t,'TexVoronoi');link(t,mat,cell);cell.inputs['Scale'].default_value=1.37
        detail=node(t,'TexNoise');link(t,mat,detail);detail.inputs['Scale'].default_value=5.54
        detail.inputs['Roughness'].default_value=.678;detail.inputs['Detail'].default_value=5
        a=scalar('ADD',scalar('MULTIPLY',f,.834),scalar('MULTIPLY',scalar('SUBTRACT',.924,cell),.173))
        a=scalar('ADD',a,scalar('MULTIPLY',scalar('SUBTRACT',detail,.47),.342))
        a=scalar('SUBTRACT',a,scalar('ADD',edge,.143))
    q=scalar('MAXIMUM',a,0)
    u=scalar('MULTIPLY',scalar('MULTIPLY',q,q),density*52)
    bs=node(t,'VolumeScatter');bs.inputs['Anisotropy'].default_value=.44;bs.inputs['Color'].default_value=rgba(0xfcfdff)
    link(t,u,bs,0,'Density')
    # Low-frequency in-scatter from overcast sky, in the same heterogeneous medium.
    amb=node(t,'Emission')
    amb.inputs[0].default_value=rgba(tint)
    if edge_depth:
        z=node(t,'SeparateXYZ');link(t,tc,z,'Generated')
        slope=scalar('MAXIMUM',scalar('SUBTRACT',(z,'Z'),.23),0)
        fall=scalar('MAXIMUM',scalar('SUBTRACT',1,scalar('MULTIPLY',q,3.1)),.0)
        illumination=scalar('ADD',.034,scalar('MULTIPLY',scalar('ADD',slope,scalar('MULTIPLY',fall,.5)),ambient))
        link(t,scalar('MULTIPLY',u,illumination),amb,0,'Strength')
    else:link(t,scalar('MULTIPLY',u,ambient),amb,0,'Strength')
    comb=node(t,'AddShader')
    link(t,amb,comb);link(t,bs,comb,0,1)
    link(t,comb,t.nodes.get('Material Output'),0,'Volume')
    m.cycles.volume_step_rate=.768 if edge_depth else 1.6
    g=Geo(label)
    g.box(name,0,0,0,*span)
    ob=g.finish();ob.location=loc;ob.display_type='WIRE';return ob
