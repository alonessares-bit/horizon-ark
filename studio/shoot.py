"""Rebuild just one location per process. No imported slides or intermediate movie assets."""
import sys,os
from pathlib import Path
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base))
sys.dont_write_bytecode=True
from metal import *
import argparse
P=argparse.ArgumentParser()
P.add_argument('scene',nargs='?',default='station')
P.add_argument('--view',default='01')
P.add_argument('--poses',default='')
P.add_argument('--width',type=int,default=960)
P.add_argument('--samples',type=int,default=10)
P.add_argument('--name',default='try')
P.add_argument('--density',type=float,default=.0021)
P.add_argument('--sun',default='.91,1.04,.455')
P.add_argument('--strength',type=float,default=7.)
P.add_argument('--sky',type=float,default=.48)
P.add_argument('--exp',type=float,default=.0)
P.add_argument('--frames',default='')
P.add_argument('--seq',default='')
P.add_argument('--layers',action='store_true')
P.add_argument('--deck',choices=('both','below','near'),default='both')
P.add_argument('--save',action='store_true')
P.add_argument('--audit',default='')
P.add_argument('--sphere',default='')
P.add_argument('--fps',type=int,default=24)
P.add_argument('--look',default='AgX - Medium High Contrast')
P.add_argument('--out',default='')
P.add_argument('--seed',type=int,default=411)
P.add_argument('--cpu', action='store_true', help='Use CPU Cycles and CPU denoising')
P.add_argument('--clay', action='store_true', help='First shot only, pre-composite geometry study')
a=P.parse_args(sys.argv[sys.argv.index('--')+1:])
s=init();s.render.engine='CYCLES'
if a.clay and (a.scene!='overlook' or a.deck!='both' or a.layers or a.sphere or a.seq!='V01'):
    P.error('Use study.py to render the complete V01 camera in clay')
if a.cpu:
    s.cycles.device='CPU'
else:
    pref=bpy.context.preferences.addons['cycles'].preferences
    pref.compute_device_type='OPTIX';pref.refresh_devices()
    for d in pref.devices:d.use=d.type=='OPTIX'
    assert any(d.use for d in pref.devices),'Need an OptiX GPU or --cpu'
    s.cycles.device='GPU'
s.cycles.samples=a.samples;s.cycles.seed=a.seed
s.cycles.max_bounces=6;s.cycles.diffuse_bounces=3;s.cycles.glossy_bounces=4
s.cycles.use_adaptive_sampling=False;s.cycles.use_animated_seed=False
s.cycles.transparent_max_bounces=13;s.cycles.volume_bounces=0
s.cycles.caustics_reflective=False;s.cycles.caustics_refractive=False
s.cycles.sample_clamp_indirect=5;s.cycles.blur_glossy=.75
s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE'
s.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL';s.cycles.denoising_use_gpu=not a.cpu
s.render.resolution_percentage=100;s.render.resolution_x=a.width;s.render.resolution_y=round(a.width*9/16)
s.render.use_persistent_data=True;s.render.fps=a.fps
s.view_settings.view_transform='AgX';s.view_settings.look=a.look;s.view_settings.exposure=a.exp
s.render.image_settings.file_format='PNG';s.render.image_settings.compression=6;s.render.image_settings.color_mode='RGB'
s.render.image_settings.color_depth='16' if a.frames else '8'
if a.layers:
    s.render.image_settings.media_type='MULTI_LAYER_IMAGE'
    s.render.image_settings.color_depth='32'
    s.render.image_settings.exr_codec='ZIPS'
    bpy.context.view_layer.use_pass_z=True
    bpy.context.view_layer.use_pass_mist=False
s.render.use_motion_blur=bool(a.frames);s.render.motion_blur_shutter=.39
w=bpy.data.worlds.new('Belfast | sky fill');s.world=w;w.use_nodes=True;t=w.node_tree
bg=t.nodes.get('Background')
env=node(t,'TexEnvironment',-360,0)
env.image=bpy.data.images.load(str(tex/'belfast_sunset_puresky_hdri.hdr'))
link(t,env,bg);bg.inputs[1].default_value=a.sky
sun=bpy.data.lights.new('Spring tide • 17:42','SUN');sun.energy=a.strength;sun.angle=.027
sun.color=color(0xffd39a)
key=bpy.data.objects.new('Late light',sun);s.collection.objects.link(key)
key.location=V(tuple(map(float,a.sun.split(',')))).normalized()*200
key.rotation_euler=(-key.location).to_track_quat('-Z','Y').to_euler()
def air(ctr,span,density,c=0xb4c6d8,g=.42):
    if density<=0:return
    m=surface('aerial',0x222222)
    t=m.node_tree;t.nodes.remove(t.nodes.get('Principled BSDF'))
    n=node(t,'VolumeScatter');n.inputs['Density'].default_value=density;n.inputs['Color'].default_value=rgba(c);n.inputs['Anisotropy'].default_value=g
    link(t,n,t.nodes.get('Material Output'),0,'Volume')
    geo=Geo('Air column');geo.box('aerial',*ctr,*span);geo.finish().display_type='WIRE'
camdata=bpy.data.cameras.new('Vista 36')
camdata.lens=30;camdata.sensor_width=36;camdata.clip_start=.015;camdata.clip_end=45000
cam=bpy.data.objects.new('Camera',camdata);s.collection.objects.link(cam);s.camera=cam
def pose(p):
    x,y,z,X,Y,Z,mm,focus,stop,roll,expo=(list(p)+[0]*11)[:11]
    cam.location=(x,y,z)
    aim=V((X,Y,Z))-cam.location
    cam.rotation_euler=(aim.to_track_quat('-Z','Y').to_matrix()@MX.Rotation(radians(roll),3,'Z')).to_euler()
    camdata.lens=mm
    camdata.dof.use_dof=stop>0;camdata.dof.focus_distance=focus if focus>0 else max(.1,aim.length+focus)
    camdata.dof.aperture_fstop=max(.2,stop);camdata.dof.aperture_blades=9
    s.view_settings.exposure=a.exp+expo
module=__import__(a.scene)
start=time.time()
if a.clay:
    # Use the film's solid geometry, without its clouds or scatter volumes.
    a.layers=True
    module.build(a,air)
    a.layers=False
    from study import apply_clay
    apply_clay(s)
else:
    module.build(a,air)
if a.audit:
    import audit
    audit.setup(a,s)
    if not a.frames:sys.exit(0)
print('BUILT',a.scene,len(s.objects),sum(len(o.data.polygons)for o in s.objects if o.type=='MESH'),'faces',time.time()-start,flush=True)
if a.sphere:
    import observations
    observations.shoot(sys.modules[__name__],a.sphere)
elif a.frames:
    import sequence
    sequence.capture(sys.modules[__name__])
else:
    takes=[list(map(float,v.split(',')))for v in a.poses.split('/') if v] if a.poses else [module.cams[v] for v in a.view.split(',')]
    for i,take in enumerate(takes):
        s.frame_set(201);pose(take)
        dst=Path(a.out) if a.out else CACHE/'screen'
        s.render.filepath=str(dst/(a.name+str(i)+('.exr' if a.layers else '.png')))
        if a.save:
            bpy.ops.wm.save_as_mainfile(filepath=str(CACHE/'cache'/(a.name+'.blend')),compress=False)
        bpy.ops.render.render(write_still=True)
        print('PROOF',s.render.filepath,'WALL',time.time()-start,flush=True)
