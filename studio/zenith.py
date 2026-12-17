"""Over the water lift. The lower city has twelve of these stations."""
from metal import *
import terminus,basilica,firmament,locks
from atmosphere import set_micro,heavens,bounce,vapor
from basilica import X,Y
def build(a,air):
    set_micro(a);heavens(a,.967,1.419,.683)
    bounce((-.21,.344,.804),0x8db2ed,3.26,.724)
    firmament.paint();terminus.lower(True,False);terminus.shore();terminus.glint();locks.cores()
    import fretwork
    fretwork.lock_crown();fretwork.orbiting_dials()
    for key,power in [('sunbeam',4.931),('voltage',2.214),('bluewire',.914),('radial',1.436),('sodium',2.14)]:
        mats[key].node_tree.nodes.get('Principled BSDF').inputs['Emission Strength'].default_value=power
    bpy.context.scene.cycles.volume_max_steps=109
    bpy.context.scene.render.motion_blur_shutter=.143
    air((X,Y,1311),(19918,19480,4026),a.density,0xb5d0ed,.169)
    for k,(x,y,z,w,d,h)in enumerate([(-5147,591,298,1971,1593,732),(-5112,-984,585,1793,2215,721),(-4673,2871,1431,2649,3612,861),(-4176,-3006,698,3271,3352,1763),(-3374,1438,111,1541,1510,481),(-6412,685,2356,2168,2024,617)]):
        vapor((x,y,z),(w,d,h),.0041,485+k,1.914,.0026,ambient=.186)
cams={
'01':(-4972,125,681,-5867,-166,2027,22),
'02':(-5262,-628,1804,-5801,128,1951,24),
'03':(-5211,-852,2157,-5754,331,1761,24),
'04':(-5103,832,2189,-5761,-142,1954,24),
'05':(-5614,505,1983,-5541,-263,2133,23),
'06':(-5531,-156,1900,-5818,-166,2236,20),
'07':(-5378,-214,2216,-5837,-166,1971,21),
'08':(-5289,-714,2431,-5814,-217,1840,20),
'09':(-5543,13,2416,-5837,-166,1770,22),
'10':(-5196,456,2940,-5811,-239,2001,27),
'11':(-5619,881,1966,-4834,-1191,1661,20),
'12':(-5461,218,2273,-4712,-1542,1102,18),
'13':(-5179,-258,1686,-5808,-166,2113,25),
'14':(-5401,-621,1640,-5813,-225,2274,19),
'15':(-5266,-171,2849,-5742,-166,1893,18)}
