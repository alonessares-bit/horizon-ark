"""Ride termination at the top of the lift, visible far above the film's frame."""
from metal import *
def crown():
    rr=random.Random(1631)
    g=Geo('Equatorial array • departure lock')
    C=g.cyl;B=g.box;R=g.rim;T=g.tor;M=g.beam
    C('toll',0,0,52860,2191,5723,96)
    C('rim',0,0,58600,1770,8821,96,'z',321)
    C('pale',0,0,63037,582,744,96,'z',313)
    C('rim',0,0,64291,289,2291,48,'z',47)
    C('relay',0,0,65491,61,129,24)
    for h,d in [(48871,2862),(52970,3078),(54812,3021),(56141,1870),(57788,1641),(60067,1233)]:
        for v,k,r,t in [(-136,'span',45,126),(-48,'relay',77,54),(67,'titanium',0,117),(220,'pale',93,81),(296,'way',85,24)]:
            R(k,0,0,h+v,d+r-301,711,t,144)
    for h,d in [(53563,6291),(57843,4411)]:
        R('rim',0,0,h,d,1197,511,160)
        R('blueglass',0,0,h+337,d,1281,291,160)
        for v,r in [(81,721),(208,731),(-277,591),(409,694)]:
            T('way' if v>205 else 'pale',0,0,h+v,d+r,38,168,7)
        for i in range(84):
            a=i*tau/84
            def point(r,u,offset=0):return r*cos(a+offset),r*sin(a+offset),h+u
            B('pale' if i%2 else 'span',*point(d+591,49),487,174,1101,a)
            if not i%7:
                M('toll',point(d-416,-211),point(1643,-3746),475,364)
                M('pale',point(d-411,-37),point(1765,-1922),307,201)
                M('rim',point(d-291,74),point(1816,141,0),351,318)
                M('way',point(d-291,228),point(1836,227,0),74,66)
                C('rim',*point(d,521),346,1161,20,'z',227)
                C('relay',*point(d,1144),87,102,14)
            for j in range(6):
                B('relay' if rr.random()>.38 else 'way',*point(d+606,rr.uniform(-96,371),rr.uniform(-.03,.036)),64,132,36,a)
    for i in range(56):
        a=i*tau/56
        r=rr.uniform(1431,2671);z=rr.uniform(55194,61249)
        B('span' if i%2 else 'toll',r*cos(a),r*sin(a),.5*(z+49432),317,236,z-49432,a)
        B('way' if i%5==1 else 'pale',(r+154)*cos(a),(r+154)*sin(a),.5*(z+49432),41,47,z-49432,a)
    g.finish().parent=bpy.data.objects['Starboard arc • the outer lift']
