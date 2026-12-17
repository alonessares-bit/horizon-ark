"""A shelf of light, with the outer islands disappearing into atmospheric perspective."""
from metal import *
from atmosphere import vapor
def layer(loc=(28500,0,3700),size=(129000,143000,12830),density=.000087,ambient=.419,peak=2540):
    m=surface('Twilight • vertical profile',0x112233)
    t=m.node_tree;t.nodes.remove(t.nodes.get('Principled BSDF'))
    g=node(t,'NewGeometry')
    def op(code,a,b=0):
        n=node(t,'Math',operation=code)
        for j,x in enumerate([a,b]):
            if type(x) is tuple:link(t,x[0],n,x[1],j)
            elif hasattr(x,'outputs'):link(t,x,n,0,j)
            else:n.inputs[j].default_value=x
        return n
    S=node(t,'SeparateXYZ');link(t,g,S,'Position')
    src=node(t,'VectorMath',operation='MULTIPLY');link(t,g,src,'Position');src.inputs[1].default_value=(1,1,0)
    l=node(t,'VectorMath',operation='LENGTH');link(t,src,l)
    # Clear air within the cut; denser at sea level far outside the city walls.
    dist=op('MAXIMUM',op('SUBTRACT',(l,'Value'),12230),0)
    gate=op('MINIMUM',op('MULTIPLY',dist,.000091),1)
    dz=op('ABSOLUTE',op('SUBTRACT',(S,'Z'),peak))
    q=op('EXPONENT',op('MULTIPLY',dz,-.00063))
    a=op('MULTIPLY',op('MULTIPLY',op('ADD',gate,.013),q),density)
    fade=op('MINIMUM',op('MAXIMUM',op('MULTIPLY',op('SUBTRACT',7571,dz),.00041),0),1)
    a=op('MULTIPLY',a,fade)
    bs=node(t,'VolumeScatter');bs.inputs['Color'].default_value=rgba(0xa7c3dc);bs.inputs['Anisotropy'].default_value=.092
    link(t,a,bs,0,'Density')
    amb=node(t,'Emission')
    amb.inputs['Color'].default_value=rgba(0xc1dfef)
    link(t,op('MULTIPLY',a,ambient),amb,0,'Strength')
    comb=node(t,'AddShader');link(t,amb,comb);link(t,bs,comb,0,1)
    link(t,comb,t.nodes.get('Material Output'),0,'Volume')
    m.cycles.volume_step_rate=2.1
    g=Geo('Tide line');g.box(m.name,0,0,0,*size)
    ob=g.finish();ob.location=loc;ob.display_type='WIRE'
def shelf():
    for k,(x,y,z,w,d,h) in enumerate([
        (22160,-15580,2711,22634,15078,3421),(20234,-436,3091,14781,18462,3141),(23312,11578,3249,21118,18372,3748),
        (19440,25754,3012,21371,21169,3210),(6978,21141,2546,17111,16048,2849),(8112,-24317,3019,18371,18175,3014),
        (35279,6954,3488,19176,54991,2686),(33231,-21176,3247,23640,24074,2699),
        (-5036,11641,2742,13107,8954,2328),(-5571,-12781,2611,11286,11012,2723),
    ]):
        vapor((x,y,z),(w,d,h),.00244,715+k,2.17,.00146,ambient=.164,tint=0xaec3dc)
def sunset():
    # Foreground: a sill of cloud just grazing the shoulders of the meridian.
    for j,(x,y,z,w,d,h,seed) in enumerate([
        (-6150,-892,2923,4923,5641,1521,92),
        (-7352,-2634,2232,4283,4312,1318,420),
        (-5867,-6876,2613,4572,4868,1537,5),
        (-5118,-8035,2491,6284,4325,1854,67),
        (-1976,2379,1303,3781,3011,958,3),
        (1181,7227,1943,5796,6849,1226,481),
        (7139,-5056,787,4229,4633,1033,732),
        (10274,2258,2686,3973,5824,851,81)]):
        vapor((x,y,z),(w,d,h),.00947,seed,1.031,.00258,label='Selvedge',ambient=.29,tint=0x95bce3,edge_depth=1)
