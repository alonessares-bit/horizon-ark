"""Close-up clockwork. Milled involute profiles, guilloché, rose-cut bearings, slotted screws."""
from metal import *
from calibre import train
def build(gang,y,z):
    from astral import rotor
    r=gang.R
    m='burnish' if gang.steel else 'oldgold'
    edge='nickel' if gang.steel else 'brass'
    g=Geo('Meridian • '+str(gang.count)+' teeth')
    d=.032
    outline=gang.profile();L=len(outline)*gang.count
    nodes=[];faces=[]
    # Root, machined face, outer flank and back. Store each face in local spindle coordinates.
    for i in range(gang.count):
        for a,R in outline:
            t=i*gang.period+a
            inner=r-.051
            for rr,k in [(inner,-d),(R,-d),(R,d),(inner,d)]:
                nodes.append((rr*sin(t),k,rr*cos(t)))
    for i in range(L):
        j=i*4;k=((i+1)%L)*4
        faces.extend([(j+1,j,k,k+1),(j+2,j+1,k+1,k+2),(j+3,j+2,k+2,k+3),(j,j+3,k+3,k)])
    g.emit(nodes,faces,m)
    for R,w,h,k,col in [(r*.82-.032,.263*r,.059,0,m),(r-.059,.022,.075,0,m),(r*.732-.015,.011,.021,-.034,edge),(r-.061,.008,.029,-.032,edge),(.195*r,.096*r,.082,0,edge)]:
        g.rim(col,0,k,0,R,w,h,132,'y')
    g.cyl('ink',0,0,0,.176*r,.104,64,'y')
    g.tor(edge,0,-.062,0,.127*r,.024*r,48,8,'y')
    g.tor('gold',0,-.067,0,.092*r,.014*r,42,7,'y')
    g.cyl('ruby' if not gang.steel else 'gazette',0,-.072,0,.093*r,.044,16,'y',.076*r,sm=False)
    g.cyl('gold',0,-.087,0,.027*r,.021,14,'y')
    # Slightly bow the spokes, then inlay a thin strip into each one.
    count=8 if gang.count>=40 else 5
    for i in range(count):
        a=tau*i/count
        for hand in [-1,1]:
            def p(k,y):
                b=a+hand*(.016+.148*k*k)
                return (sin(b)*r*(.19+.564*k),y,cos(b)*r*(.19+.564*k))
            for j in range(7):
                u=j/7;v=(j+1.071)/7
                g.beam(m,p(u,0),p(v,0),r*(.096-.059*u),.041)
                g.beam(edge,p(u,-.022),p(v,-.022),r*(.032-.011*u),.009)
        x=.824*r*sin(a);w=.824*r*cos(a)
        g.cyl(edge,x,-.038,w,.038*r,.024,20,'y')
        g.cyl('steel',x,-.048,w,.026*r,.017,12,'y')
        g.box('ink',x,-.058,w,r*.007,.004,r*.04,0,a+.781)
    for i in range(gang.count*2):
        t=tau*i/(2*gang.count);x=.785*r*sin(t);w=.785*r*cos(t)
        g.box(edge,x,-.032,w,.005,.006,.041*r if i%4 else .061*r,0,t)
    ob=g.finish(bevel=.00112)
    ob.location=(gang.x,y-.002,z+gang.z)
    rotor(ob,1,degrees(gang.omega),degrees(gang.start))
def works(y,z):
    for name,col,rough,m,glow in [('burnish',0x22506a,.262,.853,0),('ruby',0xad1318,.133,.47,.209),('gazette',0x266fbd,.133,.618,.436)]:
        if name not in mats:surface(name,col,rough,m,'~',8,.0008,.07,glow=glow,Coat_Weight=.824)
    for g in train():build(g,y,z)
    g=Geo('Celestial wheel • guilloché')
    for j in range(192):
        t=tau*j/192
        r=1.583 if j%4 else 1.603
        g.box('oldgold',r*sin(t),y-.131,z+r*cos(t),.008,.033,.121 if j%4 else .183,0,t)
        if j%8==0:g.ball('gold',1.653*sin(t),y-.172,z+1.653*cos(t),.014,n=10,k=6)
    for r,w,m in [(.337,.004,'ink'),(.368,.006,'burnish'),(.309,.007,'brass'),(.332,.006,'gold'),(.348,.004,'gold')]:
        g.tor(m,0,y-.217,z,r,w,96,7,'y')
    for k in range(48):
        a=k*tau/48
        g.box('gold',.364*sin(a),y-.21,z+.364*cos(a),.009,.01,.054,0,a)
        if k%3==0:
            a+=pi/16
            for side in [-1.,1.]:
                g.beam('oldgold',(.351*sin(a+side*.093),y-.195,z+.351*cos(a+side*.093)),(.561*sin(a),y-.195,z+.561*cos(a)),.013,.036)
            g.cyl('burnish',.411*sin(a),y-.217,z+.411*cos(a),.031,.021,24,'y')
            g.cyl('gold',.411*sin(a),y-.229,z+.411*cos(a),.012,.014,16,'y')
    g.finish(bevel=.001)
def cap(y,z):
    g=Geo('Garnet • cabochon')
    for r,t,m,d in [(.128,.009,'brass',.564),(.117,.008,'burnish',.574),(.109,.0039,'gold',.582),(.095,.0071,'oldgold',.59),(.073,.014,'nickel',.606),(.048,.0063,'gold',.638)]:
        g.tor(m,0,y-d,z,r,t,48,7,'y')
    g.cyl('burnish',0,y-.581,z,.121,.046,48,'y')
    g.cyl('gold',0,y-.607,z,.077,.039,48,'y')
    g.ball('ruby',0,y-.639,z,.049,.034,.049,n=32,k=12)
    for k in range(12):
        a=tau*k/12
        x=.093*sin(a);dz=.093*cos(a)
        g.cyl('oldgold',x,y-.608,z+dz,.009,.018,10,'y')
        g.box('ink',x,y-.619,z+dz,.014,.004,.003,0,a)
    g.finish()
