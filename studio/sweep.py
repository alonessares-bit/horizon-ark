"""Camera clearance and continuity check for the three high station approaches."""
from pathlib import Path
import json,os,shlex,subprocess,sys
from edit import shots
here=Path(__file__).parent.resolve()
recipe=json.loads((here/'recipe.json').read_text())
for spec in shots[:3]:
    if len(sys.argv)>1 and spec.name not in sys.argv[1:]: continue
    opts=shlex.split(recipe['locations'][spec.scene]['options'])
    cmd=[os.environ.get('BLENDER','blender'),'-b','--factory-startup','-t','12','--python-exit-code','9','-P','shoot.py','--',spec.scene,'--seq',spec.name,'--frames','clearance','--out',str(Path(os.environ['MERIDIAN'])/'observed')]+opts
    subprocess.run(cmd,cwd=here,check=True)
