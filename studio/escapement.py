"""A thinner, independent scale of detail on the west lock, in metres."""
from metal import *
from basilica import X,Y
from locks import A
def fittings():
    rng=random.Random(85144)
    g=Geo('West lock • service galleries, counterweights and crow steps')
    B=g.box; C=g.cyl; M=g.beam
    for s in [1,-1]:
        # Thin cantilevered walkways with illuminated service rooms inset beneath them.
        for j in range(7):
            yp=s*(223+22*j)
            xc=A-139+(j-4)**2*1.398
            for i in range(7):
                z=1998+(i*31)+(11 if j<4 else -19)
                B('umber',xc,yp,z,89,22.2,6)
                B('carved',xc-46,yp,z+.7,3.57,23.2,2.3)
                B('verdi',xc-46,yp,z-1.6,1.77,22.11,1.39)
                B('smoked',xc-24,yp,z+7,28,21.12,7.401)
                for k in range(7):
                    yu=yp+(k-3)*3.02
                    B('brun',xc-39,yu,z+6.96,.91,1.22,8.18)
                    B(rng.choice(['bluewire','smoked','alabaster','neongold','cinder']),xc-38,yu+1.41,z+6.42,.63,1.641,4.275)
                    B('umber',xc-46,yu,z+3,.31,.3,3)
                B('carved',xc-46,yp,z+4.45,.48,22.26,.41)
                M('ferric',(xc-46,yp,z),(xc-27,yp,z-15),1.77,2.24)
                if j in (4,6):
                    M('carved',(xc-47,yp,z),(xc-50,yp+s*18,z+31),1.21,1.11)
                    B('nightrail',xc-47,yp,z,1.98,19.87,.17)
            for side in (-1,1):
                zz=2215+rng.uniform(8,34)
                xx=xc-23+side*57
                C('umber',xx,yp,zz+39,4.71,98.2,12,'z',3.42)
                C('oldgold',xx,yp,zz+77,4.97,8.25,12)
                C('throat',xx,yp,zz+99,2.62,24.58,12,'z',.781)
                C('brake',xx,yp,zz+111.3,1.221,3.711,10)
        # Crown. Paired look-out turrets with a round open colonnade.
        for j in range(3):
            x=A-102+69*(j==2);y=s*[273,106,329][j];r=[24.1,12.2,17.4][j];h=[2345,2337,2321][j]
            C('umber',x,y,h-55,r*.84,127,24)
            for w,d,z,m in [(.97,7,-16,'cinder'),(1.02,2,-11,'oldgold'),(1.,2,-9,'verdi'),(.776,14,0,'throat'),(.86,14,.26,'smoked'),(.945,.84,9,'neongold'),(1.061,2,10,'carved'),(.991,.97,12,'carved')]:
                C(m,x,y,h+z,r*w,d,32)
            for k in range(24):
                t=tau*k/24
                B('carved',x+r*.92*cos(t),y+r*.92*sin(t),h,2,1.19,19,t)
                if rng.random()>.4:B('neongold',x+r*.864*cos(t+.099),y+r*.864*sin(t+.099),h,.35,r*.147,4.4,t)
            C('verdi',x,y,h+12+r,r*.908,r*2.1,24,'z',r*.093)
            C('aurum',x,y,h+14+r*2,r*.148,6,20)
            C('throat',x,y,h+25+r*2,.92,26,12,'z',.57)
            g.ball('brake',x,y,h+38+r*2,1.2,n=9,k=6)
        for i in range(148):
            z=941+i*7.497;y=s*(256+rng.choice([8,18,51,65,98]))
            x=A-75-(y*s-256)*.08
            B('umber',x,y,z,73,8.73,2.48)
            B('carved',x-38,y,z,4.41,7.61,2.43)
            if i%5==1:B('neongold',x-41,y,z,2.2,4.6,1.63)
        for k in range(5):
            y=(264+k*23)*s
            for xx in (-19,9):
                C('verdi' if k%3 else 'carved',A-107+xx,y,1483,2.067,1127,10)
            for z in range(954,2036,38):
                B('carved',A-116,y,z,26,6.88,1.932)
                B('nightrail',A-131,y,z,2.59,3.94,.716)
    ob=g.finish();ob.location=(X,Y,0);ob.rotation_euler.z=pi
