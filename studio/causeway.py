"""The vaulted Gold Line junction. 17 bays to each side of the apex. Units in metres."""
from metal import *
def passage():
    from fretwork import parure
    parure()
    x=float(os.environ.get('ARCADE_X',-592.))
    y=float(os.environ.get('ARCADE_Y',-189.))
    z=139.
    r=257.
    g=Geo("South arcade • vaulted crossing")
    B=g.box;M=g.beam;R=g.rim;T=g.tor;C=g.cyl
    rr=random.Random(912)
    # The twin ribs and a walking gallery, placed on the outside of the first rib.
    for i in range(2):
        x0=x+97*i
        def pos(t,u,h=0):
            return (x0+u,y+(r+h)*cos(t),z+(r+h)*sin(t))
        def slot(m,u,h,w,d):
            R(m,x0+u,y,z,r+h,w,d,170,'x',pi)
        for data in [('cinder',0,3,9,14),('carved',0,-1.1,3,18),('verdi',0,11,4,18),('carved',0,14.8,4.2,22.5),
                     ('cinder',0,42,8,17),('carved',0,37,2.91,20),('smoked',0,63,24,18),
                     ('carved',0,75,3.3,22),('verdi',0,83,10.8,18),('carved',0,94,8.5,26.5),
                     ('umber',0,96,2.06,32),('throat',0,25,18,2.32)]:
            slot(*data)
        for u,v in [(-8.,-1.),(8.,1.)]:
            for m,d,w,h in [('oldgold',4.7,1.74,4.8),('neongold',3.3,1.23,5.5),('carved',3.6,1.94,1.62),
                            ('nightrail',10,.55,3.12),('oldgold',10.62,1.22,2.81),('verdi',22,2.13,3.37),
                            ('carved',45.,3.77,5.12),('neongold',50,.83,3.11),('carved',71.1,1.52,5.17),
                            ('umber',81.,2.57,2.32),('oldgold',88.,2.77,7.61),('neongold',89.24,.76,8.14)]:
                slot(m,u+v*h,d,w,2.41)
            for h,d in [(-1.87,2.17),(12,3.35),(18.198,5.92),(37.76,4.62),(49.13,3.17),(92.33,7.092)]:
                T('aurum',x0+u+v*d,y,z,r+h,.764,152,8,'x',pi)
        for k in range(102):
            d=pi/102;t=k*d;m=t+d*.5
            for u,v in [(-12.4,-1.),(12.4,1.)]:
                B('umber',*pos(m,u,60),4,24.3,2,0,0,m)
                B('carved',*pos(m,u+v*2.5,60),1.6,23,.454,0,0,m)
                for j in range(3):
                    a=t+(j+.5)*d/3
                    B('fret' if j==1 else 'verdi',*pos(a,u+v,62),1.31,12,.55,0,0,a)
                    B(rr.choice(['lobby','neongold','smoked','smoked','cinder','nightrail']),*pos(a,u-v*2.97,62.11),1.21,rr.uniform(6.2,13.11),2.95,0,0,a)
                for a,b in [(t,t+d),(t+d,t)]:
                    M('carved',pos(a,u,16),pos(b,u,36),1.032,2.011,(1,0,0))
                if k%3==0:
                    B('carved',*pos(t,u+v,46),6.,86.5,3.52,0,0,t)
                    B('verdi',*pos(t,u+v*4,45.7),2.02,83.3,2.177,0,0,t)
                    C('carved',*pos(t,u+v*6.2,44),5.31,3,24,'x')
                    C('throat',*pos(t,u+v*7.12,44),4.22,3.5,24,'x')
                    C('neongold',*pos(t,u+v*9.07,44),2.22,1.04,16,'x')
                    M('carved',pos(t,u+v*3.68,31),pos(t-d,u,54),1.37,2.323,(1,0,0))
                else:
                    C('oldgold',*pos(m,u+v*5.2,42.87),1.16,2.5,12,'x')
            B('verdi',*pos(t,0,-.98),21.27,3.,.938,0,0,t)
            for u in (-4.,4.):B('neongold',*pos(m,u,-1.87),1.42,1.77,5.841,0,0,m)
            if i==0:
                M('carved',pos(t,6,6),pos(t,91,6),2.03,3.348)
                M('verdi',pos(t,6,35),pos(t,91,35),2.8,4.25)
                M('oldgold',pos(t,8,2.94),pos(t,89,2.94),.741,.783)
                if k%3==0:
                    M('carved',pos(t,14,48),pos(t,84,48),7.21,7.431)
                    M('carved',pos(t,14,5),pos(t+d*3,84,5),1.71,2.6)
                    M('carved',pos(t,84,5),pos(t+d*3,14,5),1.71,2.6)
                    M('neongold',pos(t,17,6.21),pos(t,80,6.21),1.87,1.63)
        for sign in (-1,1):
            y1=y+sign*(r+45)
            B('cinder',x0,y1,(z-80)*.5,32,95,z+80)
            for k in range(11):
                b=y1+(k-5)*8.33
                B('carved',x0,b,36,39,2.832,209)
                B('verdi',x0,b,36,41,1.831,211)
                for j in range(17):
                    B(rr.choice(['neongold','verdi','smoked','lobby']),x0-16.27,b+4.12,1+7.93*j,1.21,4.44,5.63)
            for u,d,m in [(-8.,5.6,'umber'),(0.,4,'verdi'),(3.,2.1,'carved'),(5.2,.63,'neongold'),(9.,5.4,'cinder')]:
                B(m,x0,y1,z+u,43.92,105.8,d)
            for u in (-23.,23.):
                for m,v,w in [('verdi',0,6.71),('carved',6,2.52),('nightrail',8.63,.94)]:
                    B(m,x0,y1+sign*(u+v),63,47,w,155)
    g.finish()
def avenue():
    # Lamps, suspended tram mezzanine and outstretched pylons under the vault.
    g=Geo('Below the crossing • dispatch gallery')
    B=g.box;C=g.cyl;M=g.beam
    for s in [-1,1]:
        for i in range(6):
            x=-489+i*131
            y=-193+188*s
            h=127+16*cos(.72*i)
            C('umber',x,y,(h-120)*.5,16.68,h+120,20)
            for j in range(12):
                a=tau*j/12
                B('carved',x+17.*cos(a),y+17.*sin(a),59,3.67,3.4,128,a)
            for m,r,k,d,r2 in [('carved',19,0,12,23),('smoked',21,15,19,21),('oldgold',23,25,4,21),('neongold',21,27.5,1.86,21),('verdi',20,36,16,8),('carved',8,47,6,6),('nightrail',6,51,1,6),('umber',6,59,14,1)]:
                C(m,x,y,h+k,r,d,32,'z',r2)
            for j in range(20):
                a=tau*j/20
                B('carved',x+21.3*cos(a),y+21.3*sin(a),h+14,1.4,1.7,19.2,a)
                B('lobby',x+21.*cos(a+.109),y+21.*sin(a+.109),h+13.68,1.11,3,10,a)
            if i<5:
                B('fret',x+65,y,94,132,14.1,7)
                B('neongold',x+65,y,96.8,132,14.77,.552)
                for j in range(12):
                    M('verdi',(x+10.91*j,y,91),(x+10.91*(j+1),y,100),1.39,11.57)
    g.finish()
