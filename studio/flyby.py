"""Transfer No.17, exact mesh of the passenger service used in the first-person tour."""
from metal import *
from atmosphere import vapor,bounce,heavens,set_micro
import viaduct
import terminus,firmament,capital,basilica
def ferry():
    root=bpy.data.objects.new('The evening transfer',None);bpy.context.collection.objects.link(root)
    with (here/'tender.bin').open('rb')as fp:
        for k,part in enumerate(['Enamel','Machine parts','Windows','Beacons']):
            n,m=map(int,np.fromfile(fp,'<u4',2))
            positions=np.fromfile(fp,'<f4',n*3).reshape(n,3)[:,[0,2,1]].copy()
            positions[:,1]*=-1
            paint=np.fromfile(fp,'<f4',n*3).reshape(n,3)
            faces=np.fromfile(fp,'<u4',m).reshape(-1,3)
            me=bpy.data.meshes.new(part);me.from_pydata(positions.tolist(),[],faces.tolist())
            v=me.color_attributes.new(name='pigment',type='FLOAT_COLOR',domain='POINT')
            v.data.foreach_set('color',np.column_stack((paint,np.ones(n,dtype=np.float32))).flatten())
            sh=surface(part,0x888888,[.389,.419,.287,.132][k],[.31,.67,.04,0][k])
            tr=sh.node_tree;b=tr.nodes.get('Principled BSDF')
            color_node=node(tr,'VertexColor',-368,251,layer_name='pigment')
            link(tr,color_node,b,'Color','Base Color')
            if k in [2,3]:
                link(tr,color_node,b,'Color','Emission Color')
                b.inputs['Emission Strength'].default_value=6.7 if k==2 else 9.1
                if k==3:b.inputs['Emission Strength'].driver_add('default_value').driver.expression='1.7 + 24*max(0,cos((frame-203)*.137))**22'
                sh.cycles.emission_sampling='NONE'
            else:
                # Porcelain, dust and metallic primary trusses share paint with the live ship.
                tc=node(tr,'TexCoord');s=node(tr,'TexNoise')
                link(tr,tc,s,'Object');s.inputs['Scale'].default_value=6.17
                bump=node(tr,'Bump');link(tr,s,bump,0,'Height')
                bump.inputs['Distance'].default_value=.011;bump.inputs['Strength'].default_value=.23
                link(tr,bump,b,0,'Normal')
                b.inputs['Coat Weight'].default_value=.261;b.inputs['Coat Roughness'].default_value=.317
            me.materials.append(sh);me.update()
            obj=bpy.data.objects.new(part,me);bpy.context.collection.objects.link(obj)
            obj.parent=root
        assert fp.read()==b''
    root.rotation_euler=(.035,-.076,-pi/2)
    for idx,formula in enumerate(['416','58-3.483*(frame-201)','232 + .2612*(frame-201)']):
        root.driver_add('location',idx).driver.expression=formula
    for i in [-1,1]:
        glow=point((-45,8.72*i,1.5),1966,0x81cdff,2.51)
        glow.parent=root
    return root
def background(a,air):
    set_micro(a);heavens(a,.916,1.314,.84)
    bounce((-.46,-.31,.813),0x91c7fa,2.57,.528)
    terminus.lower(False,True)
    bpy.context.scene.cycles.volume_max_steps=111
    air((1401,125,830),(5498,5732,2177),a.density,0xcbdff4,.217)
    for k,(x,y,z,w,d,h) in enumerate([(885,864,243,931,1537,424),(1257,-729,315,1438,1135,593),(-156,735,175,633,914,417),(1260,251,11,1051,1769,194),(1918,429,539,1181,943,186),(-411,-718,221,1551,1612,431)]):
        vapor((x,y,z),(w,d,h),.0025,495+k,1.476,.00678,ambient=.237,edge_depth=1)
def build(a,air):
    background(a,air);viaduct.cable();viaduct.undercroft();ferry()
    bpy.context.scene.render.motion_blur_shutter=.158
    area('Hangar glow',(531,136,332),(416,75,237),133871.,0xffd698,139,207)
    area('Skylight',(462,-13,303),(417,31,237),87851.,0xb0d6ff,157,72)
cams={
'01':(56,81,52,521,71,311,31),
'02':(112,37,95,541,51,331,27),
'03':(166,-11,34,462,49,325,24),
'04':(217,42,96,500,48,274,28),
'05':(103,-96,197,760,216,428,29),
'06':(205,181,317,633,-78,254,24),
'07':(64,118,472,668,-71,108,34),
'08':(240,279,161,449,72,273,29),
'09':(29,76,17,816,-36,548,24),
'10':(697,213,234,53,27,407,26),
'11':(791,-89,453,125,151,204,29),
'12':(677,-74,152,129,181,387,23)}
