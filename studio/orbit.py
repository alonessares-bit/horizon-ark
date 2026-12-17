"""Rim close-ups. Axial sunlight is seen through the inhabited opening."""
from metal import *
from firmament import *
def build(a,air):
    sky(a);ark();lumen(air,a)
    bpy.context.scene.render.motion_blur_shutter=.221
    mist(a,air)
    bpy.context.scene.cycles.volume_max_steps=125
def orient(x,y,z,X,Y,Z,mm,roll=0,ex=0):
    def point(x,y,z):return list(ORG+U*x+UP*y+D*z)
    return tuple(point(x,y,z)+point(X,Y,Z)+[mm,0,0,roll,ex])
cams={
'01':orient(-12560,-8663,25267,1500,1415,1809,28,8),
'02':orient(7364,2391,24103,-2510,3544,3792,21,-17),
'03':orient(-3769,521,24333,-7630,815,11096,25,-13),
'04':orient(-1860,1485,20333,1260,-1171,-743,24,6),
'05':orient(616,101,12124,349,-1280,1518,22),
'06':orient(2183,-2809,7855,-1340,-971,-7244,26,18),
'07':orient(-1342,-1463,1812,3010,1603,-9482,17,-11),
'08':orient(3536,1171,-1251,2711,73,-13184,23,-9),
'09':orient(19431,3818,15721,411,417,14387,32,-7),
'10':orient(14107,12751,12765,6726,12336,12312,23,5),
'11':orient(11214,-1771,20733,3991,8176,11902,27,-11),
'12':orient(7465,-1253,20173,5481,1717,15421,23,14)}
