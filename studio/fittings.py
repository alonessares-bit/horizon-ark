from metal import *
def fern(x,y,z,size=1,variant=0):
    if 'leaf' not in mats:
        for i,c in enumerate([0x32462b,0x3b512b,0x61612e,0x2d4330,0x3e5a32,0x636a35]):
            m=surface('leaf'+str(i),c,.48,0,'~',23,.0008,.14,Sheen_Weight=.12)
            n=m.node_tree;o=n.nodes.get('Material Output');t=node(n,'BsdfTranslucent',200,-170);t.inputs[0].default_value=rgba(0x9da349)
            q=node(n,'MixShader',430,50);q.inputs[0].default_value=.17;link(n,t,q,0,2);link(n,n.nodes.get('Principled BSDF'),q,0,1);link(n,q,o)
    g=Geo('Kentia palm • bronze pot')
    g.lathe('jade',(0,0,0),[(.421,0),(.475,.029),(.47,.11),(.396,.14),(.535,.652),(.534,.82),(.588,.844),(.592,.907),(.51,.935),(.478,.84),(.431,.711)],44)
    for h,r,w in [(.12,.452,.018),(.8,.54,.015),(.856,.587,.014),(.915,.576,.023)]:g.tor('oldgold',0,0,h,r,w,44)
    g.cyl('dark',0,0,.806,.503,.06,27)
    for i in range(24):
        t=i*tau/24
        g.tube('oldgold',(.414*cos(t),.414*sin(t),.157),(.539*cos(t),.539*sin(t),.661),.013,6)
    r=random.Random(3903+variant)
    for j in range(17):
        t=j*2.4+r.random()*.42;c=cos(t);s=sin(t)
        D=V((c,s,0));W=V((-s,c,0))
        H=r.uniform(1.6,2.93);l=r.uniform(.85,1.68);u=r.uniform(.47,.87)
        if j<5:l*=.38;u=.25
        if j>12:H*=.54
        def spine(f):
            return D*(.13+l*f**1.34)+V((0,0,.796+H*(1.49*f-u*f*f*1.36)))
        for k in range(12):g.tube('leaf3',spine(k/12),spine((k+1)/12),.015-.011*k/12,5)
        for i in range(18):
            f=.33+.66*i/18
            for side in [-1,1]:
                o=spine(f+r.random()*.018)
                L=(.125+.341*sin(i*pi/21))*r.uniform(.78,1.19)
                p=D*(L*.82)+W*side*L+V((0,0,L*r.uniform(-.57,.08)))
                v=D*r.uniform(.031,.05)
                end=o+p-V((0,0,L*.73))
                mid=o+p*.49+V((0,0,L*.105))
                m='leaf'+str(r.randrange(6))
                g.sheet(m,[o,mid-v,end,mid]);g.sheet(m,[o,mid,end,mid+v+V((0,0,.025))])
    obj=g.finish();obj.location=(x,y,z);obj.scale=(size,)*3;return obj
def bench(x,y,z,length=3.6):
    g=Geo('Sapele waiting bench');B=g.box
    for i in range(6):B('wood',x+(i-2.5)*.108,y,z+.485,.101,length,.067)
    for i in range(6):B('walnut',x-.29-i*.027,y,z+.599+i*.106,.057,length,.093,0,-.19)
    for side in [-1,1]:
        Y=y+side*(length*.5-.202)
        B('iron',x,Y,z+.427,.694,.081,.083)
        g.beam('iron',(x-.267,Y,z+.41),(x-.423,Y,z+1.199),.063,.074)
        for j in [-1,1]:
            g.beam('iron',(x+j*.27,Y,z+.02),(x+j*.168,Y,z+.426),.088,.087)
            B('brass',x+j*.268,Y,z+.051,.17,.111,.064)
        g.tor('iron',x-.004,Y,z+.559,.261,.031,24,6,'y',pi,pi)
        B('wood',x,Y,z+.836,.74,.119,.049)
        B('brass',x+.328,Y,z+.826,.033,.126,.058)
        for i in range(6):g.cyl('brass',x-.251-i*.027,Y,z+.599+i*.106,.014,.012,9,'x')
    return g.finish((x,y,z),.008)
def trunk(x,y,z,w=.89,d=.48,h=.43,mat='wood',theta=0):
    g=Geo('Voyager • leather steamer case');B=g.box
    B(mat,0,0,h*.5,w,d,h)
    B('walnut',0,0,h*.702,w+.015,d+.014,.022)
    for side in [-1,1]:
        x1=side*w*.301
        B('black',x1,0,h*.5,.061,d+.026,h+.026)
        for a in [-1,1]:
            B('oldgold',x1+.025*a,0,h*.5,.003,d+.03,h+.03)
        B('oldgold',x1,-d/2-.018,h*.736,.091,.022,.102)
        B('brass',x1,-d/2-.034,h*.744,.061,.022,.048)
        B('black',x1,-d/2-.05,h*.735,.029,.006,.016)
        for j in [-1,1]:
            for k in [0,h-.073]:
                B('oldgold',side*(w/2-.047),j*(d/2-.047),k+.036,.118,.117,.084)
                for e in range(2):g.cyl('gold',side*(w/2-.071+e*.037),j*(d/2+.013),k+.03,.007,.012,9,'y')
        B('brass',w*side*.12,0,h+.021,.076,.089,.046)
        g.tube('oldgold',(w*side*.12,0,h+.024),(w*side*.091,0,h+.082),.013)
    g.cyl('black',0,0,h+.079,.021,w*.202,16,'x')
    ob=g.finish(bevel=.006);ob.location=(x,y,z);ob.rotation_euler.z=theta
    return ob
def railing(x,y,z,length,vertical=True,height=1.15,decor=True):
    g=Geo('Pier balustrade')
    for k in range(int(length/.225)+1):
        dx=length*k/max(1,int(length/.225))
        g.cyl('iron',dx,0,height*.5,.022 if k%6 else .05,height,8)
        if k%6==0:g.ball('brass',dx,0,height+.031,.065,n=12,k=7)
        if decor and k%2==0:g.tor('oldgold',dx,0,height*.67,.195,.012,15,5,'y')
    for h,m in [(.18,'iron'),(height-.13,'iron'),(height,'brass')]:g.box(m,length*.5,0,h,length,.109,.059)
    ob=g.finish();ob.location=(x,y,z);ob.rotation_euler.z=pi/2 if vertical else 0;return ob
