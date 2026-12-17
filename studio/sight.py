import math
from math import sin,cos,pi,tan
ORIGIN=(-11480.,3232.,7717.)
HEADING=-.092
def local(x,y,z):
    a=HEADING-pi/2
    return (ORIGIN[0]+x*cos(a)-y*sin(a),ORIGIN[1]+x*sin(a)+y*cos(a),ORIGIN[2]+z)
def vista(x,y,z,az,pitch,mm,roll=0,ev=0):
    c=local(x,y,z)
    d=(cos(az+HEADING),sin(az+HEADING),tan(pitch))
    return c+tuple(x+30000*f for x,f in zip(c,d))+(mm,0,0,roll,ev)
