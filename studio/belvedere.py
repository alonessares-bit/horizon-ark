"""Lookout towers along the avenue. Model the two floors of the cornice at street-shot scale."""
from metal import *
from basilica import pointg,X,Y
def enrich(x,y,h,r,nom):
    g=Geo('Lightkeeper • '+nom)
    rr=random.Random(int(x+10007))
    B=g.box;C=g.cyl;R=g.rim;M=g.beam;T=g.tor
    def p(a,w,u):return (x+r*w*cos(a),y+r*w*sin(a),h*u)
    def tile(k,a,w,u,d,b,z):
        B(k,*p(a,w,u),d,b,z,a)
    def rail(k,w,z,d,b):
        R(k,x,y,h*z,r*w,d,b,128)
    # Flared exterior buttresses frame the boiler room and the window bays.
    for j in range(48):
        a=tau*j/48
        for i in range(8):
            za=.087*(i+1)
            if not j%3:
                tile('umber',a,.836,za+.027,2.44,4.15,.089*h)
                tile('carved',a,.851,za+.031,1.74,2.27,.082*h)
                tile('aurum',a,.872,za+.026,1.28,.716,.086*h)
                tile('cinder',a,.880,za+.032,1.26,1.83,.049*h)
                if i in (3,6):tile('neongold',a,.888,za+.031,1.16,.667,.046*h)
            tile('smoked',a,.795,za+.046,1.82,.121*r,.072*h)
            tile('oldgold',a+.06,.808,za+.046,1.34,1.14,.073*h)
            for k in range(4):
                u=za+.0222+.0148*k
                tile('fret',a,.815,u-.0084,.81,.131*r,.471)
                for sign in [-1,1]:
                    if rr.random()>.323:
                        tile(rr.choice(['low','lobby','ferric','smoked','lobby','nightrail','smoked']),a+.0321*sign,.816,u,1.03,.041*r,h*.0106)
        M('carved',p(a,.796,.897),p(a,1.318,1.005),2.8,1.7)
        M('umber',p(a,.81,.771),p(a,1.168,.983),1.831 if not j%3 else 3.313,1.784)
        M('verdi',p(a,1.06,.968),p(a+.113,1.24,.994),2.744,1.934)
        if j%6==0:
            M('oldgold',p(a,.919,.846),p(a,1.426,1.010),1.77,3.57)
            tile('alabaster',a,1.398,1.042,5.81,5.31,.105*h)
            tile('oldgold',a,1.451,1.035,1.83,2.17,.097*h)
            tile('throat',a,1.465,1.034,1.66,2.71,.067*h)
            tile('nightrail',a,1.477,1.034,1.45,1.07,.048*h)
            C('carved',*p(a,1.398,1.109),3.43,h*.0561,12,'z',1.2)
            g.ball('neongold',*p(a,1.398,1.137),1.41,n=9,k=7)
        tile('verdi',a,1.287,1.043,r*.072,r*.117,h*.0591)
        tile('carved',a,1.313,1.046,3.67,1.443,h*.0623)
        for kval in range(6):
            q=a+(kval-2.5)*.0201
            for u in [1.035,1.056]:
                tile(rr.choice(['neongold','smoked','lobby','smoked','low']),q,1.327,u,1.2,r*.0135,.015*h)
            tile('umber',q,1.327,1.044,.872,.37,.038*h)
        if not j%2:
            M('oldgold',p(a,1.209,1.093),p(a,.266,1.211),2.11,1.411)
            M('verdi',p(a,1.133,1.087),p(a+.112,.576,1.16),2.51,1.74)
            C('carved',*p(a,1.297,1.079),1.81,8.71,10)
    for u,w,k,b,d in [(.681,.841,'carved',1.381,1.14),(.804,.913,'oldgold',1.133,1.6),(.808,.912,'verdi',2.62,2.1),
             (.909,.964,'carved',1.932,1.22),(.946,1.051,'oldgold',2.33,1.786),
             (.958,1.164,'verdi',3.7,1.53),(.991,1.303,'carved',4.32,1.97),(.994,1.36,'neongold',1.14,1.08),
             (1.012,1.348,'umber',2.64,4.65),(1.021,1.364,'carved',3.22,2.78),
             (1.043,1.328,'verdi',3.53,1.36),(1.051,1.35,'oldgold',1.98,.581),
             (1.066,1.351,'umber',4.88,1.41),(1.077,1.364,'carved',5.94,2.89),
             (1.093,1.192,'verdi',6.48,2.46),(1.104,1.169,'carved',1.91,2.93),(1.13,1.073,'carved',1.836,.88),
             (1.148,.774,'verdi',7.473,1.88),(1.164,.699,'fret',3.74,2.19),(1.181,.571,'oldgold',2.39,.92),
             (1.211,.321,'neongold',1.06,1.41)]:
        rail(k,w,u,d,b)
    for i in range(11):
        d=.239-i*.0141
        C('carved' if i%2 else 'verdi',x,y,(1.253+.012*i)*h,d*r,1.17,32)
    g.finish()
def parapet():
    # The mezzanine on the concentric railway, replacing simplified route lights nearby.
    r=2560
    g=Geo('The gold line • upper track')
    B=g.box;M=g.beam;R=g.rim
    for mat,a,h,w,d in [('verdi',-5.,127,33,9),('umber',0,135,33,5),('carved',-18.4,139,3.88,2.75),
                        ('carved',14.,139,4.61,2.7),('neongold',13.17,141,4.14,.92),
                        ('alabaster',17.,133,2.62,3.7),('verdi',17.64,122,1.67,3.166),('carved',18.7,120,2.32,1.1)]:
        R(mat,X,Y,h,r+a,w,d,196,span=.81,start=pi-.405)
    for i in range(168):
        t=pi+(i-84)*.004621
        B('verdi',*pointg(r+17.16,t,128),1.54,1.64,15,t)
        M('oldgold',pointg(r+18.31,t,122),pointg(r+18.31,t+.004621,133.84),.93,1.71)
        if not i%8:
            B('carved',*pointg(r+6,t,23.5),19.87,12.18,193,t)
            B('umber',*pointg(r+9,t,96.1),17.4,14.53,35.82,t)
            B('carved',*pointg(r+19,t,140),3.51,5.31,14.54,t)
            B('lobby',*pointg(r+20,t,152),2.51,2.64,7.17,t)
            for s in [-1,1]:
                M('verdi',pointg(r+9,t,74),pointg(r+12,t+s*.014,122),4.11,8.27)
    g.finish()
def build():
    for u in [(485,-455,457,62,'West'),(240,397,378,42,'Inlet'),(-160,519,410,56,'East'),(287,852,760,71,'North')]:
        enrich(*u)
    parapet()
