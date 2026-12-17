"""At the line of the viaduct, the new angle on the ark can be seen beyond the city wall."""
from metal import *
import overlook,dive
def build(a,air):
    overlook.build(a,air)
    dive.lower_lights()
    from lantern import lanterns
    lanterns()
    from causeway import passage,avenue
    passage();avenue()
    import belvedere
    belvedere.build()
cams={}
