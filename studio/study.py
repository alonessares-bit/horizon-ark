"""Render the first shot as a scale model. Needs only Python + Blender 5.3."""
import argparse
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import json


def apply_clay(scene):
    """Called in Blender after the original platform and city are in place."""
    import bpy
    world = bpy.data.worlds.new("Study | cool skylight")
    world.use_nodes = True
    scene.world = world
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (.66, .80, 1., 1.)
    bg.inputs["Strength"].default_value = .74
    model = bpy.data.materials.new("Study | plaster")
    model.use_nodes = True
    surface = model.node_tree.nodes.get("Principled BSDF")
    surface.inputs["Base Color"].default_value = (.78, .727, .62, 1.)
    surface.inputs["Roughness"].default_value = .79
    bpy.context.view_layer.material_override = model
    scene.render.use_motion_blur = False
    scene.cycles.max_bounces = 3
    scene.cycles.diffuse_bounces = 2
    for ob in scene.objects:
        if ob.type == 'LIGHT' and ob.data.type == 'SUN':
            if ob.name == 'Late light':
                ob.data.color = (1., .9, .79)
                ob.data.angle = .055
                ob.data.energy = 6.8
            else:
                ob.hide_render = True
        elif ob.name == 'Deep star field':
            ob.hide_render = True
    instances = [o.data for o in scene.objects if o.type == 'MESH']
    unique = {data.as_pointer(): data for data in instances}
    print('V01 geometry before modifiers, including off-camera meshes')
    print('Mesh objects:', len(instances), 'unique meshes:', len(unique))
    print('Faces across objects:', sum(len(g.polygons) for g in instances))
    print('Faces in unique meshes:', sum(len(g.polygons) for g in unique.values()))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--blender', default=os.getenv('BLENDER', 'blender'))
    p.add_argument('--optix', action='store_true', help='Use an NVIDIA OptiX GPU instead of CPU')
    p.add_argument('--blend', action='store_true', help='Also save a scene with editable camera keys')
    p.add_argument('--width', type=int, default=960)
    p.add_argument('--samples', type=int, default=12)
    p.add_argument('--frame', type=int, choices=range(64), default=0, metavar='0..63')
    p.add_argument('--out', type=Path, default=Path('study'))
    args = p.parse_args()
    if args.width < 64 or args.samples < 1:
        p.error('Set width >= 64 and samples >= 1')
    exe = shutil.which(args.blender)
    if not exe:
        p.error('Set BLENDER or --blender to the Blender 5.3 executable')
    here = Path(__file__).resolve().parent
    out = args.out.resolve()
    for d in (out/'cache', out/'V01'):
        d.mkdir(parents=True, exist_ok=True)
    from edit import shots
    first = next(shot for shot in shots if shot.name == 'V01')
    target = out/'V01'/f'f{first.phase + args.frame:04d}.png'
    if target.exists() or (args.blend and (out/'cache/V01.blend').exists()):
        p.error('This study already exists. Choose a different --out directory.')
    with (here/'recipe.json').open(encoding='utf-8') as fh:
        config = json.load(fh)['locations'][first.scene]
    opts = shlex.split(config['options'])
    opts.remove('--layers')
    cmd = [exe, '-b', '--factory-startup', '--python-exit-code', '1',
           '--python', str(here/'shoot.py'), '--', first.scene,
           '--seq', first.name, '--frames', str(args.frame), '--clay',
           '--out', str(out), '--width', str(args.width), '--samples', str(args.samples)]
    if args.blend:
        opts.append('--save')
    if not args.optix:
        opts.append('--cpu')
    subprocess.run(cmd + opts, cwd=here, check=True, env=dict(os.environ, MERIDIAN=str(out)))
    if not target.is_file():
        raise RuntimeError(f'Missing render {target}')
    print('Study:', target)


if __name__ == '__main__':
    main()
