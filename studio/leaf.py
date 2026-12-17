"""Illustrated frontispiece with an animated folded-paper bookmark."""
from metal import *
def starbook():
    g=Geo('A celestial atlas • 17');T=g.tube;B=g.box
    y=-9.221;z=.8449
    H=.242
    # Non-planar facing pages, with deckled stack and a lifted gutter.
    surface('vellum',0xe3c596,.693,0,'~',(545,403,411),.00066,.182)
    surface('etch',0x483125,.57)
    surface('indigo',0x13354a,.392,0,'~',217,.00028,.103)
    rng=random.Random(247)
    def q(x,v,h=.0):
        u=abs(x)/.362
        return x,y+v,z+.0357+.02384*sin(pi*u**.57)+.0038*u+h
    for s in [-1,1]:
        B('book',s*.185,y,z+.006,.372,.498,.012)
        B('parchment',s*.1815,y,z+.025,.359,.483,.026)
        for i in range(44):
            a=.362*s*i/44;b=.362*s*(i+1)/44
            g.sheet('vellum',[q(a,-H),q(b,-H),q(b,H),q(a,H)])
            for d in [-1,1]:
                v=H*d
                g.sheet('parchment',[q(a,v),q(b,v),(b,y+v,z+.0374),(a,y+v,z+.0374)])
                for k in [1,2,3,4,5,6,7,8]:
                    def e(x):
                        xx,yy,hh=q(x,v)
                        return xx,yy+.00012*d,z+.013+(hh-z-.013)*k/9
                    T('dusty',e(a),e(b),.000111,4)
        for d in [-1,1]:
            for k in range(14):B('dusty',.362*s,y-.0002,z+.01541+k*.001694,.00052,.48,.000214)
        for d,r in [(.226,.000611),(.222,.000233),(.216,.000491)]:
            for i in range(36):
                for w in [-1,1]:
                    a=s*(.019+.325*i/36);b=a+s*.325/36
                    T('etch',q(a,w*d,.00093),q(b,w*d,.00093),r,5)
            for x in [.019,.344]:
                T('etch',q(x*s,-d,.00083),q(x*s,d,.00083),r,5)
        def p(t,r,h):return q(s*.181+r*cos(t),.0175+r*sin(t),h)
        for r,w,m in [(.149,.000814,'etch'),(.145,.000567,'etch'),(.129,.001342,'brass'),(.118,.000641,'etch'),(.087,.000372,'oldgold'),(.059,.000291,'oldgold'),(.027,.000413,'dusty')]:
            for i in range(124):
                a=tau*i/124;t=tau*(i+1)/124
                T(m,p(a,r,.00113),p(t,r,.00113),w,5)
                if r==.129:T('etch',p(a,.135,.00116),p(a,.145 if i%5==0 else .141,.00116),.000461,4)
        # Strips end at the circle itself to avoid a visible staircase around the engraved border.
        for i in range(144):
            t=pi*i/144;f=pi*(i+1)/144
            u=s*.181+.125*cos(t);v=s*.181+.125*cos(f)
            j=.125*sin(t);k=.125*sin(f)
            g.sheet('indigo',[q(u,.0175-j,.00073),q(u,.0175+j,.00073),q(v,.0175+k,.00073),q(v,.0175-k,.00073)])
            T('brass',p(t*2,.125,.00106),p(f*2,.125,.00106),.000596,5)
        for i in range(16):
            a=tau*i/16
            for direction in (1,-1):
                g.sheet('ivory' if i%4==0 else 'brass',[p(a,.107,.00137),p(a+direction*.029,.114,.00137),p(a,.122,.00137)])
        # Lines follow the curvature of the sheet even at a grazing angle.
        for j in range(12):
            a=j*pi/6
            for r in range(18):
                T('dusty',p(a,r*.00683,.00116),p(a,(r+1)*.00683,.00116),.000197,4)
        for j in range(162):
            a=rng.uniform(0,tau);r=sqrt(rng.random())*.122
            g.ball('ivory',*p(a,r,.00116),rng.uniform(.00036,.00166),n=6,k=4)
        for j in range(7):
            x0=rng.uniform(.107,.252)*s;y0=rng.uniform(-.049,.086)
            for i in range(4):
                v=q(x0,y0,.00143)
                g.ball('gold',*v,.001961,n=8,k=5)
                x0=max(.102,min(.262,x0*s+rng.uniform(-.023,.022)))*s
                y0=max(-.061,min(.102,y0+rng.uniform(-.013,.032)))
                T('brass',v,q(x0,y0,.00151),.000474,6)
        # Individual set letters lie at the height of the sheet beneath each glyph.
        def title(t,d,size):
            w=.798*size
            for i,c in enumerate(t):
                if c==' ':continue
                x=.181*s+(i-(len(t)-1)/2)*w
                dy=q(x+.001,0)[2]-q(x-.001,0)[2]
                text(c,'etch',q(x,d,.00128),size,(0,-atan2(dy,.002),0),'GARA.TTF',depth=.000038)
        title('THE ESTUARY' if s<0 else 'MERIDIAN',.191,.0226)
        title('VOLUME XVII' if s<0 else 'STELLAR ATLAS',-.159,.0126)
        def imprint(v,line,em=.012,face='GARA.TTF',w=.283):
            # Bend each outline onto the page surface, using a micron-scale raised ink layer.
            ob=text(line,'etch',(0,0,0),em,(0,0,0),face,depth=.000015)
            ob.data.resolution_u=4
            deps=bpy.context.evaluated_depsgraph_get()
            m=bpy.data.meshes.new_from_object(ob.evaluated_get(deps))
            obj=bpy.data.objects.new('Letterpress • '+line,m)
            bpy.context.collection.objects.link(obj)
            bpy.data.objects.remove(ob,do_unlink=True)
            if not m.materials:m.materials.append(mats['etch'])
            # Each inscription stays clear of the binding and edge tooling.
            scale=min(1.,w/max(.001,max(u.co.x for u in m.vertices)-min(u.co.x for u in m.vertices)))
            for point in m.vertices:
                x0,y0,z0=point.co
                point.co=q(.181*s+x0*scale,v+scale*y0,.00068+z0)
            m.update()
        caption=('At dawn the western lock admits the sea.','At dusk it gives the constellations back.') if s<0 else ('Fold this leaf along the meridian.','The bird will find its way to the harbour.')
        for j,line in enumerate(caption):
            imprint(-.18-.015*j,line,.0138,'GARA.TTF')
        for direction in (-1,1):
            for i in range(11):
                r=direction
                a=.181*s+r*(.079+.0057*i)
                T('oldgold',q(a,-.158,.00082),q(a+r*.0057,-.158,.00082),.000424,4)
            g.box('brass',*q(.181*s+direction*.074,-.158,.00089),.00341,.00341,.0003,pi/4)
        for k in range(4):
            x=s*(.319 if k%2 else .044)
            v=.19 if k<2 else -.153
            for j in range(8):
                t=j*tau/8;w=.006 if j%2 else .011
                T('etch',q(x,v,.000792),q(x+w*cos(t),v+w*sin(t),.00079),.000332,4)
    g.finish()
    g=Geo('A fountain pen and folding glasses');T=g.tube
    def pos(i):return (-.461-.217*i,y+i-.047,z+.0162)
    T('jade',pos(-.105),pos(.039),.0092,20,.0076)
    T('black',pos(.034),pos(.068),.0076,19,.0068)
    for t in [-.104,-.101,-.063,.036,.065]:T('gold',pos(t-.00117),pos(t+.00117),.00974,20)
    T('gold',pos(.066),pos(.087),.0068,9,.00039)
    for d in [-1,1]:
        X=.44+.019*d;Y=y-.054+.046*d;Z=z+.028
        g.tor('gold',X,Y,Z,.038,.00151,49,8)
        g.cyl('saltglass' if 'saltglass' in mats else 'pane',X,Y,Z,.0376,.0016,36)
        T('brass',(X+.016*d,Y+.034*d,Z),(.59+.017*d,Y+.026*d,z+.0126),.001766,7)
    T('gold',(.433,y-.066,z+.028),(.449,y-.039,z+.028),.001667,7)
    g.finish()
    area('A slice of sun',(-.586,y+.81,1.532),(0,y,.882),12.8,0xffc574,.493,.627)
    area('Reflector',(.691,y-.83,1.611),(0,y,.82),4.5,0x93cafe,.742)
def bookmark():
    from atlas import crane
    def fig(t):
        g=Geo('Flyleaf • folded paper')
        crane(g,t,'parchment')
        for s in [-1,1]:
            p=(-.024,.038*s,-.114)
            g.sheet('wings',[(.104,0,0),p,(-.147,0,-.006)])
            g.sheet('paper',[(.104,0,0),(.011,.076*s,0),p])
            g.sheet('paper',[p,(.011,.076*s,0),(-.147,0,-.006)])
        return g
    ob=fig(-.321).finish()
    ob.shape_key_add(name='Set')
    for j,a in enumerate([.437,1.213]):
        u=fig(a);k=ob.shape_key_add(name='Lift '+str(j))
        k.data.foreach_set('co',np.array(u.v,dtype='float32').ravel())
        for i in range(147,279):
            t=(i-182.0)/24
            v=lerp(.91+.021*sin(7*t),.519+.48*cos(14.041*t),curve((t+.21)/.36))
            k.value=1-abs(2*v-1) if j==0 else max(0,2*v-1)
            k.keyframe_insert(data_path='value',frame=i)
    for i in range(147,279):
        t=max(0,(i-182.0)/24)
        v=curve(t/.43)
        dy=1.221*t*v
        ob.location=(-.081+.147*(1-cos(3.413*t)),-9.209+dy,.94434+v*.983*t+.011*v*cos(14.041*t))
        ob.rotation_euler=((1-v)*.0617+v*.167*sin(t*2.341),-.081-v*.351,1.473+.319*v*sin(5*t))
        ob.scale=(.338,)*3
        ob.keyframe_insert(data_path='location',frame=i);ob.keyframe_insert(data_path='rotation_euler',frame=i)
    return ob
