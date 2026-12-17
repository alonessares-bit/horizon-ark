"""Cable gallery above Pier 17. Parabolic truss read against the sky."""
from metal import *
from fretwork import parure,modules,clock
from locks import lockpaint
from basilica import palette
def pavilion(x,y,z,r=33):
    g=Geo('Bankhead • gold line')
    B=g.box;C=g.cyl;M=g.beam
    modules(g,x,y,z,r,False)
    C('blueglass',x,y,(z-183)*.5,r*.814,z+204,72)
    C('throat',x,y,z,r*1.11,1.18*r,60)
    C('smoked',x,y,z+r*.26,r*1.173,r*1.123,56)
    C('verdi',x,y,z+r*.987,r*1.29,.447*r,64,'z',r*1.076)
    C('smoked',x,y,z+r*1.768,r*1.031,1.131*r,56,'z',.571*r)
    C('oldgold',x,y,z+r*2.477,r*.638,.35*r,56,'z',.437*r)
    C('hardened',x,y,z+r*2.853,r*.434,.694*r,24,'z',.273*r)
    for u,v in [(1.21,1.091),(2.39,.638),(3.141,.319),(3.218,.251)]:
        C('radial',x,y,z+u*r,v*r,.037*r,66)
    for j in range(32):
        a=j*tau/32
        def p(b,h):return (x+r*b*cos(a),y+r*b*sin(a),z+r*h)
        M('alabaster' if j%4==0 else 'carved',p(1.064,1.214),p(.576,2.343),.053*r)
        M('fret' if j%3 else 'rib',p(.376,2.378),p(.271,3.247),.0413*r)
        B('verdi',*p(.806,-4.81),r*.121,r*.061,r*10,a)
        M('oldgold',p(.862,-8.38),p(.862,-.738),.033*r)
        if j%4==0:
            M('verdi',p(1.197,.41),p(1.248,2.38),r*.057)
            C('carved',*p(1.248,2.743),r*.045,r*.961,10,'z',r*.006)
            C('brake',*p(1.248,3.257),r*.021,r*.0531,6)
            M('fret',p(1.219,2.411),p(.519,2.486),.027*r)
    for i in range(20):
        h=z-r*(1.26+.394*i)
        C('fret',x,y,h,r*.89,r*.054,56)
        C('alabaster' if i%3 else 'neongold',x,y,h+.053*r,r*.899,r*.014,56)
    C('verdi',x,y,z+3.676*r,.227*r,1.014*r,24,'z',.041*r)
    C('brake',x,y,z+4.213*r,r*.048,r*.11,10)
    C('carved',x,y,z+4.691*r,.061*r,r*.961,12,'z',.008*r)
    return g.finish()
def cable():
    palette();parure();lockpaint()
    # The inhabited transit bridge sits behind the flight lane in every frame.
    x=240;y=58;n=62;half=338.8
    pavilion(x,y+half,381,42.47);pavilion(x,y-half,381,42.47)
    # Tall side towers on a second plane.
    pavilion(485,-455,461,62.76)
    g=Geo('High-speed covered gallery')
    B=g.box;T=g.tube;M=g.beam
    for m,w,h,z in [('throat',36,10,344),('verdi',47,2,338),('fret',41,1,336),('radial',47,.58,340.17),('blueglass',31,19,358),('cinder',46,3,368),('carved',41,2,371),('smoked',25,7,375),('verdi',29,1,378.3)]:
        B(m,x,y,z,w,2*half,h)
    for s in [-1,1]:
        for j in range(n):
            y0=y-half+2*half*j/n;y1=y0+2*half/n
            def arch(u):return 94+239*sqrt(max(0,1.-((u-n/2)/(n*.5))**2))
            def cable(u):return 352+132*((u-n/2)/(n*.5))**2
            for a,b,d,w in [(0,0,11,8),(1,-8,4,7),(2,-13,2,2)]:
                M(['verdi','throat','carved'][a],(x+s*17,y0,arch(j)+b),(x+s*17,y1,arch(j+1)+b),d,w,(1,0,0))
            M('fret',(x+18*s,y0,arch(j)-14),(x+18*s,y1,arch(j+1)-14),1.16,.84,(1,0,0))
            M('umber',(x+16*s,y0,arch(j)),(x+16*s,y0,337),3.27,2.07,(1,0,0))
            if j%2==0:M('alabaster',(x+s*16,y0,arch(j)+2),(x+s*16,y1,336),2.87,2.54,(1,0,0))
            M('verdi',(x+16*s,y0,348),(x+16*s,y0,366),2,2)
            if j%2==1:B('neongold',x+16*s,y0+3.413,355,.764,4.826,1.327)
            T('carved',(x+21*s,y0,cable(j)),(x+21*s,y1,cable(j+1)),.796)
            T('neongold',(x+21*s,y0,cable(j)+.86),(x+21*s,y1,cable(j+1)+.86),.127)
            T('brun',(x+21*s,y0,cable(j)),(x+21*s,y0,341),.31)
            if j%6==0:T('nightrail',(x+22*s,y0,cable(j)-6),(x+22*s,y0,cable(j)+4),.451)
    for j in range(12):
        k=y+j*62-314
        B('throat',x,k,384,11.03,24.9,9.717)
        B('ferric',x,k,390,12.73,28.6,2.8)
        B('fret',x,k,393,9.31,21.21,4.561)
    g.finish()
    # Needle spires in the high suburbs.
    from capital import tower
    for i,(x,y)in enumerate([(-371,212),(-599,-336),(-1050,-556),(-969,482),(-732,1554),(-1287,9),(-1692,-7)]):
        m=tower(14980+i,387+128*cos(i*17.),43+14*sin(i*51),53+12*sin(31*i),1)
        m.location=(x,y,-61)
        m.scale=(1.734,1.714,1.146+.417*sin(i*.746))
def undercroft():
    g=Geo('The two towers • arcades')
    B=g.box;M=g.beam;T=g.tube;C=g.cyl
    rr=random.Random(73171);x=240;y=58
    n=124
    for i in range(n):
        y0=y-338.8+i*677.6/n
        y1=y0+677.6/n
        if 7<i<117:
            B('alabaster' if i%4==0 else 'verdi',x+21,y0,355,4,1.28,34)
            B('fret',x+23.24,y0,359,1,.447,24)
            B('smoked' if i%5 else 'throat',x+19.31,y0+2.75,355,.91,5.31,19.76)
            B('umber',x+22.47,y0,365.31,3.49,6.19,1.23)
            B('goldline' if i%7==0 else 'cinder',x+20,y0+1.77,359,.67,2.739,2.02)
            for k in range(4):
                z=348.85+4.21*k
                B('carved',x+21.621,y0+2.57,z,.761,4.8,.371)
                if rr.random()>.516:B(rr.choice(['neongold','nightrail','throat','neonwhite']),x+19.985,y0+3,z+2.978,.654,rr.uniform(.61,3.521),.57)
            if not i%4:
                for off in [-1.79,1.79]:
                    B('brun',x+21.417,y0+off,376,3.716,2.167,14.351)
                    C('fret',x+21.62,y0+off,386,1.133,9.103,9,'z',.383)
                    C('neongold',x+21.62,y0+off,391.42,.351,2.67,10)
                M('carved',(x+22,y0,377),(x+25,y0,341),1.419)
                B('throat',x+26,y0,339,4.461,4.1,12.421)
                B('fret',x+29,y0,340,2.112,3.071,12.31)
                B('neonwhite',x+30.35,y0,337,.617,.613,6.1)
        a=lambda j:94+239*sqrt(max(0,1.-((j-n/2)/(n*.5))**2))
        for j in [-1,1]:
            for h,m,r in [(1,'alabaster',1.014),(3,'umber',1.214),(4.2,'radial',.391),(-6,'verdi',1.411),(-8.2,'fret',.916),(-12,'carved',.931)]:
                T(m,(x+22.64*j,y0,a(i)+h),(x+22.64*j,y1,a(i+1)+h),r,7)
            M('fret',(x+j*22.75,y0,a(i)+.2),(x+j*22.75,y0,a(i)-11),.771,1.187)
            M('alabaster',(x+j*22.75,y0,a(i)-10),(x+j*22.75,y1,a(i+1)+1),.511,.816)
        if i%2==0:
            T('throat',(x-25,y0,a(i)-9),(x+25,y0,a(i)-9),1.361,9)
            T('oldgold',(x+25,y0,a(i)-9),(x+26.54,y0,a(i)-9),1.52,9)
            C('nightrail',x+27,y0,a(i)-9,.632,1.117,9,'x')
    for j in [-1,1]:
        M('fret',(x+20,y-334,369+j*2),(x+20,y+334,369+j*2),.913,1.16)
        M('alabaster',(x+25,y-337,343+j),(x+25,y+337,343+j),1.031,1.31)
        for h in range(9):
            z=134+24*h
            C('throat',240,58+j*338.8,z,43.682,3.6,62)
            C('radial',240,58+j*338.8,z+2.167,44.31,1.1,62)
            C('carved',240,58+j*338.8,z+4.1,44.901,2.67,62)
    g.finish()
    surface('claret',0x992d28,.686,.025,'~',1.1,.096,.167,Sheen_Weight=.393)
    for j in (-1,1):
        g=Geo('Liveries • pennants')
        T=g.tube
        for i in range(4):
            yy=58+j*(224+i*26.4)
            T('fret',(245,yy,332),(293,yy,348),1.041,9)
            T('carved',(286,yy-12,344),(286,yy+12,344),.917,9)
            T('radial',(286,yy-11,344.82),(286,yy+11,344.82),.434,9)
        g.finish()
        def flag(time):
            g=Geo('Pennants')
            for i in range(4):
                yy=58+j*(224+i*26.4)
                def p(u,v):
                    xx=286-9.743*v+v**.73*(1.67*sin(18.33*u+time-v*4.31)+1.49*sin(12.17*v+3.01*u+time*.674+i+2*j)+2.144*cos(11.481*u-v*6.361+time*1.13))
                    return xx,yy+19.78*(u-.5)+v**1.436*(11.18+3.723*sin(time*1.29+4*v+i)),343.618-(58+11.53*i+7.211*sin(u*pi))*v+v*.793*sin(time*3.34+u*13.431+11*v)
                for a in range(24):
                    for b in range(38):
                        u=a/24;v=b/38
                        m='or' if a in [1,22] or b in [2,36]  else 'claret'
                        g.sheet(m,[p(u,v),p((a+1)/24,v),p((a+1)/24,(b+1)/38),p(u,(b+1)/38)])
                def seal(angle,w):
                    return V(p(.5+w*cos(angle),.291+w*19.78/(63+11.53*i)*sin(angle)))+V((.254,0,0))
                for w,thick in [(.283,.441),(.229,.147),(.113,.353)]:
                    for l in range(42):g.tube('or',seal(l*tau/42,w),seal((l+1)*tau/42,w),thick,5)
                for l in range(12):g.tube('oldgold',seal(l*tau/12,.111),seal(l*tau/12,.303),.18,5)
            return g
        g=flag(0);ob=g.finish()
        ob.shape_key_add(name='Harbour wind')
        for k in range(1,7):
            h=flag(k*.747);m=ob.shape_key_add(name='Breeze '+str(k))
            m.data.foreach_set('co',np.asarray(h.v,dtype=np.float32).ravel())
            for q in [-1,0,1]:
                m.value=float(q==0);m.keyframe_insert(data_path='value',frame=161+13*(k+q))
