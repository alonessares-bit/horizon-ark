"""The west lock seen from its sea side. Two levels of solid parapets catch the light."""
from metal import *
import overlook
def lower_lights():
    for key,power in [('sunbeam',7.43),('voltage',2.214),('bluewire',.914),('radial',1.436),('sodium',1.97),('rush',1.841),('melt',3.35),('helium',2.4),('way',1.41),('magnesium',2.17),('filament',1.539),('lobby',.594)]:
        mats[key].node_tree.nodes.get('Principled BSDF').inputs['Emission Strength'].default_value=power
def build(a,air):
    overlook.build(a,air)
    import fretwork
    fretwork.lock_crown()
    fretwork.orbiting_dials()
    from escapement import fittings
    fittings()
    lower_lights()
cams={}
