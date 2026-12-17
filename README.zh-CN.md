# 穹港 · 子午线

[English](README.md) · [下载六站全景](https://github.com/alonessares-bit/horizon-ark/archive/refs/tags/tour-v1.0.0.zip) · [从零复建](docs/BUILD.zh-CN.md) · [23 镜全览](docs/cuts.jpg)

[![云端站台的望远镜、环城和远方的星际方舟](docs/overlook.jpg)](docs/overlook.jpg)

*影片首帧　·　46 秒　·　24 fps　·　1920 × 1080*

伸手就够得着的，是站台上的黄铜望远镜。云下的环城直径 **16.9 公里**，天边的方舟直径 **41.4 公里**。开场这一镜，相机向前走了不到四米。

《子午线》用 Python 在 Blender 里搭建城市，交给 Cycles 渲染，再用 GLSL 计算云层、光照与镜头效果。下面是影片开头六秒，从站台越过栏杆，沿西闸俯冲，穿过高架拱廊。

![开头三镜的六秒无声片段](docs/descent.webp)

## 先去城里看看

[下载全景 ZIP](https://github.com/alonessares-bit/horizon-ark/archive/refs/tags/tour-v1.0.0.zip)，解压后用支持 WebGL 2 的浏览器打开 **Horizon-Ark.html**，即可离线游览。六个观景点依次是云端站台、十七码头、退潮餐厅、星图馆、花汐街角和观星台。每站用一张 8192 × 4096 的球面图，眼点固定，预设四个取景方向。

**拖动** 环视　·　**滚轮** 缩放　·　**1–6** 换站　·　**空格** 切换构图　·　**B** 配乐　·　**H** 隐藏界面

## 拆开首帧

| [几何白模](studio/study.py) | [成片首帧](studio/limb.comp) |
| :---: | :---: |
| [![同机位白模](docs/plaster.jpg)](docs/plaster.jpg) | [![同机位的材质、云层与晨光](docs/overlook.jpg)](docs/overlook.jpg) |

开场布景里 **2,353 个网格对象**共用 **106 份网格数据**，统计范围包括画面外的物体。渲染远景时，[站台](studio/foredeck.py)依然参与反射和间接光照。合成时，[云层](studio/skyline.py)沿视线积分到建筑表面，最后再叠回栏杆和望远镜的透明前景，保住细小的黄铜构件。

把 Python 3.11 和 Blender 5.3 加入 PATH，在仓库根目录执行下方命令。也可把 `BLENDER` 环境变量设为可执行文件路径。

```sh
python studio/study.py --blend
```

白模首帧在 `study/V01/f0181.png`，相机和关键帧在 `study/cache/V01.blend`。默认用 CPU，有支持 OptiX 的 NVIDIA 显卡可加 `--optix`。完整光影合成另见[制作手册](docs/BUILD.zh-CN.md)。

## 按时间找镜头

```sh
python timeline.py
python timeline.py --at 2.75
python timeline.py --frame 552
python timeline.py --check
```

只用 Python 标准库就可以查到每一帧的场景脚本、相机位置、朝向和焦距。最后一条命令会检查文件哈希、剪辑点与 1,104 帧的相机数据。

| 时间 | 画面 | 入口 |
| --- | --- | --- |
| 00:00 | 越过望远镜，环城从栏杆下展开 | [站台](studio/foredeck.py) · [运镜](studio/entry.py) |
| 00:02.67 | 沿西闸俯冲，带出第七座桥上的双塔 | [西闸](studio/dive.py) · [悬索桥](studio/soundbridge.py) |
| 00:06 | 天上的圆，切到站内的钟 | [十七码头](studio/station.py) · [机芯](studio/calibre.py) |
| 00:15 | 桌上的星仪，切到全城的玻璃穹顶 | [星仪](studio/ebb.py) · [穹顶](studio/basilica.py) |
| 00:23 | 纸鹤离开书页，镜头跟随起飞 | [折纸](studio/leaf.py) · [跟焦](studio/sequence.py) |
| 00:33 | 运输舰穿过钢桥 | [船体](studio/ship.mjs) · [航线检查](studio/audit.py) |
| 00:41 | 阳光穿过方舟内壁 | [星壳](studio/firmament.py) · [极口](studio/bore.py) |

[重建 23 个镜头](docs/BUILD.zh-CN.md) · [阅读配乐代码](studio/sound/meridian.py) · [查看剪辑表](qa/shots.csv) · [查看全景投影代码](studio/gallery.html)

## 许可

原创代码和程序化几何使用 [MIT 许可](LICENSE)。随附的基础贴图、天空和乐器单音使用 CC0，详见[素材来源与成片使用范围](ASSETS.md)。
