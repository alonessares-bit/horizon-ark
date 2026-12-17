# Horizon Ark · 穹港

[中文](README.zh-CN.md) · [Download the 360° tour](https://github.com/alonessares-bit/horizon-ark/archive/refs/tags/tour-v1.0.0.zip) · [Build the film](docs/BUILD.md) · [All 23 shots](docs/cuts.jpg)

[![The opening view over the brass railing, with the ring city below the clouds and a hollow ark on the horizon](docs/overlook.jpg)](docs/overlook.jpg)

*Meridian, 46 seconds at 24 fps. The first frame of the film.*

The binoculars are close enough to touch. The city below spans **16.9 km**. The hollow world on the horizon is **41.4 km** across. In the opening shot the camera travels less than four metres.

This is the production code for **Meridian**, a short film made with Python, Blender Cycles and GLSL. Build the sets, change the camera, render a shot, or play the score. The first six seconds take you from a lookout above the clouds through the west lock and under the high arcade.

![The first three shots, six seconds, silent](docs/descent.webp)

## Visit the city

[Download the six-station tour as a ZIP](https://github.com/alonessares-bit/horizon-ark/archive/refs/tags/tour-v1.0.0.zip). Extract it and open **Horizon-Ark.html** in a WebGL 2 browser. Everything runs offline. Six fixed viewpoints, each rendered at 8192 × 4096, with four compositions per stop.

**Drag** to look around · **Wheel** to zoom · **1–6** to travel · **Space** to reframe · **B** for sound · **H** to hide controls

## Take the first shot apart

| [Geometry study](studio/study.py) | [Final frame](studio/limb.comp) |
| :---: | :---: |
| [![Plaster model, same camera](docs/plaster.jpg)](docs/plaster.jpg) | [![Colour, morning light and clouds](docs/overlook.jpg)](docs/overlook.jpg) |

The first set places **2,353 mesh objects** using **106 distinct meshes**. These counts include objects outside the frame. The [rail and binoculars](studio/foredeck.py) remain in the scene for reflections while the city renders. A separate pass preserves the fine brasswork as [clouds](studio/skyline.py) integrate up to the depth of the architecture.

With Python 3.11 and Blender 5.3 on your path, run this from the repository root. The study uses CPU Cycles by default. Set `BLENDER` to the executable path if needed.

```sh
python studio/study.py --blend
```

Open `study/V01/f0181.png` or explore the animated camera in `study/cache/V01.blend`. Try `--optix` on a supported NVIDIA GPU. The full compositing pipeline has additional [requirements](docs/BUILD.md).

## Find the code behind a moment

```sh
python timeline.py
python timeline.py --at 2.75
python timeline.py --frame 552
python timeline.py --check
```

The timeline uses only the Python standard library. It maps the film clock to a scene, frame, camera and lens. The last command checks file hashes, cuts and all 1,104 camera samples.

| Time | What to look for | Source |
| --- | --- | --- |
| 00:00 | A short push past the binoculars reveals the harbour | [Rail](studio/foredeck.py) · [Camera](studio/entry.py) |
| 00:02.67 | A pair of clock towers on the seventh bridge | [Lock](studio/dive.py) · [Bridge](studio/soundbridge.py) |
| 00:06 | The orbital circle becomes the station clock | [Pier XVII](studio/station.py) · [Mechanism](studio/calibre.py) |
| 00:15 | A tabletop globe gives way to a glass dome | [Globe](studio/ebb.py) · [Dome](studio/basilica.py) |
| 00:23 | A folded bird lifts off the page | [Paper](studio/leaf.py) · [Gaze](studio/sequence.py) |
| 00:33 | A tender threads the ironwork | [Ship](studio/ship.mjs) · [Clearance](studio/audit.py) |
| 00:41 | Daylight inside the ark | [Hull](studio/firmament.py) · [Bore](studio/bore.py) |

[Render all 23 shots](docs/BUILD.md) · [Read the score](studio/sound/meridian.py) · [Check the edit](qa/shots.csv) · [Inspect the panoramic viewer](studio/gallery.html)

## License

Original code and procedural geometry are under [MIT](LICENSE). The included surface maps, sky and instrument samples are CC0. See [asset sources and media terms](ASSETS.md).
