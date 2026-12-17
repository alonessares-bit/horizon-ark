"""Archive of first-person sight lines. These are 2:1 Cycles captures of the sets, not video frames."""
from metal import *
# x y z, direction relative to north, frame, exposure compensation, pitch in degrees on entry.
views={
    'station':dict(arrivals=(-2.61,9.6,1.659,5.8,183,.074,14),platform=(2.78,14.82,1.68,-9.5,204,.055,24)),
    'ebb':dict(restaurant=(16.805,134.979,1.612,-.1,211,.06,7.6),supper=(18.218,133.622,1.421,51,212,.081,-14)),
    'atlas':dict(library=(.46,-6.031,1.653,-7,227,.131,29),book=(.135,-9.993,1.386,-9.3,171,.076,-17)),
    'market':dict(arcade=(-.466,93.513,1.683,-2.3,205,.127,11),roses=(-1.314,124.726,1.579,-38,196,.126,6)),
    'basilica':dict(balcony=(2194+749.1*cos(radians(105.75)),-166+749.1*sin(radians(105.75)),457.65,80,211,.032,8),skyline=(398.234,1051.123,783.65,82,238,.084,0)),
}
def terrace(view,x,y,z,yaw,*args):
    # Brass pier tied into the observatory wall by a lit viaduct.
    eye=z;z-=1.65
    g=Geo('Observation gallery of the outer shore')
    C,B,M=g.cyl,g.box,g.beam
    for m,r,z0,d in [('iron',9.6,-1.547,2.174),('oldgold',10.08,-.61,.357),('granite',9.87,-.318,.579),('obsidian',9.775,-.101,.178)]:
        C(m,0,0,z0,r,d,96)
    for m,r,w,z0 in [('brass',2.23,.047,-.009),('oldgold',2.418,.029,-.01),('brass',2.552,.114,-.007),('stone',3.05,.637,-.01),('oldgold',3.337,.056,-.006),('brass',3.49,.021,-.003),('agate',8.816,.876,-.01),('brass',8.147,.041,-.008),('gold',8.232,.021,-.005),('oldgold',8.599,.041,-.005),('walnut',9.167,.227,-.008),('oldgold',9.384,.179,-.008)]:
        g.rim('agate' if m=='stone' else m,0,0,z0,r,w,.019,144)
    for j in range(32):
        a=tau*j/32
        for i in [-1,1]:
            g.sheet('brass' if i<0 else 'agate',[(0,0,.004),(.915*sin(a+.083*i),.915*cos(a+.083*i),.004),(sin(a)*(2.199 if j%4==0 else 1.35),cos(a)*(2.199 if j%4==0 else 1.35),.004)])
        M('oldgold',(sin(a)*3.32,cos(a)*3.32,-.011),(sin(a)*8.24,cos(a)*8.24,-.011),.024,.034,(0,0,1))
    g.ball('nave',0,0,.001,.362,.362,.044,n=36,k=9)
    for j in range(48):
        a=tau*j/48;da=tau/48
        if 34<=j<38:continue
        for m,r,z0,t in [('brass',9.4,.973,.043),('aurum',9.4,.922,.023),('iron',9.4,.766,.024),('brass',9.4,.178,.027),('oldgold',9.4,.148,.031),('lobby',9.4,.12,.012)]:
            g.tube(m,(r*cos(a),r*sin(a),z0),(r*cos(a+da),r*sin(a+da),z0),t,10)
        for k in range(6):
            t=a+da*k/6
            X=9.4*cos(t);Y=9.4*sin(t)
            C('iron',X,Y,.458,.017,.947,9)
            C('brass',X,Y,.798,.022,.123,10)
            if not k:
                for m,z0,r,h in [('fret',.441,.057,1.067),('brass',.057,.097,.146),('oldgold',.882,.081,.047),('brass',1,.061,.069)]:
                    C(m,X,Y,z0,r,h,16)
                g.ball('oldgold',X,Y,1.075,.055,n=12,k=7)
                if j%6==0 and j!=12:
                    C('way',X,Y,1.182,.081,.267,12)
                    C('fret',X,Y,1.327,.104,.045,12)
            else:
                g.tor('oldgold',X,Y,.493,.094,.014,20,6,(cos(t),sin(t),0))
    for s in (-1,1):
        B('obsidian',1.219*s,-83.,-.143,2.448,147.771,.265)
        B('oldgold',s*.046,-83.,-.011,.021,147.542,.011)
        B('iron',s*2.298,-83.,-.468,.385,147.777,.839)
        B('brass',s*2.417,-83,.94,.069,147.61,.072)
        B('iron',s*2.417,-83,.451,.044,147.61,.056)
        B('lobby',2.38*s,-83,.041,.018,147.52,.082)
        for j in range(76):
            yy=-9.22-j*1.91
            C('fret',2.414*s,yy,.41,.061,1.247,10)
            C('aurum',2.414*s,yy,.913,.082,.21,10)
            if not j%4:
                C('iron',s*2.42,yy,1.817,.092,2.191,12)
                C('way',s*2.42,yy,2.915,.174,.63,12)
                C('brass',s*2.42,yy,3.282,.21,.14,12)
    # Bearings land in the gap halfway between the 23rd and 24th pinnacles.
    # Both flanks are load-bearing and the far end penetrates the actual shell.
    for h,r,d,m in [(-3.5,7,2.1,'aurum'),(-6.2,5.75,3.72,'nave'),(-63.,5.27,111.8,'span')]:
        C(m,0,0,h,r,d,48)
    for s in [-1,1]:
        M('aurum',(s*2,0,-2.41),(s*2,-59,-50),1.91,1.46,(0,0,1))
        for j in range(7):
            A=-26-13.109*j
            M('fret',(s*2.298,A,-.686),(s*1.722,A+3.41,-57.83),.826,.846,(1,0,0))
            M('brass',(s*2.298,A,-.192),(s*1.77,A+13.1,-13.735),.39,.35,(1,0,0))
    for j in range(6):
        a=-16.-j*20.14
        for s in [-1,1]:
            for m,z0,r,h in [('iron',1.6,.174,3.21),('oldgold',.169,.3,.368),('aurum',3.04,.259,.273),('lobby',3.175,.259,.097)]:
                C(m,s*2.623,a,z0,r,h,20)
        for r,w,m in [(2.544,.191,'iron'),(2.413,.11,'oldgold'),(2.339,.042,'way'),(2.69,.094,'fret')]:
            g.rim(m,0,a,3.18,r,w,.34,52,'y',pi,pi)
        g.ball('way',0,a,5.21,.145,n=16,k=9)
    B('nave',0,-123.97,1.96,14.117,18.4,12.7)
    B('iron',0,-114.73,2.733,5.43,.49,5.778)
    for s in [-1,1]:
        B('brass',s*2.766,-114.28,3.113,.118,.222,6.36)
        B('way',s*2.432,-114.21,2.645,.098,.119,5.41)
    telescope(g,7.847,.3292)
    ob=g.finish()
    ob.location=(x,y,z);ob.rotation_euler.z=radians(15.75)
def shoot(ctx,ids):
    s=ctx.s;d=ctx.camdata;cam=ctx.cam;a=ctx.a
    d.type='PANO';d.panorama_type='EQUIRECTANGULAR';d.dof.use_dof=False
    d.clip_start=.029
    s.render.resolution_y=a.width//2
    if a.scene=='overlook':
        from sight import local,HEADING
        views['overlook']={'observatory':(*local(.303,-2.787,2.161),90-degrees(HEADING),181,0.,-3.5)}
    else:s.render.image_settings.color_depth='16'
    s.render.image_settings.compression=5
    s.render.use_motion_blur=False
    for name in ids.split(','):
        location=views[a.scene][name]
        x,y,z,yaw,time0,comp,pitch=location
        if a.scene=='basilica':
            terrace(name,*location)
            # Stand at the lip. The opening to the back left still leads to the dome.
            x+=8.31*sin(radians(83))
            y+=8.31*cos(radians(83))
        if a.scene=='station' and not bpy.data.objects.get('The winter garden'):
            garden()
        s.frame_set(time0)
        cam.location=(x,y,z)
        cam.rotation_euler=(pi/2,0,-radians(yaw))
        s.view_settings.exposure=a.exp+comp
        root=Path(a.out) if a.out else CACHE/'panoramas'
        root.mkdir(parents=True,exist_ok=True)
        s.render.filepath=str(root/(name+('-'+a.deck+'.exr' if a.scene=='overlook' else '.png')))
        bpy.ops.render.render(write_still=True)
        print('VISTA',s.render.filepath,flush=True)
def telescope(g,x,y):
    # Instrument hides behind shoulder until the guest turns to the left.
    P=V((x,y,1.498))
    W=V((1.,.283,.302)).normalized()
    T=V((.283,-1,0)).normalized()
    N=T.cross(W).normalized()
    def b(l,t=0,n=0):return P+W*l+T*t+N*n
    def cyl(m,l,r,d,n=52):g.cyl(m,*b(l),r,d,n,tuple(W))
    for j in range(3):
        a=tau*j/3
        def p(u,v,z):return (x+u*cos(a)+v*sin(a),y+u*sin(a)-v*cos(a),z)
        for s in [-1,1]:
            g.beam('walnut',p(.419,s*.016,.032),p(.091,s*.029,1.216),.038,.017,(sin(a),-cos(a),0))
        g.cyl('iron',*p(.427,0,.06),.046,.119,20)
        g.tube('oldgold',p(.26,0,.606),p(.31,0,.43),.039,14)
        g.tube('aurum',p(.311,0,.463),p(.042,0,.463),.014,12)
        g.tube('brass',p(.25,0,.65),p(.009,0,.351),.0123,12)
    for m,z,r,d in [('iron',.393,.027,.341),('brass',1.186,.169,.079),('iron',1.248,.139,.067),('aurum',1.29,.079,.065),('nave',1.349,.09,.156)]:
        g.cyl(m,x,y,z,r,d,40)
    g.tube('brass',b(0,-.18),b(0,.18),.104,48)
    for s in [-1,1]:
        g.tube('iron',b(0,.179*s),b(0,.193*s),.081,32)
        g.tube('or',b(0,.192*s),b(0,.222*s),.061,24)
        for a in range(18):
            g.ball('iron',*b(.046*cos(a*tau/18),.223*s,.046*sin(a*tau/18)),.0053,n=9,k=6)
    for m,l,r,d in [('iron',.14,.127,.779),('brass',.381,.141,.221),('fret',-.299,.09,.231),('nave',-.487,.063,.183),('iron',-.583,.048,.082),('gold',-.626,.037,.016),('nave2',-.638,.031,.008),('iron',.536,.159,.172),('aurum',.617,.152,.048),('nave',.641,.131,.007)]:
        cyl(m,l,r,d)
    for a in [-.532,-.554,-.57,-.46,-.441,-.398,-.288,-.232,-.218,.118,.185,.192,.321,.413,.455,.576,.613,.631]:
        g.tor('brass',*b(a),.069 if a<-.4 else .098 if a<-.25 else .133 if a<.27 else .144 if a<.45 else .156,.007,52,8,tuple(W))
    for j in range(40):
        a=tau*j/40
        g.tube('oldgold',b(.141,.127*cos(a),.127*sin(a)),b(.177 if j%5==0 else .161,.127*cos(a),.127*sin(a)),.0026,5)

def garden():
    g=Geo('The winter garden')
    B,M,T=g.box,g.beam,g.tube
    for side in [-1,1]:
        for j in range(29):
            y=-10.+j*2.917; x=12.569*side
            for z,r,m in [(1.117,.057,'brass'),(1.003,.028,'iron'),(.311,.022,'iron'),(.064,.022,'brass')]:
                T(m,(x,y,z),(x,y+2.918,z),r,12)
            for i in range(14):
                Y=y+2.917*i/14
                g.cyl('iron',x,Y,.558,.016 if i else .049,1.139,10)
                if not i:g.ball('gold',x,Y,1.173,.084,n=12,k=7)
                else:g.tor('brass',x,Y,.769,.092,.009,18,5,'x')
    # The return facade has the same ironwork as the opening, mounted inside the footprint of the platform.
    Y=-6.516
    for x in range(-12,13,2):
        B('walnut',x,Y,2.816,2.033,.53,5.642)
        B('obsidian',x,Y+.217,.251,2.021,.397,.521)
        B('agate',x,Y+.256,.561,2.021,.27,.163)
        for q in [-1,1]:
            X=x+q*.436
            B('oldgold',X,Y+.268,2.064,.823,.082,2.694)
            B('frost',X,Y+.319,2.072,.73,.053,2.572)
            for h in [.883,1.621,2.663,3.169]:
                B('brass',X,Y+.364,h,.771,.057,.026)
            B('iron',X,Y+.354,2.006,.026,.047,2.662)
            T('brass',(X-.1*q,Y+.437,1.127),(X-.1*q,Y+.437,1.831),.024,12)
            for h in [1.216,1.744]:
                T('iron',(X-.1*q,Y+.265,h),(X-.1*q,Y+.448,h),.047,12)
        B('jade',x+.994,Y+.341,2.513,.182,.374,5.237)
        B('gold',x+1,Y+.531,2.384,.038,.037,4.821)
        B('skylight',x,Y,9.412,2.017,.148,8.773)
        B('iron',x+1,Y,9.721,.141,.319,9.48)
        for o in [-.4,.4]:B('brass',x+o,Y+.012,9.709,.048,.19,9.41)
        for h in [6.05,8.957,11.558,13.975]:B('oldgold',x,Y,h,2.014,.379,.134)
    B('jade',0,Y+.409,4.363,25.317,.413,1.294)
    for h in [3.671,3.796,4.961,5.26]:B('brass',0,Y+.541,h,25.505,.338,.063)
    for j in range(-6,7):
        g.ball('lamp',j*1.931,Y+.864,5.381,.141,n=16,k=7)
    for i in [-1,0,1]:
        text('W I N T E R     G A R D E N' if not i else ('L O C K    1 7' if i>0 else 'T H E    E B B'),'frost',(i*8.739,Y+.658,4.354),.706 if not i else .46,(pi*.5,0,pi),face='GARA.TTF',depth=.011)
    g.finish()
