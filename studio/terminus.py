"""Beyond the rim. Outer terraces rest on a tidal shelf that is over two kilometres high."""
from metal import *
import firmament,basilica,wards,capital,breakwater
from basilica import pointg,polar,array,X,Y
from breakwater import W,L
from atmosphere import bounce,vapor
def lower(far=True,port=False):
    basilica.edifice();wards.basin(far);wards.bridges();wards.arcade()
    wards.freight();wards.trim()
    if port:capital.land()
    else:capital.downtown(0)
    breakwater.ringwall(False);breakwater.pinnacles()
    g=Geo('Floor of the basin')
    g.cyl('bay',X,Y,-123,W+71,2,480)
    g.finish()
def shore():
    # Circumferential strips and the arterial line lead the eye to the terminal far below.
    g=Geo('Outer shelf and twin causeways')
    rmax=23517
    g.rim('toll',X,Y,L-61,(W+rmax)/2,rmax-W,117,540)
    g.rim('bay',X,Y,L-101,(rmax+99000)*.5,99000-rmax,47,470)
    for r,d,h,m in [(69,58,21,'pale'),(195,52,9,'pressure'),(202,6,12,'or'),(622,116,15,'span'),(661,8,17,'relay'),(1152,217,5,'toll'),(1245,6,8,'way'),(1406,167,3,'bay'),(2371,719,1,'bay'),(3501,135,16,'toll'),(3496,8,19,'or')]:
        g.rim(m,X,Y,L,W+r,d,h,512)
    for r in [8296,8050,7868,7516,7384,7129,6511,5768,5210,4860,4410,3953]:
        z=-9 if r>6034 else 16
        g.rim('pale',X,Y,z,r,43,32,457)
        g.rim('toll',X,Y,z+16,r,62,4,457)
        for s in [1,-1]:
            g.rim('magnesium' if r in [8050,5768] else 'relay',X,Y,z+19,r+24*s,4,3,457)
    g.finish()
    rr=random.Random(40216);N=90
    variants=[]
    for k in range(7):
        g=Geo('Hundredth meridian '+str(k))
        arc=tau/N
        def segment(m,r,t,h,w,d,z=L-6):
            g.box(m,*polar(r,t,z+h/2),w,d,h,t)
        for t in [arc*.094,arc*.283,arc*.806]:
            segment('graycity',W+1971,t,11,3902,39)
            segment('relay' if t>arc*.2 else 'filament',W+2016,t,14,3730,6)
        for i in range(1630):
            d=rr.choices([rr.uniform(278,571),rr.uniform(684,1106),rr.uniform(1455,8873)],weights=(.101,.106,.793))[0]
            if 1970<d<2743 or 3391<d<3621:continue
            t=rr.uniform(0,arc)
            r=W+d
            size=rr.uniform(13,54)*(r/W)
            height=rr.uniform(10,83)+rr.random()**10*231
            c=rr.choice(['urban','blueglass','lumen','toll','rim','basalt','pressure'])
            segment(c,r,t,height,size,size*1.21)
            if i%4==0:
                segment('graycity' if i%8 else 'rim',r,t,height+24,size*.541,size*.63)
                segment(rr.choice(['relay','toll','signalwhite','filament','pale']),r,t,height+25,size*.195,size*.41)
        for i in range(893):
            r=rr.uniform(4830,8100)
            t=rr.uniform(.001,arc-.001)
            if (k%3 and t<.006) or (i%4==1 and r<5946):continue
            c=rr.choice(['lumen','urban','urban','blueglass','pressure','carbon'])
            w=rr.uniform(11,52)
            h=rr.uniform(23,136)+164*rr.random()**4
            segment(c,r,t,h+134,w*1.23,w,-143)
            if i%3==2:segment(rr.choice(['signalwhite','filament','relay']),r,t,5,11,5,h-5.3)
        if k in (1,4,6):
            g.box('carbon',*polar(6260,0,-8),4034,67,32)
            g.box('filament',*polar(6259,0,12),4190,9,11)
        variants.append(g.finish())
    array(variants,N)
def glint():
    # Each tidal lock has a pair of golden rails with multiple maintenance landings.
    g=Geo('Luminous locks')
    r=W-226
    for s in (-1,1):
        for y,w,h,m in [(81,98,0,'span'),(43,35,-34,'toll'),(52,15,-56,'sodium'),(39,6,-61,'way'),(139,11,-31,'or')]:
            g.box(m,r+h,s*y,L*.493,51,w,L-.11)
        for j in range(21):
            z=52+j*110
            g.box('graycity',r-38,101*s,z,76,87,18)
            if j%5==0:g.box('river',r-78,99*s,z,9,49,7)
    g.box('toll',r-38,0,L-3,101,369,44)
    g.box('way',r-87,0,L-11,17,218,11)
    g.box('sodium',r-57,0,9,981,55,13)
    g.box('toll',r-1987,0,2,3701,92,21)
    for s in (-1,1):
        g.box('sodium',r-1987,s*36,16,3681,8,6)
        g.cyl('river',r-133,s*151,91,38,263,15)
    ob=g.finish()
    array([ob],12)
def haze(a,air):
    air((X,Y,1615),(21228,21168,3868),a.density,0xadcde7,.109)
    air((X+4236,Y,1272),(50493,51319,5233),a.density*.19,0xbedaee,.107)
def banks():
    for k,(r,t,h,w,l,d) in enumerate([(6423,.58,981,3056,2682,1032),(4927,1.84,549,3537,4257,881),(5771,4.85,1032,3691,4578,1117),(5751,3.448,399,3583,2754,587),(3214,5.21,489,2820,3917,847),(7260,2.627,1197,1846,3611,944),(13680,.2,2865,11719,4432,1863),(10170,1.346,2586,12176,5137,1539),(11792,5.536,2612,9710,8348,1414),(13417,4.121,2456,11650,5362,1545),(9310,3.43,2691,5916,4532,1093),(10590,2.61,3023,6986,5431,1674)]):
        vapor(pointg(r,t,h),(w,l,d),.0012 if k<6 else .00079,841+k,1.596,.00214,ambient=.175)
def build(a,air):
    firmament.sky(a,True,.41)
    orb=firmament.ark(True);firmament.lumen(air,a,not a.layers)
    turn=MX.Rotation(.239,3,'Z')@MX.Rotation(.074,3,'Y')
    orb.rotation_euler=(turn@orb.rotation_euler.to_matrix()).to_euler()
    if not a.layers:bpy.data.objects['Air column'].rotation_euler=orb.rotation_euler
    from horizon import layer,shelf
    if not a.layers:
        layer(density=.000082,ambient=.514);shelf()
        from horizon import sunset
        sunset()
    lower(port=(a.scene=='underway'));shore();glint()
    from locks import cores
    cores()
    if not a.layers:
        haze(a,air)
        if a.density:banks()
    bpy.context.scene.cycles.volume_max_steps=144
    bpy.context.scene.render.motion_blur_shutter=.263
cams={
'01':(-12495,-4388,6721,23454,6582,3216,23),
'02':(-9749,-5738,5521,25432,4527,5213,20),
'03':(-8234,3475,4471,19723,7846,4566,21),
'04':(-11082,-7905,8197,18293,6192,1720,25),
'05':(-7148,816,3651,13717,4881,6281,22),
'06':(-13934,-1675,7458,21281,1531,4824,25),
'07':(-5611,-6158,3292,15647,3752,6914,25),
'08':(-7951,-2695,14876,4082,377,1884,22),
'09':(-3295,-2384,15911,2107,-381,2015,26),
'10':(6892,6788,9289,-406,-71,2160,23),
'11':(-10082,1423,5341,9562,3154,8127,27),
'12':(-6912,-3612,6806,9316,3986,1252,19)}
