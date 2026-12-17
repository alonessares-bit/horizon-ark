"""Hand built spires in radial gravity and the structural web that carries them."""
from metal import *
from basilica import polar,array
def turret(g,r,t,z,b,rr):
    B=g.box
    h=b*rr.uniform(.75,1.9)
    m=rr.choice(['graycity','toll','fret','pressure'])
    light=rr.choices(['filament','relay','signalwhite','arclamp','windows'],[1,5,2,1,3])[0]
    def block(mat,u,d,w,l,side=0,off=0):
        a=polar(r-u,t,z+off)
        B(mat,a[0]-side*sin(t),a[1]+side*cos(t),a[2],d,w,l,t)
    block('toll',0,.192*b,.693*b,b)
    block(m,.425*h,h,.441*b,.872*b)
    for sign in [-1,1]:
        block('pressure',.45*h,.85*h,.066*b,b*.71,sign*.23*b)
        block('rim',.365*h,.805*h,.076*b,b*.107,sign*.237*b,sign*.424*b)
    for j in range(9):
        a=(j+.5)*h/10
        if j%4==0:block('rim',a,h*.023,.545*b,.932*b)
        for sign in [-1,1]:
            block(rr.choice([light,'signalwhite','toll','windows','windows']),a,h*.024,b*.089,b*rr.uniform(.139,.53),sign*.238*b)
    block(m,h*.918,h*.362,.287*b,.63*b)
    block('toll',h*1.024,h*.111,.394*b,.705*b)
    block('rim',h*1.091,h*.033,.37*b,.684*b)
    block('graycity',h*1.131,h*.107,.247*b,.327*b)
    if rr.random()<.7:
        for u in [-.23,0,.216]:
            length=rr.uniform(.09,.683)*b
            block('rim',1.09*h+length/2,length,.024*b,.024*b,u*.356*b,u*b)
            block(light,1.09*h+length,.013*b,.036*b,.036*b,u*.356*b,u*b)
def gothic(g,r,t,z,b,rr):
    axis=(-cos(t),-sin(t),0)
    p=polar(r,t,z)
    f=rr.choice([.81,1.23,1.89])
    def roundel(m,profile,n=16):
        g.lathe(m,p,[(w*b,h*b*f) for w,h in profile],n,axis,False,cap=True)
    roundel('toll',[(.766,0),(.777,.21),(.51,.38),(.492,1.24),(.241,1.471),(.24,1.96),(.037,2.384)],12)
    for i in range(4):
        d=.411+i*.191
        roundel('pressure',[(.46,d),(.562,d+.013),(.558,d+.133),(.46,d+.139)],16)
        roundel(rr.choice(['relay','relay','signalwhite','toll']),[(.527,d-.028),(.527,d)],16)
    roundel('rim',[(.583,1.19),(.584,1.27),(.361,1.37),(.354,1.53),(.22,1.601)],12)
    roundel('filament',[(.248,1.738),(.258,1.804)],12)
    roundel('fret',[(.271,1.805),(.259,1.936),(.089,2.13),(.072,2.38),(.016,2.87)],12)
    for q in range(8):
        s=cos(tau*q/8);c=sin(tau*q/8)
        def Vp(k,h):
            x,y,Z=polar(r-h*b*f,t,z+k*b*c)
            return (x-k*b*s*sin(t),y+k*b*s*cos(t),Z)
        g.beam('graycity',Vp(.584,.0),Vp(.557,1.25),.08*b)
        g.beam('rim',Vp(.557,1.25),Vp(.226,1.91),.08*b,.093*b)
def city(g,k,N,H,J):
    rr=random.Random(1705+k*13)
    B=g.box
    arc=tau/N
    for j in range(628):
        t=rr.random()*arc; z=rr.uniform(-H*.95,H*.95)
        r=rr.uniform(7130,8440);h=rr.uniform(108,622)
        b=rr.uniform(44,128)
        B(rr.choice(['rim','graycity','pressure','toll']),*polar(r,t,z),2*h,b,b*2.23,t)
        B('carbon',*polar(r-h,t,z),b*.52,b*1.192,b*1.629,t)
        for i in range(6):
            if rr.random()<.534:continue
            B(rr.choice(['relay','relay','signalwhite','filament','windows']),*polar(r-h-.295*b,t,z+b*((i-2.51)*.24)),.09*b,b*.61,.073*b,t)
    for j in range(122):
        t=(rr.random()*.93+.035)*arc;z=rr.uniform(-H*.91,H*.872)
        r=rr.uniform(6429,7904)
        size=rr.uniform(85,205)
        b=rr.uniform(8912,9638)
        B('graycity',*polar((r+b)/2,t,z),b-r+.41*size,size*.592,size,t)
        turret(g,r,t,z,size,rr)
    for j in range(21):
        t=rr.uniform(.06,.94)*arc;z=rr.uniform(-H*.97,H*.858)
        r=rr.uniform(5708,6911)
        size=rr.uniform(89,231)
        B('toll',*polar((r+8921)/2,t,z),8921-r+173,size*.91,size*1.6,t)
        gothic(g,r,t,z,size,rr)
    # The skylines break for the great bearings. Vertical members run edge to edge.
    for j in range(9):
        z=(j-4)*3352+121
        r=6002+419*sin(j)+111*cos(j*5)
        p=lambda k,r,z: polar(r,k*arc,z)
        for i in range(8):
            m=i/8;l=(i+1)/8
            g.beam('toll',p(m,r,z),p(l,r,z),84,52)
            g.beam('rim',p(m,r-37,z+25),p(l,r-37,z+25),14)
            g.beam('pressure',p(m,r,z-162),p(l,r,z-162),33)
            g.beam('fret',p(m,r,z-162*(i%2)),p(l,r,z-162*((i+1)%2)),24)
            if i%3:g.beam('filament' if j%3==2 else 'signalwhite',p(m+.009,r-46,z+3),p(l-.008,r-46,z+3),8)
        for h in [-1,1]:
            g.beam('rim',p(.43,r,z),p(.07 if h<0 else .83,8074,z+h*293),124,67)
        B('toll',*p(.49,r+1344,z),3021,217,331,.49*arc)
        gothic(g,r-64,.49*arc,z-24,133,rr)
    # Individual inspection hatches round the edge of the opening.
    for j in range(49):
        t=(j+rr.random()*.58)*arc/49
        w=rr.uniform(31,88)
        rr0=J-rr.uniform(394,921)
        z=H+rr.uniform(217,435)
        B('toll',*polar(rr0,t,z-131),rr.uniform(348,819),w,266,t)
        B(rr.choice(['pressure','rim','graycity']),*polar(rr0-82,t,z+8),241,w*.82,25,t)
        B('fret',*polar(rr0-118,t,z+22),211,w*.406,9,t)
        if j%4==0:B('signalwhite',*polar(rr0-138,t,z+33),147,w*.16,7,t)
    for j in range(8):
        t=(j+.49)*arc/8
        B('toll',*polar(J-140,t,H+308),783,144,138,t)
        for l in range(9):B('rim',*polar(J-421+61*l,t,H+381),28,128,36,t)
def drydocks(R,H,J):
    # Radial blinders, brass pressure bellows, soft work lights in the service trenches.
    N=72
    rr=random.Random(32476)
    variants=[]
    for k in range(6):
        g=Geo('Survey ring • '+str(k))
        B=g.box;T=g.tube;M=g.beam
        for j in range(34):
            t=(j+rr.random()*.38)*tau/(N*34)
            z=H+386
            r=J+rr.uniform(77,316)
            B('pressure',*polar(r,t,z),224,22,16,t)
            B('graycity',*polar(r,t,z+14),162,23,15,t)
            if j%4!=0:
                B('toll',*polar(r+26,t,z+26),113,17,11,t)
                B(rr.choice(['filament','magnesium','signalwhite','toll']),*polar(r+29,t,z+32),78,6,4,t)
            if j%8==0:
                g.cyl('fret',*polar(r-112,t,z+16),44,64,12)
                g.cyl('graycity',*polar(r-112,t,z+57),32,29,12)
                g.cyl('toll',*polar(r-112,t,z+78),14,19,12)
                T('rim',polar(r-112,t,z+81),polar(r-112,t,z+172),3.5,5)
                g.cyl('relay',*polar(r-112,t,z+174),5,6,5)
        for j in range(3):
            r=J+42+j*153
            g.tor('fret' if j==2 else 'toll',0,0,H+451,r,8,24,6,'z',tau/N)
            g.tor('pressure',0,0,H+472,r,5,24,6,'z',tau/N)
            g.tor('rim',0,0,H+433,r+18,3,24,6,'z',tau/N)
            if j!=1:g.rim('filament',0,0,H+464,r+11,4,8,24,'z',.791*tau/N)
            for i in range(18):
                p=lambda u,z:polar(r,u*tau/N/18,H+z)
                M('rim',p(i,392),p(i+.38,472),7)
                M('rim',p(i+.38,472),p(i+1,392),7)
        for j in range(40):
            t=(j+.384)*tau/N/40
            z=H+211
            rr0=J+387
            w=13 if j%3 else 22
            B('pressure',*polar(rr0,t,z),41,w,341,t)
            B('rim',*polar(rr0+15,t,z),33,w*.42,239,t)
            if j%4:
                B('toll',*polar(rr0+27,t,z-52),7,w*1.28,188,t)
                if j%2:B('relay',*polar(rr0+32,t,z-62),3,4,133,t)
            else:
                for h in range(6):B('toll',*polar(rr0+32,t,z-101+34*h),26,w*1.72,9,t)
        for h,m in [(27,'toll'),(209,'graycity'),(345,'toll'),(363,'fret')]:
            g.tor(m,0,0,H+h,J+419,8,24,5,'z',tau/N)
        for j in range(380):
            t=rr.uniform(0,tau/N)
            a=rr.uniform(.51,.776)
            r=R+13
            l=rr.uniform(18,48)
            w=rr.uniform(78,289)
            h=rr.uniform(23,113)
            def P(u=0,v=0,o=0,angle=t):
                d=r+o
                x,y,z=polar(d*sin(a)+u*cos(a),angle,d*cos(a)-u*sin(a))
                return x-v*sin(angle),y+v*cos(angle),z
            B(rr.choice(['toll','graycity','pressure','palladium2']),*P(),w,l,h,t,a)
            if j%5:
                B('toll',*P(o=.53*h),w*.86,l*.827,h*.104,t,a)
                if j%3==0:
                    for i in range(4):
                        B(rr.choice(['signalwhite','toll','filament','relay']),*P(w*(i-1.5)*.166,o=.611*h),w*.117,l*.167,h*.056,t,a)
            else:
                T('rim',P(-w*.41,0,h*.55),P(.43*w,0,h*.55),6,7)
                T('toll',P(-w*.41,-9,h*.55),P(.43*w,-9,h*.55),5,7)
                for i in (-1,0,1):B('pressure',*P(.36*w*i,o=h*.55),16,l*1.3,19,t,a)
            if j%31==0:
                for i in range(7):
                    B('rim',*P(i*13-w*.5,0,h*.67),6,74,42,t,a)
        variants.append(g.finish())
    array(variants,N,0,0,0)
