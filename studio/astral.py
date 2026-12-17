from metal import *
def rotor(ob,axis,degs,zero=0):
    a=ob.driver_add('rotation_euler',axis);a.driver.expression=f'{radians(zero)}+frame*{radians(degs)/24}'
    return ob
def clock(y=30,z=9.75):
    g=Geo('Calibre XVII • frame');x=0
    for s in [-1,1]:
        for dx in [-.4,.4]:
            g.tube('iron',(s*1.36,y+dx,z+3.49),(s*2.1,y+dx,17.99),.071)
            g.tube('gold',(s*1.51,y+dx,z+3.43),(s*2.25,y+dx,18),.029)
            for i in [0,.27,.7,1]:
                g.ball('brass',s*(1.36+i*.74),y+dx,z+3.49+i*(17.99-z-3.49),.117,.117,.18)
        g.tor('oldgold',s*1.36,y,z+3.58,.4,.076,42,9,'x')
        g.box('brass',s*1.33,y,z+3.42,.25,1.32,.22,0,s*.38)
    for r,w,d,m in [(3.79,.07,.46,'brass'),(3.7,.134,.76,'jade'),(3.56,.22,1.09,'iron'),(3.399,.082,1.17,'oldgold'),(3.32,.078,1.13,'brass'),(3.2,.14,.72,'black'),(3.08,.127,.66,'jade'),(2.967,.079,.8,'oldgold')]:
        g.rim(m,x,y,z,r,w,d,192,'y')
    for r,w,d,m in [(3.75,.031,.395,'gold'),(3.657,.012,.409,'warm'),(3.577,.013,.551,'brass'),(3.51,.015,.554,'gold'),(3.372,.038,.589,'brass'),(3.23,.029,.366,'goldline'),(3.17,.021,.357,'brass'),(3.01,.015,.416,'gold'),(2.934,.035,.409,'brass')]:
        g.tor(m,x,y-d,z,r,w,192,9,'y')
    for j in range(120):
        a=tau*j/120;c=cos(a);s=sin(a)
        g.cyl('gold' if j%5 else 'oldgold',3.58*s,y-.559,z+3.58*c,.028 if j%5 else .054,.035,9,'y')
        if j%5==0:
            g.box('oldgold',3.645*s,y,z+3.645*c,.14,.97,.36,0,a)
            g.box('brass',3.654*s,y-.492,z+3.654*c,.079,.03,.296,0,a)
            g.cyl('gold',3.646*s,y-.52,z+3.646*c,.037,.032,10,'y')
    g.cyl('black',0,y+.23,z,3.143,.17,144,'y')
    g.rim('dial',x,y-.185,z,2.34,1.31,.081,192,'y')
    for r,w,m in [(1.711,.081,'gold'),(1.791,.023,'black'),(1.837,.008,'oldgold'),(1.95,.019,'ink'),(2.58,.012,'ink'),(2.622,.019,'ink'),(2.686,.01,'brass'),(2.834,.015,'ink'),(2.89,.026,'gold')]:
        g.rim(m,x,y-.233,z,r,w,.027,192,'y')
    for j in range(240):
        a=tau*j/240;c=cos(a);s=sin(a);long=j%20==0;tick=j%4==0
        r=2.83-(.127 if long else .082 if tick else .031)
        g.box('ink',r*s,y-.236,z+r*c,.041 if long else .022 if tick else .008,.018,2*(2.83-r),0,a)
        if tick:
            g.ball('ink',1.89*s,y-.237,z+1.89*c,.029 if long else .013,n=7,k=4)
        if long:
            num='XII I II III IV V VI VII VIII IX X XI'.split()[j//20]
            text(num,'ink',(2.27*s,y-.241,z+2.27*c),.815,(pi/2,a,0),'BASKVILL.TTF',.014,.91,bevel=.002)
            g.box('gold',2.847*s,y-.24,z+2.847*c,.066,.024,.066,0,a+pi/4)
    g.cyl('jade',0,y+.117,z,1.713,.02,120,'y')
    for j in range(72):
        a=tau*j/72
        g.box('oldgold',1.42*sin(a),y+.084,z+1.42*cos(a),.011,.038,.55,0,a)
    g.rim('gold',0,y+.05,z,1.55,.022,.048,128,'y')
    for j in range(56):
        a=tau*j/56
        g.ball('lamp' if j%7==0 else 'cream',1.55*sin(a),y+.02,z+1.55*cos(a),.021,n=8,k=4)
    g.finish()
    from watch import works,cap
    works(y,z)
    g=Geo('Celestial navigation • solar ring')
    for r,t,m in [(1.572,.018,'brass'),(1.20,.022,'oldgold'),(.895,.036,'brass'),(.316,.025,'gold')]:
        g.tor(m,0,y-.177,z,r,t,96,7,'y')
    for a in [pi/12,pi*.812,pi*1.355]:
        g.ball('gold',1.2*sin(a),y-.18,z+1.2*cos(a),.091,n=24,k=14)
    # The offset sphere faces the concourse, behind the hands.
    for i in range(16):
        t=tau*i/16
        g.box('brass',.414*sin(t),y-.184,z+.414*cos(t),.043,.052,.32 if i%2==0 else .17,0,t)
    g.cyl('gold',0,y-.19,z,.285,.1,60,'y')
    g.tor('goldline',0,y-.249,z,.224,.024,64,8,'y')
    g.finish()
    for i,(r,ang,w,h,m,rate) in enumerate([(1.91,-55.2125,.132,.365,'black',1/120),(2.56,58.35,.092,.432,'burnish',.1),(2.817,261,.027,.513,'ruby',6)]):
        g=Geo('Sidereal hand '+str(i))
        g.box(m,0,y-h,z+(r-.58)*.5,w,.059,r+.58)
        g.box('gold' if i!=2 else 'red',0,y-h-.032,z+r*.43,w*.36,.012,r*.8)
        g.rim(m,0,y-h,z-.62,w*1.89,.033,.065,36,'y')
        if i!=2:
            g.box(m,0,y-h,z+r-.148,w*1.8,.065,w*1.8,0,pi/4)
            g.cyl('gold',0,y-h-.045,z+r-.148,w*.4,.039,20,'y')
        g.cyl(m if i else 'oldgold',0,y-h,z,.207-.042*i,.096,48,'y')
        rotor(g.finish((0,y-h,z),.002),1,rate,ang)
    cap(y,z)
cams={'01':(0,16,7.6,0,30,9.7,32,0,3.6),'02':(2.55,25.6,8.7,.65,30,10.4,67,4.45,2.8),'03':(-1.1,27.55,9.45,-.4,29.9,9.7,63,2.04,2.8)}
def build(a,air):
    clock()
    area('Museum',(-2,22,13),(0,30,9),480,0xffcb8a,7)
