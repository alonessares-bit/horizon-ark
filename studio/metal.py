"""Meridian. Architectural kit in metres. Z up, +Y down the arcade, +X to the water."""
import bpy, random, math, sys, os, time
from pathlib import Path
from math import pi, sin, cos, atan2, hypot, sqrt, tau, radians, degrees
from mathutils import Vector as V, Matrix as MX, Euler
import numpy as np
here=Path(__file__).resolve().parent
tex=here/'tex'
CACHE=Path(os.environ.get('MERIDIAN',Path.home()/'Meridian-Cache'))
rng=random.Random(19980618)
rnd=rng.random
pick=rng.choice
def sat(x):return min(max(x,0.),1.)
def curve(x):x=sat(x);return x*x*(3.-2.*x)
def lerp(a,b,t):return a+(b-a)*t
def color(c):
    if not isinstance(c,(str,int)):return tuple(c)
    if isinstance(c,str):c=int(c.replace('#',''),16)
    return tuple(((min(255,(c>>i)&255)/255+.055)/1.055)**2.4 for i in (16,8,0))
def rgba(c):return (*color(c)[:3],1.)
mats={}
def node(tree,id,x=0,y=0,**kw):
    a=tree.nodes.new('ShaderNode'+id);a.location=(x,y)
    for k,v in kw.items():setattr(a,k,v)
    return a
def link(tree,a,b,fr=0,to=0): tree.links.new(a.outputs[fr],b.inputs[to])
def prop(mat,**kv):
    n=mat.node_tree.nodes.get('Principled BSDF')
    if n:
        for k,v in kv.items():n.inputs[k.replace('_',' ')].default_value=v
    return mat
def surface(key,col,r=.38,metal=0,kind='',scale=1.,bump=.01,var=.13,glow=0,**options):
    m=bpy.data.materials.new(key);mats[key]=m;m.diffuse_color=rgba(col)
    if not m.use_nodes:m.use_nodes=True
    tree=m.node_tree;b=tree.nodes.get('Principled BSDF')
    prop(m,Base_Color=rgba(col),Metallic=metal,Roughness=r,**options)
    if glow:prop(m,Emission_Color=rgba(col),Emission_Strength=glow)
    if kind:
        tc=node(tree,'TexCoord',-1340,120)
        s=node(tree,'VectorMath',-1150,120,operation='MULTIPLY')
        link(tree,tc,s,'Object');s.inputs[1].default_value=(scale,)*3 if type(scale) in (int,float) else tuple(scale)
        if kind.startswith('~'):
            noise=node(tree,'TexNoise',-950,60);link(tree,s,noise);noise.inputs['Scale'].default_value=1
            noise.inputs['Detail'].default_value=4.3;noise.inputs['Roughness'].default_value=.68
            mask=noise;albedo=noise
        else:
            def scan(p,dc):
                a=node(tree,'TexImage',-940,dc,projection='BOX',projection_blend=.16)
                a.image=bpy.data.images.load(str(tex/(kind+'_'+p+'.jpg')),check_existing=True)
                if p!='Diffuse':a.image.colorspace_settings.name='Non-Color'
                link(tree,s,a);return a
            albedo=scan('Diffuse',300);mask=scan('Rough',-50)
        def mapto(src,v1,v2,pos):
            z=node(tree,'MapRange',-610,pos)
            link(tree,src,z)
            z.inputs['From Min'].default_value=.17
            z.inputs['From Max'].default_value=.85
            z.inputs['To Min'].default_value=v1
            z.inputs['To Max'].default_value=v2
            return z
        # Scratches affect specular width, pigment and microfacet normals together.
        rm=mapto(mask,max(.055,r-var),min(.98,r+var),-72); link(tree,rm,b,0,'Roughness')
        tint=node(tree,'MixRGB',-344,242,blend_type='MULTIPLY');tint.inputs[0].default_value=1;tint.inputs[1].default_value=rgba(col)
        mul=mapto(albedo,.60 if metal else .41,1.25 if kind.startswith('~') else 1.79,305)
        if not kind.startswith('~'):
            mul.inputs['From Min'].default_value=.012;mul.inputs['From Max'].default_value=.45
        link(tree,mul,tint,0,2);link(tree,tint,b,0,'Base Color')
        if bump:
            bu=node(tree,'Bump',-300,-260);bu.inputs['Strength'].default_value=.33;bu.inputs['Distance'].default_value=bump
            link(tree,albedo,bu,0,'Height');link(tree,bu,b,0,'Normal')
    return m
def thin(key,tint,mirror=.052,rough=.08):
    m=surface(key,tint,rough,1)
    n=m.node_tree
    g=node(n,'BsdfTransparent',-250,-450);g.inputs[0].default_value=rgba(tint)
    f=node(n,'Fresnel',-410,330);f.inputs['IOR'].default_value=1.43
    c=node(n,'Math',-120,340,operation='MAXIMUM');c.inputs[1].default_value=mirror;link(n,f,c)
    t=node(n,'MixShader',310,0);link(n,c,t);link(n,g,t,0,1)
    link(n,n.nodes.get('Principled BSDF'),t,0,2);link(n,t,n.nodes.get('Material Output'))
    return m
def init():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    mats.clear();rng.seed(19980618)
    surface('brass',0xdeb26d,.245,1,'~',11,.002,.119)
    surface('oldgold',0xc49b62,.35,1,'rusty_metal_02',.89,.017,.198)
    surface('gold',0xffcf83,.16,1,'~',48,.0006,.085)
    surface('plate',0xbaa27f,.42,1,'rusty_metal_02',.4,.035,.21)
    surface('nickel',0xe2e4e3,.216,1,'~',(13,79,27),.001,.105)
    surface('steel',0x88919a,.39,1,'~',4.4,.016,.23)
    surface('iron',0x27363a,.32,0,'~',6.6,.007,.154,Coat_Weight=.34,Coat_Roughness=.34)
    surface('black',0x1a2022,.294,0,'~',8.3,.008,.165)
    surface('rubber',0x211f1f,.63,0,'~',65,.0015)
    surface('jade',0x135052,.25,0,'~',5,.008,.15,Coat_Weight=.46,Coat_Roughness=.164)
    surface('sea',0x246465,.46,0,'rusty_metal_02',.24,.028,.177)
    surface('teal',0x194850,.355,0,'~',6,.003,.15,Coat_Weight=.38)
    surface('red',0x8c2c21,.285,0,'~',12,.002,.165,Coat_Weight=.45)
    surface('merlot',0x672123,.5,0,'~',33,.003,.12,Sheen_Weight=.37)
    surface('fabric',0xe2c893,.68,0,'~',34,.019,.12)
    surface('dark',0x484543,.36,0,'old_sandstone_02',.57,.024,.16)
    surface('clay',0xc3ac88,.59,0,'old_sandstone_02',.34,.021,.14)
    surface('stucco',0xd3be9d,.64,0,'concrete_wall_007',.43,.013,.166)
    surface('granite',0x696363,.48,0,'concrete_wall_007',.33,.046,.19)
    surface('wood',0x914f2d,.29,0,'lacquered_cherry_wood',(.49,1,1.22),.004,.2,Coat_Weight=.29)
    surface('walnut',0x67361f,.314,0,'lacquered_cherry_wood',(.6,.62,1.46),.003,.161,Coat_Weight=.38)
    surface('cream',0xe0d2af,.274,0,'~',14,.003,.11,Coat_Weight=.36)
    surface('porcelain',0xf8ead2,.184,0,'~',41,.0003,.087,Coat_Weight=.25)
    surface('obsidian',0x293339,.26,0,'marble_cliff_02',.39,.008,.19,Coat_Weight=.16,Coat_Roughness=.18)
    surface('agate',0xc3a987,.258,0,'marble_cliff_02',.3,.009,.19,Coat_Weight=.18,Coat_Roughness=.21)
    for i in range(5):
        base=color(0x817265 if i>2 else 0x555457)
        surface('floor'+str(i),[b*(.82+i*.063) for b in base],.218+.017*i,0,'concrete_wall_007',.49,.009,.176,Coat_Weight=.13,Coat_Roughness=.24)
    surface('ink',0x111112,.5)
    thin('pane',0xe3eeeb,.058,.08);thin('skylight',0xe7f3f5,.048,.17)
    for name,tint,L in [('goldline',0xffcc76,3.8),('warm',0xffbb63,7.5),('ember',0xffb45a,19.),('lamp',0xffcd82,44.),('sun',0xffe1a2,88.),('signal',0xff380b,12.),('mist',0xafdaff,1.4),('frost',0xffd693,2.2),('ivory',0xffe6b4,.6),('candle',0xff7c2b,2.1),('dial',0xffd493,1.04)]:
        a=surface(name,tint,.31,0,glow=L)
        if L<8:a.cycles.emission_sampling='NONE'
    return bpy.context.scene
# Geometry is batched by assembly. Edges are shaped in metres, independently of zoom.
class Geo:
    def __init__(self,name='set'):
        self.name=name;self.v=[];self.f=[];self.mi=[];self.keys={};self.sm=[]
    def mat(self,m):
        if m not in self.keys:self.keys[m]=len(self.keys)
        return self.keys[m]
    def face(self,idx,m,sm=False):
        self.f.append(idx);self.mi.append(self.mat(m));self.sm.append(sm)
    def emit(self,vs,fs,m,sm=False):
        i=len(self.v);self.v.extend(vs)
        self.f.extend(tuple(i+k for k in f) for f in fs)
        self.mi.extend([self.mat(m)]*len(fs));self.sm.extend([sm]*len(fs))
    def finish(self,origin=None,bevel=0.,parent=None):
        if not self.f:raise RuntimeError('empty '+self.name)
        g=bpy.data.meshes.new(self.name)
        if origin:
            a,b,c=origin;self.v=[(x-a,y-b,z-c) for x,y,z in self.v]
        g.from_pydata(self.v,[],self.f)
        for k in self.keys:g.materials.append(mats[k])
        if len(self.keys)>1:g.polygons.foreach_set('material_index',np.array(self.mi,dtype=np.int32))
        if any(self.sm):g.polygons.foreach_set('use_smooth',np.array(self.sm,dtype=np.bool_))
        g.update()
        ob=bpy.data.objects.new(self.name,g);bpy.context.collection.objects.link(ob)
        if origin:ob.location=origin
        if parent:ob.parent=parent
        if bevel:
            m=ob.modifiers.new('Caught light','BEVEL');m.width=bevel;m.segments=2;m.limit_method='ANGLE';m.angle_limit=.63;m.use_clamp_overlap=True;m.harden_normals=True
        self.v.clear();self.f.clear();self.mi.clear();self.sm.clear();self.keys={}
        return ob
    def box(self,m,x,y,z,w,d,h,rz=0.,ry=0.,rx=0.):
        a,b,c=w*.5,d*.5,h*.5
        if rx or ry:
            R=Euler((rx,ry,rz)).to_matrix();u=R@V((a,0,0));v=R@V((0,b,0));t=R@V((0,0,c))
            self.block(m,(x,y,z),u,v,t)
        else:
            s,c0=sin(rz),cos(rz);ax=a*c0;ay=a*s;bx=-b*s;by=b*c0
            p=[(x-ax-bx,y-ay-by),(x+ax-bx,y+ay-by),(x+ax+bx,y+ay+by),(x-ax+bx,y-ay+by)]
            self.emit([(u,v,z-c)for u,v in p]+[(u,v,z+c)for u,v in p],faces6,m)
    def block(self,m,p,u,v,w):
        p,u,v,w=map(V,(p,u,v,w))
        self.emit([tuple(a) for a in [p-u-v-w,p+u-v-w,p+u+v-w,p-u+v-w,p-u-v+w,p+u-v+w,p+u+v+w,p-u+v+w]],faces6,m)
    def beam(self,m,p,q,r,d=0,axis=(0,1,0)):
        p=V(p);q=V(q);u=(q-p)*.5
        if u.length<.00001:return
        v=V(axis).cross(u)
        if v.length<.0001:v=V((1,0,0)).cross(u)
        if v.length<.0001:v=V((0,0,1)).cross(u)
        v.normalize();w=u.cross(v).normalized()
        self.block(m,(p+q)*.5,u,v*(r*.5),w*((d or r)*.5))
    def lathe(self,m,pos,profile,n=32,axis='z',sm=True,span=tau,start=0,cap=False,offset=0):
        x,y,z=pos;p=len(profile);j=len(self.v);full=abs(span-tau)<.00001
        if type(axis)!=str:
            W=V(axis).normalized();U=W.orthogonal().normalized();Z=W.cross(U);P=V(pos)
        for a in range(n+(0 if full else 1)):
            t=start+span*a/n;c=cos(t);s=sin(t)
            if axis=='z':self.v.extend((x+r*c,y+r*s,z+h+offset) for r,h in profile)
            elif axis=='y':self.v.extend((x+r*c,y+h+offset,z-r*s) for r,h in profile)
            elif axis=='x':self.v.extend((x+h+offset,y+r*c,z+r*s) for r,h in profile)
            else:
                A=U*c+Z*s
                self.v.extend(tuple(P+A*r+W*(h+offset)) for r,h in profile)
        for a in range(n):
            x=j+p*a;y=j+p*((a+1)%n if full else a+1)
            for i in range(p-1):self.face((x+i,y+i,y+i+1,x+i+1),m,sm)
        if cap and full:
            self.face(tuple(j+q*p for q in reversed(range(n))),m);self.face(tuple(j+p-1+q*p for q in range(n)),m)
    def cyl(self,m,x,y,z,r,h,n=20,axis='z',r2=None,sm=True):
        self.lathe(m,(x,y,z),[(r,-h/2),(r if r2==None else r2,h/2)],n,axis,sm,cap=True)
    def tube(self,m,p,q,r,n=8,r2=None):
        a,b=V(p),V(q);h=(b-a).length
        if h<.00001:return
        self.lathe(m,p,[(r,0),(r2 if r2!=None else r,h)],n,b-a,True,cap=True)
    def tor(self,m,x,y,z,r,t,n=48,k=7,axis='z',span=tau,start=0):
        self.lathe(m,(x,y,z),[(r+t*cos(tau*i/k),t*sin(tau*i/k)) for i in range(k+1)],n,axis,True,span,start)
    def rim(self,m,x,y,z,r,w,h,n=64,axis='z',span=tau,start=0):
        self.lathe(m,(x,y,z),[(r+w*.5,-h*.5),(r+w*.5,h*.5),(r-w*.5,h*.5),(r-w*.5,-h*.5),(r+w*.5,-h*.5)],n,axis,False,span,start)
    def ball(self,m,x,y,z,r,d=None,h=None,n=12,k=8):
        self.emit([(x+r*cos(a*tau/n)*sin(i*pi/k),y+(d or r)*sin(a*tau/n)*sin(i*pi/k),z-(h or r)*cos(i*pi/k))for i in range(k+1)for a in range(n)],[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j)for i in range(k) for j in range(n)],m,True)
    def sheet(self,m,corners):
        i=len(self.v);self.v.extend(corners);self.face(tuple(range(i,i+len(corners))),m)
faces6=((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))
def copy(ob,at=None,rz=None,name=None):
    c=ob.copy();bpy.context.collection.objects.link(c)
    if at!=None:c.location=at
    if rz!=None:c.rotation_euler.z=rz
    if name:c.name=name
    return c
def area(name,loc,target,power,col,size,depth=None,spot=0):
    light=bpy.data.lights.new(name,'SPOT' if spot else 'AREA')
    light.energy=power;light.color=color(col)
    if spot:light.spot_size=spot;light.spot_blend=.55;light.shadow_soft_size=size
    elif depth:light.shape='RECTANGLE';light.size=size;light.size_y=depth
    else:light.shape='DISK';light.size=size
    obj=bpy.data.objects.new(name,light);bpy.context.collection.objects.link(obj);obj.location=loc
    obj.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler()
    return obj
def point(loc,power,col,r):
    light=bpy.data.lights.new('Local pool','POINT');light.energy=power;light.color=color(col);light.shadow_soft_size=r
    ob=bpy.data.objects.new('Lightbulb',light);bpy.context.collection.objects.link(ob);ob.location=loc
    return ob
def text(body,mat,p,size,rot=(pi/2,0,0),face='BASKVILL.TTF',depth=.004,space=1.05,align='CENTER',bevel=0,limit=0):
    f=bpy.data.curves.new(body,'FONT');f.body=body;f.size=size;f.extrude=depth;f.space_character=space;f.align_x=align;f.align_y='CENTER'
    font=Path(os.getenv('WINDIR','C:/Windows'))/'Fonts'/face
    if font.exists():f.font=bpy.data.fonts.load(str(font),check_existing=True)
    f.bevel_depth=bevel;f.bevel_resolution=1;f.resolution_u=8
    ob=bpy.data.objects.new(body,f);bpy.context.collection.objects.link(ob);ob.location=p;ob.rotation_euler=rot
    f.materials.append(mats[mat])
    if limit:
        bpy.context.view_layer.update()
        if ob.dimensions[0]>limit:ob.scale*=limit/ob.dimensions[0]
    return ob
