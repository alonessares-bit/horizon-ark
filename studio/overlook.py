"""The high observatory. A human-height rail, the tidal basin and the ark share a camera."""
from metal import *
import terminus,firmament,breakwater
from basilica import X,Y,polar,pointg,array
from breakwater import W,L

def lighthouse():
    # A tall cable guide turns towards the return arch high above the industrial shelf.
    rr=random.Random(940)
    g=Geo('Starboard arc • the outer lift')
    for i in range(72):
        t=tau*i/72
        radius=2343+rr.uniform(-141,130)
        mat=rr.choice(['toll','pressure','blueglass','eddy','toll','pale'])
        def section(m,d,wd,dp,lo,hi,az=t):
            g.box(m,*polar(d,az,(lo+hi)*.5),wd,dp,hi-lo,az)
        section(mat,radius,492,234,1820,53461)
        section('graycity',radius+260,65,67,1616,54938,t+.026)
        section('rim',radius+191,146,111,1510,51504,t-.03)
        if i%5==3:
            section('pressure',radius+386,423,126,2123,51329)
            section('relay',radius+601,24,31,2458,49183)
        if i%11==1:
            section('titanium',radius+381,703,381,1568,52686)
            section('span',radius+769,131,269,2135,53210)
            section('way',radius+841,48,93,2298,53209)
        for j in range(33):
            z=2262+j*1195+rr.uniform(-20,34)
            section('span',radius+260,78,171,z,z+84)
            if (j+i*6)%7==0:section('relay',radius+315,48,87,z,z+21)
            if i%4==0:
                section('blueglass',radius+297,87,90,z,z+1131)
                section('pale',radius+344,61,87,z,z+575)
    g.cyl('basalt',0,0,26262,2180,50211,144)
    for i in range(4):
        z=2541+i*9129
        for j,r,h,m in [(0,3021,131,'toll'),(116,3096,61,'pale'),(192,2942,145,'graycity'),(302,3039,49,'toll'),(340,3003,13,'relay')]:
            g.rim(m,0,0,z+j,r-363,733,h,280)
    # A taper of satellite piers makes it clear where the sky elevator enters the sea of clouds.
    for i in range(96):
        a=i*tau/96
        r=rr.uniform(2913,3910)
        top=7900+(4250 if not i%7 else 710)*rr.random()+1240*(1-(r-2913)*.001)
        g.box('blueglass',*polar(r,a,top*.5),116,151,top,a)
        g.box('rim',*polar(r,a,top),98,146,116,a)
        if i%7==0:
            g.box('pale',*polar(r+65,a,top-1746),82,52,3682,a)
            g.box('relay',*polar(r+106,a,top-1632),18,16,3214,a)
    ob=g.finish();ob.location=(15240,-24360,-5425)
    ob.rotation_euler.y=.124
    ob.rotation_euler.x=.091
def goldway():
    for k,col,glow in [('melt',0xffaa53,13.2),('rush',0xffbc70,4.9),('helium',0xffedb6,8.1)]:
        surface(k,col,.22,.2,glow=glow).cycles.emission_sampling='NONE'
    g=Geo('Upper circumnavigation and tide markers')
    for r,w,z,h,mat in [(W+84,305,L+9,39,'toll'),(W-11,21,L+33,16,'melt'),(W+12,18,L+33,12,'rush'),(W+116,26,L+32,11,'rush'),(W+196,18,L+33,7,'melt'),(W-72,10,L-134,15,'rush'),(W-554,65,127,93,'toll'),(W-556,23,181,13,'rush'),(4342,24,104,10,'rush'),(2580,16,122,8,'rush')]:
        g.rim(mat,X,Y,z,r,w,h,960)
    for i in range(12):
        a=tau*i/12
        for j in (1,-1):
            t=a+.011*j
            g.box('melt',*pointg(W-375,t,L*.46),21,18,L*.906,t)
        g.box('toll',*pointg(5970,a,92),3908,99,72,a)
        for j in (-1,1):
            g.box('rush',*pointg(5970,a+.0029*j,136),3908,11,9,a)
    g.finish()
def build(a,air):
    terminus.build(a,air)
    orb=bpy.data.objects['Ark • north pole']
    # A different hour from the closing shot. The eastern bore faces the new station.
    turn=MX.Rotation(float(os.getenv('ARKYAW','-.337')),3,'Z')@MX.Rotation(float(os.getenv('ARKPITCH','.086')),3,'Y')
    orb.rotation_euler=(turn@MX((firmament.U,firmament.UP,firmament.D)).transposed()).to_euler()
    goldway();lighthouse()
    if a.scene in ('dive','overlook'):
        from soundbridge import exchange
        exchange()
    if a.sphere and a.scene=='overlook':
        from apex import crown
        crown()
    from meridian_arc import tracks,arc
    tracks(a.scene=='underway')
    if os.getenv('FAR_ARC','0')=='1':arc((57740,28860,-5310))
    bpy.context.scene.camera.data.clip_start=.041
    if os.getenv('DECK','1')=='1' and a.scene=='overlook':
        from foredeck import build_deck
        if a.deck=='near':
            # All background objects still contribute to reflections and bounce.
            for ob in bpy.context.scene.objects:
                if ob.type in {'MESH','CURVE','FONT'}:ob.visible_camera=False
            bpy.context.scene.render.film_transparent=True
        build_deck(a)
        if a.deck=='below':
            root=bpy.data.objects['First Light • platform seventeen']
            for ob in root.children_recursive:
                if ob.type in {'MESH','CURVE','FONT'}:ob.visible_camera=False
        bpy.context.scene.cycles.blur_glossy=.23
cams={}
