"""Water gates. A vertical amber light well between haunched towers. Geometry in metres."""
from metal import *
from basilica import X,Y,array,pointg,polar
from breakwater import W,L
A=W-417
def lockpaint():
    surface('brun',0x33251f,.293,.713,'rusty_metal_02',.076,.29,.179)
    surface('al',0xb1a385,.355,.488,'old_sandstone_02',.008,.81,.28)
    surface('ferric',0x416a67,.413,.51,'rusty_metal_02',.053,.342,.241)
    surface('hardened',0x1b2a38,.283,.78,'concrete_wall_007',.043,.21,.118,Coat_Weight=.33)
    surface('rib',0x79a7be,.215,.563,'~',.177,.16,.186,Coat_Weight=.33)
    for i,col,p in [('voltage',0xff9e31,8.67),('sunbeam',0xffd692,22.),('blinker',0xff411e,7.81),('radial',0xffc171,2.6),('bluewire',0xb4e0fb,4.37)]:
        surface(i,col,glow=p).cycles.emission_sampling='NONE'
def flywheel(g,x,y,z,r,tint='ferric',N=36):
    c=g.cyl;T=g.tor;M=g.beam;B=g.box
    for m,u,w,d in [('brun',-.113,1.07,.12),('ferric',-.014,1,.082),('hardened',.084,.926,.146),('toll',.153,.396,.083),('al',.199,.238,.097),('span',.25,.184,.224),('radial',.371,.151,.047)]:
        c(m,x-u*r,y,z,w*r,d*r,64,'x')
    for m,u,w,d in [('toll',.061,1.023,.061),('or',.11,1,.014),('al',.108,.926,.033),('radial',.118,.84,.0136),('brun',.136,.714,.061),('or',.191,.714,.011),('toll',.163,.352,.017)]:
        T(m,x-u*r,y,z,w*r,d*r,72,8,'x')
    for j in range(N):
        t=tau*j/N
        for U,V,d,u,v,m in [(.226,.729,.051,.218,0,'fret'),(.734,.898,.033,.148,.0,'rim'),(.53,.615,.06,.164,.14,'windows')]:
            def p(u0,t0):return (x-u*r,y+r*u0*cos(t+t0),z+r*u0*sin(t+t0))
            M(m,p(U,0),p(V,v),d*r,d*r*.49,(1,0,0))
        if j%3==0:B('voltage',x-.196*r,y+r*.786*cos(t),z+r*.786*sin(t),.021*r,.214*r,.044*r,0,0,t)
def liftbank(g,x,y,z,r,h,s=1,finial=True,fine=False):
    B=g.box;C=g.cyl;T=g.tube;M=g.beam
    n=20
    # Each face is split between buttress, curtain wall and a cut-in elevator track.
    for m,u,w,b,v in [('span',.251,.965,.526,.889),('al',.32,.861,.62,.854),('lumen',.521,.836,.989,.787),('hardened',.786,.716,.447,.633)]:
        C(m,x,y,z+h*u,r*w,h*b,n,'z',r*v,False)
    for j in range(n):
        a=tau*j/n
        def box(m,rad,ht,w,d,hh,off=0):
            B(m,x+rad*cos(a)-off*sin(a),y+rad*sin(a)+off*cos(a),z+ht,w,d,hh,a)
        part=j%5==0
        ra=r*(.924 if part else .816)
        box('hardened',ra,h*.473,r*.143,r*(.237 if part else .139),h*.902)
        box('al' if part else 'ferric',ra+.082*r,h*.499,r*.139,.076*r,h*.881)
        for f in [-1,1]:
            box('fret',ra+.148*r,h*.478,r*.043,r*.021,h*.917,f*.046*r)
        box('radial' if j%3==0 else 'ferric',ra+.164*r,h*.488,.02*r,.022*r,h*.864)
        if j%2==1:box('rib',r*.841,.457*h,.079*r,.096*r,.689*h,.143*r)
        if part:
            for f in [-1,1]:
                T('al',(x+(ra+.024*r)*cos(a+.178*f),y+(ra+.024*r)*sin(a+.178*f),z+.683*h),(x+(ra+.183*r)*cos(a),y+(ra+.183*r)*sin(a),z+.944*h),r*.048,8)
                T('brun',(x+(ra+.024*r)*cos(a+.178*f),y+(ra+.024*r)*sin(a+.178*f),z+.034*h),(x+(ra+.183*r)*cos(a),y+(ra+.183*r)*sin(a),z+.353*h),r*.041,8)
    for i in range(20):
        u=(.521+i)/20
        rad=.973-.072*u
        C('brun' if i%2 else 'ferric',x,y,z+h*u,r*rad,r*.081,n)
        if i%3==0 or fine:
            C('hardened',x,y,z+h*u+r*.083,r*(rad+.034),r*.09,n)
            C('or' if i%6 else 'radial',x,y,z+h*u+r*.131,r*(rad+.028),r*.016,n)
        if i%6==0:
            for f in [-1,1]:
                B('ferric',x-.96*r,y+.178*f*r,z+h*u,.296*r,.337*r,r*.361)
                B('fret',x-1.127*r,y+.176*f*r,z+h*u+.013*r,.046*r,.282*r,r*.289)
            B('bluewire',x-1.17*r,y,z+h*u+.164*r,.029*r,.513*r,r*.031)
    z+=h
    for m,f,w,h0,v in [('hardened',-.311,1.06,.622,1.312),('ferric',.07,1.26,.133,1.25),('al',.193,1.34,.131,1.29),('lumen',.49,1.207,.569,1.207),('al',.781,1.267,.078,1.318),('hardened',.882,1.373,.133,1.28),('fret',1.047,1.229,.29,1.081),('ferric',1.492,1.041,.633,.629),('brun',1.813,.601,.189,.54),('basalt',2.204,.452,.638,.432),('fret',2.853,.454,.741,.117)]:
        C(m,x,y,z+r*f,r*w,h0*r,32,'z',v*r,False)
    for k,(w,h1) in enumerate([(1.31,.019),(1.34,.124),(1.272,.288),(1.299,.686),(1.317,.747),(1.337,.948),(.632,1.82),(.488,1.922),(.471,2.483)]):
        g.tor('radial' if k%3 else 'bluewire',x,y,z+r*h1,r*w,r*.016,48,6)
    for j in range(32):
        t=j*tau/32
        def p(rad,ht):return (x+rad*r*cos(t),y+rad*r*sin(t),z+r*ht)
        B('al',*p(1.235,.488),r*.182,r*.05,.491*r,t)
        T('brun',p(1.18,.917),p(.611,1.82),r*.052,7)
        if j%4==0:
            T('ferric',p(1.182,.884),p(.719,2.191),r*.083,9,r2=r*.022)
            T('fret',p(.776,2.012),p(.461,2.484),r*.024,8)
            C('blinker',*p(.713,2.251),r*.013,.175*r,7)
    if finial:
        C('hardened',x,y,z+3.529*r,r*.197,1.48*r,12,'z',r*.027)
        C('or',x,y,z+4.57*r,r*.027,1.01*r,9,'z',r*.0072)
        g.ball('blinker',x,y,z+5.076*r,r*.029)
    if fine:flywheel(g,x-1.266*r,y,z-.874*r,r*.661)
def cores(fine=True):
    lockpaint()
    g=Geo('Pillars of the tide')
    M=g.beam;B=g.box;C=g.cyl;T=g.tube
    for s in [-1,1]:
        liftbank(g,A,s*216,-144,99,2112,s,True,fine)
        liftbank(g,A-122,s*295,-128,58,1234,s,False,fine)
        for j,(m,w,r) in enumerate([('hardened',106,45),('ferric',89,54),('al',76,23),('brun',62,21),('radial',41,11),('voltage',31,14),('sunbeam',17,6)]):
            B(m,A+125-14*j,73*s,1152,r,w,2304)
        for i in range(31):
            z=25+i*73
            B('hardened',A+44,s*114,z,166,74,23)
            B('al' if i%3 else 'ferric',A+14,s*122,z+18,118,99,11)
            B('voltage' if i%5==0 else 'brun',A-48,s*124,z,13,61,5)
            if i%4==0:M('al',(A+131,116*s,z+121),(A+41,128*s,z),24,19)
        for h in [0,688,1376,2028]:
            M('ferric',(A-11,281*s,h+44),(A+298,364*s,h-59),37,56)
            B('toll',A+159,s*301,h,391,118,42)
            B('fret',A+118,s*263,h+11,499,109,9.41)
            B('radial',A+61,s*246,h+19,354,126,4.21)
        for j in range(14):
            y=rr=396+j*31
            h=286+920*(1-j/21)**2+115*sin(14*j)
            B('basalt',A+202,s*y,h/2-131,186,33.6,h+33)
            B('hardened',A+91,s*y,h/2-141,47,9.91,h-83)
            B('bluewire' if not j%4 else 'brun',A+57,s*y,h/2-91,24,4.69,h-61)
        # Substantial articulated outboard braces connect the lighthouse to the wall.
        for i in range(7):
            y=s*(183+71*i)
            z=1911-i*118
            M('fret',(A-36,y,z-348),(A+326,y,z+328),67,54)
            M('hardened',(A-48,y-16*s,z-292),(A+317,y-16*s,z+329),46,33)
    for z in [2142,2217,2257]:
        B('hardened',A+64,0,z,383,746,38)
        B('al',A-122,0,z+18,33,727,17)
        B('radial',A-143,0,z+16,11,607,3.41)
    for j in range(31):
        y=16*(j-15)
        B('ferric',A-97,y,2191,71,9,97)
        B('hardened',A-168,y,2205,11,5,51)
        if not j%3:B('or',A-175,y,2205,6,4,41)
    flywheel(g,A-182,0,2208,126,'al',48)
    for s in [1,-1]:
        for i in range(14):
            M('al',(A-144,s*(161+15*i),2121),(A-62,s*(285+17*i),2283),12,14)
    array([g.finish()],12)
