# 复建《穹港 · 子午线》

[返回首页](../README.zh-CN.md) · [English](BUILD.md) · [素材与许可](../ASSETS.md)

46 秒　·　23 镜　·　1104 帧　·　1920 × 1080　·　24 fps　·　立体声

在云端车站，望远镜的目镜近在手边。顺着栏杆往下看，整座环城都在脚下。镜头越过栏杆，沿西闸飞降，双塔间的悬索带出另一条金线。穿过高架拱廊，方舟、穹顶与十七号码头的站钟依次进入同一条视线。

这份工程包含源代码、着色器、纹理和单音乐器库，能够独立重建影片和六处固定眼点的全景。渲染产物写入独立目录。`CHECKSUMS.sha256` 给出包内每份内容的校验值。这里用零起算帧号。

## 先看开场

| 时间 | 帧 | 机位与景别 | 对应入口 |
| --- | --- | --- | --- |
| 0–2.667 秒 | 0–63 | 云端站台。近景的铜制望远镜、栏杆和站灯给出人眼参照。俯仰逐渐加深，近景比远方星体更快离画 | `entry.py` 的 `Push`、`sight.py`、`foredeck.py`、`overlook.py`、`limb.comp` |
| 2.667–4.500 秒 | 64–107 | 西闸。近处是闸轮，远一点是第七条放射线上的钟塔桥和悬索。转向后露出城心穹顶 | `entry.py` 的 `Sweep`、`dive.py`、`escapement.py`、`soundbridge.py`、`skyline_south.comp` |
| 4.500–6.000 秒 | 108–143 | 高架拱廊。先用弧形钢梁框住穹顶，穿过去后抬头看方舟 | `underway.py`、`belvedere.py`、`causeway.py` |
| 6.000–8.000 秒 | 144–191 | 由大圆切小圆，进入十七号码头的报时厅 | `edit.py` 的 `L01`、`station.py`、`watch.py` |

先看从编码成片解出的首帧。把最强候选并排，静音缩到 320×180，检查近处有什么能估量大小，远处有何独特轮廓，第一眼是否看得出人在何处。再看前后运动，把遮挡、视差和落点一起判断。`opening.py` 能生成首帧对照、彩色与灰度小样及第一组切点。这个步骤依赖目视判断。

## 接着改哪一处

| 想改的地方 | 文件 |
| --- | --- |
| 镜头时长、轨迹、焦段、光圈 | `entry.py` 定前三镜，`edit.py` 汇入全片，`sequence.py` 写入相机曲线。`phase` 是场景内起帧，`count` 是交片帧数。剪辑表在 `qa/shots.csv` |
| 天光、太阳、雾、采样 | `recipe.json`、`shoot.py`、`atmosphere.py`。`skyline.py` 按 EXR 深度积分云层，首镜单独合成带透明度的护栏层 |
| 环城与巨构 | `terminus.py`、`breakwater.py`、`locks.py`、`meridian_arc.py`、`wards.py`、`firmament.py`、`orbit.py`、`bore.py` |
| 列车、表芯、餐厅与星仪 | `capital.py`、`calibre.py`、`caspia.py`、`ebb.py`、`supper.py`、`vintage.py` |
| 天文台、星图馆、纸鹤 | `basilica.py`、`lantern.py`、`portal.py`、`skylibrary.py`、`atlas.py`、`leaf.py` |
| 雨街、花店与船 | `market.py`、`bloommarket.py`、`rainwork.py`、`flyby.py`、`audit.py` |
| 俯拍和终景 | `cells.comp`、`sea.comp`，配合 `terminus.py` 和 `skyline.py` |
| 颜色、光学效果、打包成片 | `finish.py`、`optics.comp`、`cut.comp`、`printfilm.py`。改镜长时同步改配乐、分区、剪辑表和总帧数校验 |
| 乐器与环境声 | `sound/meridian.py` 使用本地单音库逐声部合成。开场钟音、圆号、风、列车声、雨声和折纸振翅可单独修改 |
| 六站全景 | `observations.py` 管理站点。`apex.py`、`pavilion.py` 建反向布景，`upper_view.py`、`meridian360.comp` 合成高空站台，`spheres.py` 渲染，`gallery.py` 与 `gallery.html` 生成离线查看器 |

## 只看首镜的几何结构

在仓库根目录运行以下命令。只需 Python 3.11 与 Blender 5.3，默认用 CPU。白模沿用正式镜头的机位、场景与动画，覆盖全部材质并去掉云和运动模糊。取消视图层的材质覆盖即可检查原材质。

```powershell
python studio/study.py --blend
```

图像在 `study/V01/f0181.png`，可编辑场景在 `study/cache/V01.blend`。首镜使用场景帧 181–244，对应影片帧 0–63。加上 `--optix --frame 51 --width 1920 --samples 64 --out study-51` 可用 NVIDIA 显卡试另一个瞬间。`python timeline.py --at 2.75` 可以查询第 2.75 秒的机位和对应代码。

## 从每镜五帧起步

已验证的制作环境为 Windows、Python 3.11、Blender 5.3、支持 OptiX 的 NVIDIA 显卡、OpenGL 4.3 计算着色器、FFmpeg 和 ffprobe。FFmpeg 需要 libx264、AAC、libmp3lame，压缩对比另需 libvmaf。Windows 字体用到 Garamond、Baskerville 和华文宋体等。更换字体后注意检查字距。离线渲染会保留部分多层 EXR、调色帧和无损中间件，先试单镜再评估磁盘占用。

以下 PowerShell 命令均在工程的 `studio` 里运行。将 Blender、FFmpeg 和 ffprobe 放入 PATH，也可将 `BLENDER` 环境变量设为 Blender 可执行文件路径。请用空缓存目录。默认检测到重复的镜头缓存时会停止。

```powershell
python -m venv .venv
$py = ".\.venv\Scripts\python.exe"
& $py -m pip install -r requirements.txt
$env:MERIDIAN = Join-Path $HOME "Overlook-Study"
& $py -B -X utf8 rebuild.py --shots V01,V02,V03,L01 --proof --blend --stage render,sky,grade,verify
& $py -B -X utf8 sweep.py
```

调色程序会把剪辑表写到缓存内的 `qa/shots.csv`。仓库里的原始剪辑表保持不变。调色后可用 `python ../timeline.py --check` 复核源码。

打开 `$env:MERIDIAN\qa\samples.jpg` 查四镜共二十张试帧。`cache` 子目录有可编辑的 .blend，保存时会将 `studio/tex` 中已使用的基础贴图嵌入工程。V01 的相机和前后景保留在同一个 .blend 里，正式渲染分开计算近景层和远景层，云与光晕在外部合成。看运动请另选一个空缓存目录，把 `--proof` 改为 `--motion-proof`。若要重建全片 115 张静帧，在新的缓存目录重复试帧命令，去掉 `--shots V01,V02,V03,L01` 和 `--blend`。`sweep.py` 检查前三镜相机光心路径，`verify` 阶段单独核对齿间距和运输舰航线。

## 整片、声音与观景

```powershell
$env:MERIDIAN = Join-Path $HOME "Overlook-Production"
& $py -B -X utf8 rebuild.py --dry-run
& $py -B -X utf8 rebuild.py --outputs ../delivery --vmaf
& $py -B -X utf8 spheres.py --run
& $py -B -X utf8 gallery.py --out ../delivery/Overlook-Views.html
```

`../delivery` 包含高码率版 `Overlook-HQ.mp4` 和小体积观看版 `Overlook.mp4`。`$env:MERIDIAN\soundB\score.wav` 是 48 kHz 立体声混音。只改声音和封装时可以用 `rebuild.py --outputs ../delivery --stage score,print`。确认覆盖当前缓存中的内容时才加 `--replace`。只改一个机位用 `--shots V02 --stage render,sky,grade`。V01、V02、V03、L17、L20 需要 `sky` 阶段。多台电脑上用不同的缓存目录。

单独渲染高空站台可用 `spheres.py --run --scenes overlook`。打包查看器前需要六张 2∶1 经纬球面和混音。快速试跑时，在单独的缓存目录生成配乐，再运行 `spheres.py --run --size 1536 --samples 10` 和 `gallery.py --draft --out ../delivery/Survey.html`。正式模式要求宽度至少 4096。查看器用 WebGL 2 投影视线，每站四个取景，场面定格在选定时刻。拖拽或方向键环视，滚轮或双指缩放。数字键 1–6 换站，空格切换取景，V 回正，G 自动转动，B 配乐，F 全屏，H 隐藏界面。它提供固定机位环视。

## 回看与复验

```powershell
& $py -B -X utf8 ../qa/certify.py
& $py -B -X utf8 opening.py ../delivery/Overlook-HQ.mp4 --cover ../delivery/Overlook.jpg
& $py -B -X utf8 motion.py --film ../delivery/Overlook.mp4
& $py -B -X utf8 stills.py ../delivery/Overlook.mp4 ../qa/screen
```

`opening.py` 可加 `--previous another-cut.mp4` 对照两份编码的实际首帧。`certify.py` 的帧数、切点和体积上限均按本片设置。`motion.py` 计算每个镜头内部的光流与帧差，`stills.py` 输出切点前后和原尺寸细部。越过相机的薄物、镜面反射、云与小窗闪烁仍要肉眼检查。

可选工具依赖 Node.js 及本地 Chrome。运行 `npm install` 后可用 `node reviewplay.mjs ../delivery/Overlook.mp4 ../qa/playback.json` 检查 1 倍速显示时序，`node reviewview.mjs` 测试全景查看器。运输舰以 `tender.bin` 提供。要更改外形可改 `ship.mjs` 并用 `node importTender.mjs` 重新导出。

## 素材溯源

- 建筑、街道、机件、折纸、植被、星体和镜头均由本工程的几何脚本生成。所有最终画面都在本机由程序化三维布景和着色器生成。
- 天光及基础表面图来自 Poly Haven 的 [Belfast Sunset Pure Sky](https://polyhaven.com/a/belfast_sunset_puresky)、[Concrete Wall 007](https://polyhaven.com/a/concrete_wall_007)、[Lacquered Cherry Wood](https://polyhaven.com/a/lacquered_cherry_wood)、[Marble Cliff 02](https://polyhaven.com/a/marble_cliff_02)、[Old Sandstone 02](https://polyhaven.com/a/old_sandstone_02)、[Rusty Metal 02](https://polyhaven.com/a/rusty_metal_02)。只打包工程使用的贴图。
- 音乐使用 [VCSL](https://github.com/sgossner/VCSL) 和 [VSCO 2 CE](https://github.com/sgossner/VSCO-2-CE) 的乐器单音采样。两份 CC0 文本及逐文件来源、版本和校验值见 `sound/`。单音库已包含在内，正常重建无需在线取样。
- 字体需本机提供。不同硬件、去噪器与编码器版本可能造成像素差异。
