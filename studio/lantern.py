"""Service deck on the observatory. The transition from city blocks to a metre-scale rail."""
from metal import *
from basilica import polar,array,X,Y
def lanterns():
    g=Geo('Gilded beacon • gallery and flame cage')
    B,T,C,M=g.box,g.tube,g.cyl,g.beam
    # Wrap the original pier in a balcony. A light drum shines through a perforated cap.
    for z,r,h,m in [(385,12.6,2,'nacre'),(388,12.91,1,'fret'),(403,12.21,1,'aurum'),(405,12.77,.7,'way'),(410,12.13,2.8,'fret'),(411.5,13.65,.56,'or'),(414.46,13.31,.351,'or'),(416,12.68,.68,'span'),(417,11.4,1.1,'aurum'),(423.3,8.91,1.01,'fret'),(428.41,7.92,.81,'aqua'),(429.11,7.89,.38,'or'),(434.23,5.62,.51,'span'),(439.32,4.46,1.07,'fret'),(441.5,4.98,.53,'or'),(443.8,3.162,3.12,'way'),(445.97,3.43,.73,'lobby'),(446.79,3.839,.82,'aurum'),(448,3.61,1.43,'aqua'),(451.79,3.18,1.08,'span'),(453.39,3.98,.877,'aurum'),(454.86,3.24,1.61,'or'),(456,2.09,1.827,'fret')]:
        if z==414.46:g.rim(m,710,0,z,r,.53,h,48)
        else:C(m,710,0,z,r,h,36)
    def at(t,r,z):return (710+r*cos(t),r*sin(t),z)
    for j in range(24):
        t=tau*j/24
        T('or',at(t,13.3,411.54),at(t,13.3,414.75),.128,6)
        if j%2==0:
            T('span',at(t,10.832,417.67),at(t,2.906,441),.513,6)
            T('or',at(t,11.248,417.67),at(t,3.39,441),.189,6)
            T('fret',at(t,4.291,441.91),at(t,3.137,447.38),.243,6)
            T('span',at(t,2.2,456.17),at(t,1.78,462.19),.122,6)
            B('aurum',*at(t,11.98,394.75),1.53,1.26,17.82,t)
            B('lobby',*at(t+.13,11.84,398.42),.32,2.82,5.13,t)
            B('nave2',*at(t+.311,11.94,396.283),.52,1.933,9.07,t)
            g.ball('way',*at(t,13.29,414.89),.296,n=6,k=4)
    C('aurum',710,0,462.22,2.16,.85,24)
    C('aqua',710,0,464.23,2.03,3.46,20,r2=.423)
    C('fret',710,0,467.83,.323,6.931,12,r2=.137)
    # Deck, guardrails, edge lighting and the bridge between adjacent lanterns
    for m,r,z,w,h in [('span',681,383,9,2.4),('fret',683,385,8,1.7),('or',685,386.16,3,.49),('aurum',686.4,388.41,.27,.27),('way',686.42,388.15,.13,.231),('span',684,381,7,3.13),('aqua',688,382,1.33,3)]:
        g.rim(m,0,0,z,r,w,h,16,span=tau/80)
    for i in range(20):
        t=tau*(i+.5)/1600
        B('fret',*polar(686.42,t,387.255),.248,.313,2.61,t)
        if i%5==0:
            M('or',polar(683,t,376.21),polar(688.38,t,384.42),.8,.79)
            C('way',*polar(686.41,t,389.45),.33,1.57,8)
    for s in [-1.,1.]:
        for j in range(6):
            x=689+2*j
            B('aqua',x,3.352*s,383.241,1.965,.593,3.462)
            B('aurum',x,3.352*s,385.196,2.01,.631,.28)
    B('span',694.4,0,381.33,24,7,1.329)
    array([g.finish()],80)
    # Service ribs on the lower hemisphere.
    g=Geo('Conservatory louvres')
    M=g.beam
    for j in range(15):
        a=tau*(j+1)/640
        if j in (3,7,11):
            for q in range(13):
                u=.05+.021*q;v=u+.0211
                def at(v,b,d):
                    r=624+d
                    return (r*cos(v)*cos(a+b),r*cos(v)*sin(a+b),394+r*sin(v))
                M('fret',at(u,0,.7),at(v,0,.7),.62,.84)
                M('or',at(u,0,1.53),at(v,0,1.53),.35,.297)
                if q%3==1:
                    M('aurum',at(u,-.0041,.42),at(u,.0041,.42),1.37,1.01)
                    g.ball('or',*at(u,0,1.72),.78,n=8,k=5)
    array([g.finish()],40)
