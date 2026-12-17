# NOIR / 金瞳

![机械虹膜](Cover-2.jpg)

为 [Avans 的 Noir](https://www.youtube.com/watch?v=brpaORcSY_k) 制作的非官方 3D MV 工程。Python 和 ModernGL 构建城市、旅人、机械虹膜、隧道与碎片，巨像使用原画投影。成片包含快速旋转、切镜与闪光。

## 复现

仓库不含原曲、原画和成片。请在项目根目录放入有权使用的 base.ogg（约 145.77 秒的游戏版）和 base.jpg（正方形曲绘）。镜头时序和验证脚本按这个版本设计。使用 Python 3.11 或更新版本，在 Windows 下运行以下命令。

```powershell
python -m pip install -r requirements.txt
python analyze.py
python noir.py
python noir.py movie
python verify.py
```

verify.py 需要 ffprobe，会完整解码视频，检查音轨相关性、画面亮度并输出 check.jpg。
## 工程

在本目录运行。需要 Python、NumPy、Pillow、ModernGL、支持 OpenGL 3.3 的显卡和带 libx264 的 FFmpeg，默认使用 Windows Times New Roman 字体。

- python analyze.py 从 base.ogg 分离音频并生成 music.npy，输出节拍相位和各频段强度概览。
- python noir.py 输出分镜预览 proof.jpg 和单帧 hero.jpg。
- python noir.py movie 重新渲染并覆盖 NOIR.mp4。
- python covers.py 输出三版封面。Cover-1 为主视觉，Cover-2 为机械虹膜，Cover-3 为金瞳特写。

noir.py 中 shots 每行依次定义起始拍、场景、方位角起止、仰角起止、距离起止、注视高度、滚转量和焦距。角度单位为弧度。第 0、3、5 场使用城市，第 1、6 场使用机械虹膜，第 2 场使用长廊，第 4 场使用原画特写。节拍按 143 BPM 计算，音频频谱驱动发光、形变和推镜。风格取向为暗色电子、工业废墟与近未来幻想。未查到可核实的官方歌词。

原曲与图像授权情况未经核实，公开投稿前请确认使用许可与署名。

