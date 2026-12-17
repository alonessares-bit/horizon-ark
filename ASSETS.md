# Sources and permissions · 素材与许可

## Code and geometry

The [MIT license](LICENSE) covers the original source code, shaders, camera paths, procedural geometry and the generated tender mesh in `studio/tender.bin`. The optional JavaScript dependencies are installed separately and retain their upstream licenses.

## Sky and surface maps

[Poly Haven](https://polyhaven.com/license) distributes these assets under CC0. The repository includes the sky and the diffuse, roughness and OpenGL normal maps used by the sets. They live in [studio/tex](studio/tex).

| Asset | Local filename prefix |
| --- | --- |
| [Belfast Sunset Pure Sky](https://polyhaven.com/a/belfast_sunset_puresky) | `belfast_sunset_puresky` |
| [Concrete Wall 007](https://polyhaven.com/a/concrete_wall_007) | `concrete_wall_007` |
| [Lacquered Cherry Wood](https://polyhaven.com/a/lacquered_cherry_wood) | `lacquered_cherry_wood` |
| [Marble Cliff 02](https://polyhaven.com/a/marble_cliff_02) | `marble_cliff_02` |
| [Old Sandstone 02](https://polyhaven.com/a/old_sandstone_02) | `old_sandstone_02` |
| [Rusty Metal 02](https://polyhaven.com/a/rusty_metal_02) | `rusty_metal_02` |

## Instruments

[Versilian Community Sample Library](https://github.com/sgossner/VCSL) contributes 17 notes and [Versilian Studio Chamber Orchestra 2 Community Edition](https://github.com/sgossner/VSCO-2-CE) contributes 18. Both libraries use CC0. See [VCSL dedication](studio/sound/VCSL-LICENSE) and [VSCO 2 CE dedication](studio/sound/VSCO-2-CE-LICENSE).

The [source map](studio/sound/source-map.json) pins the upstream repositories, revisions, paths, trim values and hashes of input files and derived PCM. The 35 notes are packed in `studio/sound/notes.npz`. [make_bank.py](studio/sound/make_bank.py) can reconstruct the bank from local source trees or fetch the pinned files explicitly. Normal rendering reads local data.

## Film and previews

The rendered film, its musical composition and recording, panoramic photographs, stills and animated previews are separate creative works. They are provided for viewing and study. The code license does not grant redistribution rights to these finished works. Fonts are resolved locally and are not bundled.

---

原创代码、着色器、镜头数据、程序化几何和运输舰网格采用 [MIT](LICENSE)。天空、材质与单音采样沿用各自的 CC0 声明，来源见上表。影片、配乐作品及录音、全景图、静帧和预览动画供观看与学习，成品的再分发权未随代码一同授予。字体由本机提供。
