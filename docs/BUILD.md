# Rebuilding Meridian

[Home](../README.md) · [中文](BUILD.zh-CN.md) · [Asset sources](../ASSETS.md)

The film has 23 shots and 1,104 frames at 24 fps. Each set uses metres and its own coordinate system. The cut starts at film frame 0. A shot's `phase` specifies its first frame in Blender, so films can cut into an already moving scene.

## One camera, no external Python packages

Use Python 3.11 and Blender 5.3 on PATH, or point `BLENDER` to the executable. From the repository root, try these one at a time.

```sh
python timeline.py --check
python timeline.py --at 2.75
python studio/study.py --blend
python studio/study.py --frame 51 --width 1920 --samples 64 --out study-51 --optix
```

The first study renders on CPU. The second needs an OptiX GPU. Each renders one frame with plaster substituted for all materials, motion blur off and the solid set exposed. Open `study/cache/V01.blend` to inspect the 64-frame camera. Clear the view layer's material override to see the underlying materials. The production world, near and far passes, cloud integration and grade are built by the following workflow.

## Five frames per shot

The production path was tested on Windows with Python 3.11, Blender 5.3, NVIDIA OptiX and OpenGL 4.3 compute shaders. The encoder needs FFmpeg and ffprobe on PATH with libx264, AAC and libmp3lame. The optional quality comparison uses libvmaf. Local fonts include Garamond, Baskerville Old Face and Chinese typefaces. Missing fonts may change the signs or spacing.

From the repository root in PowerShell, run the following. Use a **new** cache directory for every experiment. Set `$env:BLENDER` to the full executable path if Blender is outside PATH. `MERIDIAN_OCIO` can point to the `config.ocio` from your Blender install if automatic discovery fails.

```powershell
Set-Location studio
python -m venv .venv
$py = ".\.venv\Scripts\python.exe"
& $py -m pip install -r requirements.txt
$env:MERIDIAN = Join-Path $HOME "Overlook-Study"
& $py -B -X utf8 rebuild.py --shots V01,V02,V03,L01 --proof --blend --stage render,sky,grade,verify
& $py -B -X utf8 sweep.py
```

The grader writes a new `qa/shots.csv` inside the cache. The reference edit in the checkout stays untouched. Run `python ../timeline.py --check` after grading to verify the checkout.

In `$env:MERIDIAN` inspect `qa/samples.jpg` for 20 graded frames, `cache` for the four editable scenes, and `qa` for camera and flight checks. Remove `--shots V01,V02,V03,L01` and `--blend` in a fresh cache for a 115-frame survey of the whole film. Swap `--proof` for `--motion-proof` to render every frame at a smaller size. Allow ample disk space for multilayer EXRs and intermediates.

## Full film, score and six panoramas

Continue in `studio`. Preview the command list first. Omit `--vmaf` if your FFmpeg lacks libvmaf.

```powershell
$env:MERIDIAN = Join-Path $HOME "Overlook-Production"
& $py -B -X utf8 rebuild.py --dry-run
& $py -B -X utf8 rebuild.py --outputs ../delivery --vmaf
& $py -B -X utf8 spheres.py --run
& $py -B -X utf8 gallery.py --out ../delivery/Overlook-Views.html
```

The two encodes are `delivery/Overlook-HQ.mp4` and `delivery/Overlook.mp4`. Regenerate just the 48 kHz stereo score with `rebuild.py --stage score`. It lands in `$env:MERIDIAN\soundB\score.wav`. The instrument bank is included. Use `--stage score,print` to reassemble an existing full set of graded frames. Pass `--replace` only to overwrite existing renders intentionally.

For one camera use `--shots V02 --stage render,sky,grade`. Five shots need the sky stage, V01, V02, V03, L17 and L20. The entire tour needs six 2∶1 panoramas and a score. For a faster test use `spheres.py --run --size 1536 --samples 10` and then `gallery.py --draft --out ../delivery/Survey.html` with a separate cache and its score. A final panorama must be at least 4096 pixels wide. Use `--scenes overlook` to render only the first station.

## Inside the shot

| Time | Set and camera | Code |
| --- | --- | --- |
| 0–2.667 s | Move 3.736 m along the platform axis. The near handrail leaves frame long before the distant ark moves appreciably. | [Push](../studio/entry.py) · [Local axes](../studio/sight.py) · [Deck](../studio/foredeck.py) |
| 2.667–4.5 s | Dive along the wall and reveal the bridge. | [Sweep](../studio/entry.py) · [Lock](../studio/escapement.py) · [Bridge](../studio/soundbridge.py) |
| 4.5–6 s | Put the dome inside the arch. Tilt up toward the ark. | [Arcade](../studio/underway.py) · [Glazing](../studio/belvedere.py) |
| 6–8 s | Carry the circle into the dial at Pier XVII. | [Cut list](../studio/edit.py) · [Station](../studio/station.py) · [Clock](../studio/watch.py) |

The outer wall radius is `W` in [breakwater.py](../studio/breakwater.py). The ark radius is `R` in [firmament.py](../studio/firmament.py). Both are artistic dimensions. Moving a wall also changes the fog cutoff and the flight clearance.

[recipe.json](../studio/recipe.json) sets the lights, sampling and per-location parameters. [skyline.py](../studio/skyline.py) integrates clouds against scene depth before the display transform. [finish.py](../studio/finish.py) and [printfilm.py](../studio/printfilm.py) finish and encode the result. When changing the edit, update the score, [shot table](../qa/shots.csv), frame checks and encoder zones together.

## Review

```powershell
& $py -B -X utf8 ../qa/certify.py
& $py -B -X utf8 opening.py ../delivery/Overlook-HQ.mp4 --cover ../delivery/Overlook.jpg
& $py -B -X utf8 motion.py --film ../delivery/Overlook.mp4
& $py -B -X utf8 stills.py ../delivery/Overlook.mp4 ../qa/screen
```

Inspect every cut, the rail against the clouds, the clockwork and the passing tender at normal speed. Denoisers, fonts and encoders may differ across machines. The checks in `timeline.py` target a fresh checkout. Edits intentionally change the hashes.

Optional Node.js tools live in `studio`. With `npm install` and a local Chrome installation, use `node reviewview.mjs` for the viewer and `node reviewplay.mjs ../delivery/Overlook.mp4 ../qa/playback.json` for playback timing. The mesh used by the film is included. To change it, edit `ship.mjs` and run `npm run tender` to replace `tender.bin`.
