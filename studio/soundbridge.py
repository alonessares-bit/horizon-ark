"""The tide exchange on the seventh radial. One walled city in two scales.
The long axis coincides with the radial rail at 210°. All measurements in metres.
"""
from metal import *
from basilica import X,Y
def exchange():
    rr=random.Random(7190902)
    g=Geo("VII • the bell bridge / funicular exchange")
    B,C,T,M,D=g.box,g.cyl,g.tube,g.beam,g.rim
    def dock(x,y,r,h):
        C('span',x,y,h-128,r,254,24,'z',.935*r)
        for m,f,a,b in [('carbon',.966,0,61),('nave',.942,31,91),('urban',.902,62,74),('fret',1.017,81,11),('sodium',1.024,85,3.75),('toll',1.067,92,8),('aqua',.961,111,30),('fret',.977,124,8)]:
            C(m,x,y,h+a,r*f,b,32)
        for j in range(24):
            t=j*tau/24
            B('pressure',x+cos(t)*.947*r,y+sin(t)*.947*r,h+35,r*.115,r*.09,92,t)
    def spire(x,y,z,r):
        C('span',x,y,z+96,r,192,12,'z',r*.87)
        for j in range(12):
            t=tau*j/12
            B('lumen',x+r*.92*cos(t),y+r*.92*sin(t),z+64,r*.17,r*.396,124,t)
            B('fret',x+r*.89*cos(t+.256),y+r*.89*sin(t+.256),z+80,r*.31,r*.097,161,t)
        for m,d,w,h in [('aqua',149,1,13),('sodium',158,.96,4.91),('fret',163,1.017,6),('toll',178,.823,25)]:
            C(m,x,y,z+d,r*w,h,16)
        C('fret',x,y,z+211,r*.772,66,14,'z',r*.186)
        C('blinker',x,y,z+249,r*.173,16,12)
        T('aurum',(x,y,z+254),(x,y,z+283),1.51,8,.579)
    # Two different profiles. A pair of thin fins on each tower gives the gold line a dark edge.
    def tower(x,h):
        dock(x,0,192,87)
        B('quay',x,0,185,319,282,396)
        for s in [-1,1]:
            y=113*s
            # Foundations, projecting bays, four stepped lantern floors.
            for i in range(4):
                st=[296.,h-169,h-83,h-24][i];en=[h-157,h-73,h-14,h+17][i]
                w=[226,193,149,101][i]
                B('blueglass' if i else 'urban',x,y,(st+en)/2,w,91-i*10,en-st)
                for dz,m in [(-12,'fret'),(-7,'rush'),(0,'span')]:
                    B(m,x,y,en+dz,w+13.8,102-i*10,3.94 if dz<0 else 10)
                for j in range(9):
                    B('fret' if (j%4==0) else 'aqua',x+(j-4)*w*.121,y+s*(46-i*5),(st+en)/2,8.31,17.1,en-st)
            for i in [-1,1]:
                for j in range(3):
                    r=x+i*(87+j*26)
                    k=h-17-j*61
                    a=y+s*(23+8*j)
                    B('toll',r,a,(k+171)*.5,29,81,k-171)
                    B('fret',r,a+s*39,(k+219)/2,21,10,k-219)
                    B('radial' if j==0 else 'or',r,a+s*45,(k+251)/2,5.48,4,k-253)
                    C('aqua',r,a,k+17,16.54,42,8,'z',7)
                    C('sodium',r,a,k+44,5.5,16,8)
                B('span',x+i*88,y,h-281,69,137,126)
            for j in range(int((h-498)/17.8)):
                z=332+17.8*j
                B('span',x,y,z,239,108,4)
                for k in range(-5,6):
                    B(rr.choice(['urban','nacre','way','lobby','relay']),x+k*17.976,y+s*47,z+7,12,9.8,7)
            # The double-faced tide indicator above the glass bridge.
            z=h-126
            for r,d,w,m in [(88,52,42,'toll'),(83,96,8,'fret'),(76,97,3,'way'),(72,113,7,'aurum'),(58,107,11,'nave'),(47,111,5,'rush'),(30,110,30,'span'),(26,114,3,'sodium')]:
                D(m,x,y+s*d,z,r,w,12,56,'y')
            C('span',x,y+s*78,z,81,23,48,'y')
            for j in range(32):
                t=tau*j/32
                B('way' if not j%4 else 'fret',x+63*cos(t),y+s*114,z+63*sin(t),23 if j%4 else 33,8,4.1,0,-t,0)
            C('magnesium',x,y+s*115,z,12,18,28,'y')
        B('toll',x,0,h-87,192,194,158)
        B('fret',x,0,h-49,213,216,17)
        B('lumen',x,0,h-10,111,168,81)
        C('span',x,0,h+29,86,15,24)
        C('way',x,0,h+38,84,5,24)
        C('fret',x,0,h+43,88,6,24)
        # A copper and glass lantern between tall poles.
        g.ball('nave',x,0,h+51,81,81,102,36,14)
        for j in range(18):
            t=tau*j/18
            def rib(k):
                b=k*pi/16
                return x+82*cos(b)*cos(t),82*cos(b)*sin(t),h+51+103*sin(b)
            for k in range(8):T('aurum',rib(k),rib(k+1),2.7,6)
            if not j%3:
                C('fret',x+82*cos(t),82*sin(t),h+74,5.91,72,8,'z',3.2)
                C('sodium',x+82*cos(t),82*sin(t),h+119,3.61,18.91,8,'z',1.01)
        for z,r,d,m in [(0,22,29,'fret'),(19,28,8,'rush'),(41,21,39,'blueglass'),(61,26,8,'fret'),(76,19,23,'radial')]:
            C(m,x,0,h+153+z,r,d,18)
        C('or',x,0,h+282,18,96,14,'z',2.6)
        C('fret',x,0,h+335,2.3,42,10)
        C('blinker',x,0,h+360,4.3,11,9)
    # A truss along the inhabited rail, one traversable deck and a lower continuous conduit.
    for dy,w,z,h,m in [(0,132,295,41,'span'),(0,112,333,37,'lumen'),(0,136,356,15,'quay')]:
        B(m,5888,dy,z,3781,w,h)
    for s in [-1,1]:
        for dy,w,z,h,m in [(72,16,301,9,'or'),(71,13,316,6,'rush'),(63,9,355,12,'fret'),(64,7,365,3,'way'),(39,5,363,9,'radial')]:
            B(m,5888,s*dy,z,3781,w,h)
        for i in range(142):
            x=4013+26.67*i
            B('fret',x,s*61,333,5,14,48)
            B('span',x,s*53,288,18,61,36)
            if i%3==0:B('helium',x,s*73,319,11,4,7)
    for r,H in [(5297,596),(6518,762)]:tower(r,H)
    for r in [4086,7717]:
        dock(r,0,151,135)
        for s in (-1,1):spire(r,s*95,272,43)
    for lo,hi,a,b in [(4086,5297,402,582),(5297,6518,582,748),(6518,7717,748,413)]:
        for s in [-1,1]:
            for i in range(64):
                def chord(j,dy=0,dz=0):
                    t=j/64
                    return lo+(hi-lo)*t,s*(99+dy),a+(b-a)*t-(.778 if lo==5297 else .418)*(hi-lo)*t*(1-t)+dz
                T('fret',chord(i),chord(i+1),7.7,9)
                T('sodium',chord(i,6,4),chord(i+1,6,4),2.638,7)
                if i%2==0:
                    x,y,z=chord(i)
                    M('or',(x,s*64,348),(x,y,z),4.78)
                def rail(j):
                    t=j/64
                    return lo+44+(hi-lo-88)*t,s*53,262-155*(2*t-1)**2
                M('fret',rail(i),rail(i+1),15,26)
                if i%3==0:
                    x,y,z=rail(i)
                    M('span',(x,y,z),(x,y,293),14.5)
    # The clear roof of the island transfer platform.
    B('nave2',5913,0,386,678,115,48)
    for j in range(8):
        z=389+44*sin(j*pi/8);y=64*cos(j*pi/8)
        z1=389+44*sin((j+1)*pi/8);y1=64*cos((j+1)*pi/8)
        M('nave',(5913,y,z),(5913,y1,z1),5.41,686,(1,0,0))
        for i in range(29):
            x=5570+24.5*i
            M('fret' if i%4 else 'way',(x,y,z),(x,y1,z1),6.61,4.3,(1,0,0))
    # Low stepped warehouses along the exchange. Avoid repeating the same glint.
    for i in range(27):
        x=4280+125*i
        if min(abs(x-5297),abs(x-6518))<307:continue
        y=rr.choice([-1,1])*rr.uniform(231,298)
        z=rr.uniform(181,391)
        B('urban',x,y,z*.47,90,113,1.05*z)
        for j in range(5):
            B('fret',x,y,z-21*j,93,116,4.4)
        B('blueglass',x,y,z+17,69,89,32)
        B('sodium',x,y,z+31,62,91,3.2)
        if i%3==1:spire(x,y,z+12,31)
    # Passenger levels merge into an interchange at one end and a lift throat at the other.
    for x,s in [(4086,-1),(7717,1)]:
        dock(x+91*s,0,134,116)
        for m,z,w,h in [('quay',248,202,101),('nave',294,184,82),('toll',319,197,13),('rush',331,192,5),('carbon',352,212,23),('blueglass',383,187,41),('fret',407,211,13)]:
            B(m,x+87*s,0,z,211,w,h)
        for j in range(9):
            B('fret',x+4*s+s*j*21,0,315,7.58,197,176)
        if s==1:
            for z,w,h,m in [(282,81,42,'toll'),(328,69,51,'urban'),(357,82,8,'fret'),(361,83,4,'helium')]:
                B(m,x+241,0,z,261,w,h)
    # Hero rooflines replace the undifferentiated lights of the distant city as the lens descends.
    crowns=[]
    for i in range(36):
        t=rr.uniform(-.351,.151)
        r=rr.uniform(4530,7222)
        if abs(t)<.099 or abs(t+.229)<.023:continue
        x,y=r*cos(t),r*sin(t)
        h=rr.uniform(254,421)
        radius=rr.uniform(46,81)
        if any((x-u)**2+(y-v)**2<(radius+w+136)**2 for u,v,w in crowns):continue
        crowns.append((x,y,radius))
        C('span',x,y,h*.5-53,radius+4,h+117,8)
        C('lumen' if i%4 else 'blueglass',x,y,h*.5,radius+6.32,h,16)
        for j in range(8):
            a=t+j*tau/8
            B('aqua' if i%3 else 'fret',x+radius*cos(a),y+radius*sin(a),h/2,18.3,17,h+13,a)
        for j in range(6):
            z=h-j*21.56
            C('fret' if j%3==0 else 'toll',x,y,z,radius+11,7.96,16)
            if i%3==0 and not j%4:C('lobby',x,y,z+6,radius+8,5,16)
        C('nave',x,y,h+28,radius,59,16,'z',radius*.647)
        C('fret',x,y,h+56,radius*.726,9,16)
        if i%5 in (0,2):
            B('aqua',x,y,h+112,radius*.82,radius*.812,122,t)
            for j in range(8):
                B('urban',x,y,h+73+12*j,radius*1.051,radius,9,t)
            for s in [-1,1]:
                C('fret',x+s*radius*.634,y,h+139,radius*.141,167,8,'z',radius*.061)
                C('radial',x+s*radius*.634,y,h+207,radius*.064,14.6,8)
        elif i%4:
            C('urban',x,y,h+76,radius*.559,35,12)
            C('or',x,y,h+94,radius*.598,4,12)
            C('nave2',x,y,h+131,radius*.541,77,12,'z',7.13)
            C('aurum',x,y,h+175,4.35,31,8,'z',2.13)
            if i%3==1:C('blinker',x,y,h+192,3.879,5.471,6)
        else:
            g.ball('nave2',x,y,h+56,radius*.643,radius*.643,radius*.746,24,12)
            C('or',x,y,h+66,radius*.678,2.39,24)
    ob=g.finish()
    ob.location=(X,Y,0)
    ob.rotation_euler.z=pi+pi/6
