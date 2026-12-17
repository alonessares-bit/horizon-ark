"""Gold leaf and ink are meshes. No raster decals, and no text left behind on the set after a move."""
from metal import *

def relief(g,title,mat,size,warp,face='GARA.TTF',space=1.072,limit=1.,depth=.00005):
    inst=text(title,mat,(0,0,0),size,(0,0,0),face,depth=depth,space=space)
    inst.data.resolution_u=5
    bpy.context.view_layer.update()
    deps=bpy.context.evaluated_depsgraph_get()
    m=bpy.data.meshes.new_from_object(inst.evaluated_get(deps))
    k=min(1.,limit/max(.00001,inst.dimensions.x))
    m.calc_loop_triangles()
    g.emit([warp(t.co.x*k,t.co.y*k,t.co.z) for t in m.vertices],[tuple(v.vertices) for v in m.loop_triangles],mat)
    curve=inst.data
    bpy.data.objects.remove(inst,do_unlink=True)
    bpy.data.curves.remove(curve)
    bpy.data.meshes.remove(m)

def cellar():
    if 'portink' in mats:return
    surface('portink',0x301a0d,.366,.126)
    surface('goldleaf',0xf9cd70,.346,.75,'~',651,.00015,.08,glow=.263)
    surface('bistre',0xb68756,.551,0,'~',511,.0002,.21)
    surface('flagon',0x417c79,.127,.017,Transmission_Weight=.32,Coat_Weight=.7)
    surface('caseglass',0x254325,.104,0,Transmission_Weight=.23,Coat_Weight=.82)
    surface('riedel',0xee9b42,.211,.01,Transmission_Weight=.51,Coat_Weight=.428)

def cru(g,x,y,z,r,h,n):
    t0=-pi+.157
    def bend(u,v,d=.0):
        a=t0+u/(1.008*r)
        return x+(1.008*r+d)*cos(a),y+(1.008*r+d)*sin(a),z+.328*h+v
    for name,H,v,span in [('M E R I D I A N',.0098,.014396,.071),('L A   M A R É E',.0041,-.0024,.052),('CHÂTEAU DES DEUX RIVES',.00376,-.0183,.063),('XVII',.00771,-.02706,.024)]:
        relief(g,name,'portink',H,lambda s,a,d:bend(s,a+v,d),limit=span)
    for side in [-1,1]:
        for a in [1.074,1.132]:
            g.tube('dusty',bend(side*a*r,-.0362),bend(side*a*r,.037),.00039,5)
        g.tube('dusty',bend(side*.004,-.0091),bend(side*.026,-.0091),.000316,6)
        g.tube('brass',bend(side*.004,-.0098),bend(side*.026,-.0098),.000175,5)
    for j in range(24):
        a=tau*j/24
        g.tube('portink',bend(.00155*cos(a),-.009405+.00155*sin(a)),bend(.004213*cos(a),-.009405+.004213*sin(a)),.000143,4)
    # A wax-covered cork with a turned lip and unevenly spaced wire at the top of the foil.
    for c,w,d in [(.861,.00055,.381),(.874,.00031,.38),(.95,.00063,.417),(.961,.00013,.418)]:
        g.tor('gold',x,y,z+h*c,r*d,w,n,5)
    g.cyl('book',x,y,z+h*1.0006,r*.326,.00112,36)
    g.tor('brass',x,y,z+h*1.0027,r*.27,.00042,n,6)

def fine_plate(g,p):
    # The central charger clears the lead foot by 2 mm. Follow the actual sloped porcelain profile.
    def d(a,r,delta=.0):
        return p(r*cos(a),r*sin(a),.007+.013+(r-.107)*.006/.027+.000135+delta)
    for r,w,m in [(.11541,.00018,'dusty'),(.116821,.000293,'gold'),(.11786,.00015,'brass'),(.12967,.00046,'gold'),(.1312,.00017,'brass')]:
        g.tor(m,*p(0,0,.007+.013+(r-.107)*.006/.027+.0001),r,w,158,5)
    for i in range(78):
        a=tau*i/78
        for s in [-1,1]:
            g.sheet('dusty',[d(a,.1191),d(a+.0142*s,.12371),d(a,.1275)])
            g.tube('brass',d(a+.0261*s,.12696),d(a+.0261*s,.12846),.00021,5)
        g.ball('gold',*d(a,.12371,.00013),.000781,n=7,k=4)
    for t in [-.0098,-.0086,.0086,.0098]:
        g.tor('gold',*p(0,.041+t,.0376),.02514,.000694,44,5,tuple(V(p(0,.042,0))-V(p(0,.041,0))))
    for j in range(32):
        a=tau*j/32
        g.tube('dusty',p(.0253*cos(a),.03393,.0376+.0253*sin(a)),p(.0253*cos(a),.04807,.0376+.0253*sin(a)),.000318,5)
    g.ball('jade',*p(0,.041,.06295),.0055,.0055,.002812,n=20,k=8)
    g.tor('gold',*p(0,.041,.06295),.0058,.00067,32,6)

def cabinet(g,x,y,z,r,h,style,n=18):
    """Six recognizably different silhouettes make up the wall of bottles. Group stock by shelf."""
    code=style%6
    so=['flagon','bottle','greenbottle','riedel','caseglass','bottle'][code]
    cap=['gold','book','book','brass','greenbottle','oldgold'][code]
    label=['bistre','jade','paper','ivory','paper','book'][code]
    neck=[.746,.688,.705,.65,.8,.585][code]
    w=[.324,.444,.41,.269,.31,.633][code]
    def piece(m,p):
        g.lathe(m,(x,y,z),[(r*a,h*b) for a,b in p],n,cap=True)
    piece(so,[(.76,.0),(.921,.011),(1,.054),(1,neck-.188),(.95,neck-.11),(.727,neck-.054),(w,neck),(w*.89,.963)])
    piece(cap,[(w*.99,.838),(w*1.03,.945),(w*1.14,.952),(w*1.14,.99),(w*.95,1.)])
    for i,(m,j1,j2) in enumerate([(label,.146,neck-.206),('gold',.136,.146),('oldgold',neck-.212,neck-.196)]):
        piece(m,[(1.006+i*.002,j1),(1.006+i*.002,j2)])
    if code in [1,4,5]:
        for zz in [.062,.081,.097]:g.tor('brass',x,y,z+h*zz,1.001*r,.00166,n,4)
    if code in [0,2,3]:
        for a in [-1.771]:
            t=.5*(neck-.049)
            g.tube('book' if code!=3 else 'brass',(x+r*cos(a)*.944,y+r*sin(a)*.944,z+t*h),(x+1.041*r*cos(a),y+1.041*r*sin(a),z+t*h),.323*r,17)
