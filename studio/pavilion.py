"""The other side of the station. Only mounted for a full turn, outside the forward camera cone."""
from metal import *
from foredeck import rail,binocular,frame
def extend(base):
    import astral,fittings
    g=Geo('No. 17 • doors to the high station')
    B=g.box;M=g.beam;T=g.tube;C=g.cyl
    # East and west guards. Keep an uninterrupted view between the front balustrades.
    rail(base,4.414,-1.338,5,1.412,-pi/2,3)
    rail(base,-10.827,-1.338,5,1.412,-pi/2,3)
    for x in [4.414,-10.827]:
        for r,h in [(.053,1.037),(.019,.964),(.021,.281),(.014,.599)]:T('brass' if h>1 else 'iron',(x,.074,h),(x,-1.34,h),r,16)
    # The low threshold stays outside the downward view. The guard is an almost clear pane.
    B('oldgold',.622,.185,.039,4.417,.041,.021)
    pane=surface('viewing panel',0x9cebef,.16,.12)
    nt=pane.node_tree
    f=nt.nodes.new('ShaderNodeFresnel')
    f.inputs[0].default_value=1.117
    m=nt.nodes.new('ShaderNodeMixShader')
    passthrough=nt.nodes.new('ShaderNodeBsdfTransparent')
    nt.links.new(f.outputs[0],m.inputs[0])
    nt.links.new(passthrough.outputs[0],m.inputs[1])
    nt.links.new(nt.nodes.get('Principled BSDF').outputs[0],m.inputs[2])
    nt.links.new(m.outputs[0],nt.nodes.get('Material Output').inputs[0])
    g.sheet('viewing panel',[(-1.593,.071,.026),(2.84,.071,.026),(2.84,.071,1.034),(-1.593,.071,1.034)])
    y=-9.316
    B('jade',-3.526,y,3.93,16.114,.398,8.319)
    for k in range(32):
        x=-11.258+k*.5
        if abs(x-.25)<1.49:continue
        B('wood',x,y+.273,.806,.474,.125,1.572)
        B('brass',x-.236,y+.327,.837,.024,.072,1.66)
        B('iron',x,y+.324,2.472,.474,.081,1.471)
        B('bottle',x,y+.376,2.487,.421,.016,1.425)
        B('gold',x-.232,y+.352,2.496,.039,.062,1.466)
        for h in [4.09,5.433,6.798]:
            B('black',x,y+.251,h,.476,.239,1.407)
            B('bottle',x,y+.393,h,.427,.12,1.256)
            B('oldgold',x-.22,y+.464,h,.031,.048,1.33)
            if abs(x-.25)>1.461:
                B('ivory',x,y+.458,h,.074,.026,1.167)
                B('brass',x,y+.477,h+.451,.443,.032,.037)
    for z,w,d,m in [(.17,.24,.17,'black'),(.28,.047,.183,'gold'),(1.58,.068,.18,'oldgold'),(1.656,.091,.21,'jade'),(3.331,.181,.26,'iron'),(3.413,.07,.27,'brass'),(3.473,.023,.26,'goldline'),(7.105,.74,.35,'jade'),(7.388,.086,.391,'brass')]:
        if z>3.2:
            B(m,-3.5,y+.41,z,16.107,d,w)
        else:
            B(m,-6.329,y+.39,z,10.077,d,w);B(m,3.072,y+.39,z,2.712,d,w)
    # A bank of fluted bronze sliding doors. It is the same clock as in the opening of Pier 17.
    for k in (-1,1):
        x=.25+k*.702
        B('oldgold',x,y+.342,1.583,1.404,.19,3.196)
        B('jade',x,y+.456,1.571,1.321,.036,3.086)
        for q in range(10):
            bx=x-.593+q*.132
            B('brass',bx,y+.486,1.545,.057,.051,2.879)
            B('oldgold',bx,y+.515,1.546,.021,.018,2.824)
        for h in [.21,.99,2.243,2.865]:
            B('gold',x,y+.493,h,1.324,.083,.056)
        for r,m,o in [(.443,'gold',0),(.393,'black',.01),(.334,'oldgold',.027),(.303,'bottle',.04)]:
            C(m,x,y+.535+o,1.738,r,.031,48,'y')
        text('X V I I','dial',(x,y+.612,1.731),.162,(pi/2,0,pi),depth=.006).parent=base
    # Columns and canopy, with a clear space above the handrail.
    for x in [3.987,1.984,-1.484,-4.618,-7.682,-10.793]:
        for u in [-8.593,-5.947]:
            C('iron',x,u,3.43,.207,6.613,36)
            for q in range(20):
                t=q*tau/20
                C('brass' if q%5==0 else 'jade',x+.202*cos(t),u+.202*sin(t),3.64,.021,5.568,9)
            for z,r,h,m in [(.12,.358,.244,'black'),(.319,.33,.126,'brass'),(.59,.282,.431,'jade'),(.873,.281,.08,'gold'),(1.04,.234,.154,'iron'),(5.891,.25,.073,'oldgold'),(6.11,.252,.044,'gold'),(6.37,.296,.342,'jade'),(6.605,.342,.098,'brass'),(6.813,.436,.317,'iron')]:
                C(m,x,u,z,r,h,36)
            for s in [-1,1]:M('brass',(x,u,5.779),(x+.899*s,u,6.983),.106,.075)
            if u<-7:
                T('brass',(x,u,2.514),(x,u+.615,2.514),.047,12)
                C('lenslight',x,u+.497,2.731,.119,.441,10)
                C('black',x,u+.497,2.973,.177,.187,10,'z',.045)
                for q in range(8):
                    t=q*tau/8
                    C('oldgold',x+.12*cos(t),u+.497+.12*sin(t),2.725,.009,.475,8)
            B('iron',x,-7.028,6.965,.42,4.511,.21)
    for i in range(42):
        x=-11.462+i*.386
        B('walnut',x,-7.056,7.178,.38,4.467,.238)
        B('brass',x,-7.056,7.035,.027,4.491,.042)
    for y0 in [-8.435,-7.131,-5.131,-4.815]:
        for m,u,h,d in [('jade',0,.218,.264),('brass',-.134,.062,.277),('oldgold',-.19,.041,.316),('lenslight',-.211,.012,.156)]:B(m,-3.516,y0,6.931+u,16.213,d,h)
    g.finish(bevel=.0032,parent=base)
    clock=frame('Lobby clock at the upper landing',(.25,-8.168,4.997),base,pi)
    clock.scale=(.318,)*3
    before=set(bpy.data.objects)
    astral.clock(0.,0.)
    for ob in set(bpy.data.objects)-before:
        if not ob.parent:ob.parent=clock
    for x in (-3.02,-6.118,-9.312):
        s=fittings.bench(0,0,0,2.526)
        s.parent=base;s.location=(x,-7.654,.017);s.rotation_euler.z=pi/2
    for x,y0,s1 in [(2.921,-7.701,-.26),(-4.961,-6.591,.334),(-5.763,-6.93,-.171)]:
        fittings.trunk(x,y0,.01,theta=s1).parent=base
    for x in (-6.1,-9.451):
        binocular(base,x,-.783,.18 if x<-8 else -.19)
    for x in (-8.5,-3.,.47,3.):
        area('Reflector',(x,-6.733,5.941),(x,-8.195,1.742),112.,0xffda88,2.63,.673).parent=base
    area('Sky spill',(.33,-4.602,4.857),(.25,-8.43,4.737),93.,0xffebb1,3.36,.97).parent=base
