# 《大风吹》 · 蜡笔动画工程

这是一条按秒编排的动画时间线。纸面、人物、字和乱线都由代码生成。仓库保留片名图形和动作节奏，画面里的 44 行文字换成了独立的示例。打开[制作过程](制作过程.md)可看版本对比。

![结尾的六个版本，最后留下背着手的小孩和一截红线](制作过程图/05_结尾怎么改的.jpg)

## 先看四格

使用 Python 3.13、可用的 WebGPU 显卡和带 libx264 的 FFmpeg。先在 `crayon` 目录创建单独的环境。

```sh
python -m venv .venv
```

macOS 或 Linux 执行 `source .venv/bin/activate`。Windows PowerShell 执行 `.\.venv\Scripts\Activate.ps1`。然后运行下面三条命令。

```sh
python -m pip install -r requirements.txt
python pv.py 检查
python pv.py 静帧 看一眼.png 15 69 152 194
```

看到四个时刻的画面后，试一下拔河这一段。第一条导出每秒四格的接触表，第二条导出八秒无声视频。

```sh
python pv.py 接触表 66 74 4 拔河
python pv.py 无声 拔河.mp4 720 66 74
```

首次运行会计算动作，结果存进 `.cache/`。输出文件请用新名字，FFmpeg 会覆盖同名文件。

## 换几个字

把 [示例文字.txt](work/lyrics/示例文字.txt) 复制成 `mine/文字.txt`，保存为 UTF-8。没有 `mine` 就新建一个。每行保留原来的字数，空白会忽略。建议先改第 8 行的合影，再运行 `python pv.py 静帧 合影.png 51 52 53 55`。拿走本地文字文件就能恢复示例。

第 1 行最后一个字会被主角举起来，成为下一行的第一个字，两行共用这个字时衔接最自然。片名三字由风车等物体变形得到，另写在开场动画里。

内置笔画只覆盖案例用字。缺字时，取 [Make Me a Hanzi](https://github.com/skishore/makemeahanzi) 的 `graphics.txt`，把路径传给脚本。

```sh
python work/src/data/addchars.py graphics.txt 需要补的字
```

新增笔画存进 `mine/strokes.json`。再发布笔画数据前请读[许可说明](../THIRD_PARTY.md)。

## 镜头在哪里

[总时间线](work/wax/all.py)中，每个起点匹配一个场景函数。先找到想改的那一秒，再进对应模块。这里的时间只标到秒。

| 时间 | 动作 | 源码 |
|---|---|---|
| 0:00–0:18 | 穿过嘴、牙缝和瞳孔，掉进椅子圈 | [开场](work/wax/zoom8.py) · [落地](work/wax/open5.py) |
| 0:18–0:35 | 木头人、蓝色涂鸦、叠人塔 | [追逐](work/wax/who4.py) |
| 0:35–0:48 | 哭脸与一摞玩具 | [眼泪](work/wax/cry9.py) · [玩具](work/wax/shop9.py) |
| 0:48–1:06 | 照片一张压一张，合影里的人越来越少 | [合影](work/wax/photo5.py) |
| 1:06–1:14 | 一个人进场，纸就多歪一点 | [拔河](work/wax/tug5.py) |
| 1:14–1:41 | 红线变成跳绳、领带和时针 | [一笔画](work/wax/one.py) · [人群](work/wax/o4.py) |
| 1:41–2:05 | 指针转动，大人哭，母亲变成玩具 | [钟](work/wax/clock3.py) · [玩具](work/wax/buy.py) · [攀比](work/wax/brag9.py) |
| 2:05–2:35 | 飞椅、踢椅子、凳子山 | [旋转](work/wax/swing4.py) · [踢](work/wax/kick3.py) · [山](work/wax/o5.py) |
| 2:35–2:57 | 纸涂成蓝色，再用指甲刮出人 | [蓝纸](work/wax/o6.py) · [转场](work/wax/g1.py) |
| 2:57–3:20 | 乱线收紧，炸成蓝天 | [高潮](work/wax/climax8.py) · [线团](work/wax/knot7.py) |
| 3:20–3:56 | 自己松手，笑，镜头绕到背后 | [进圈](work/wax/end5.py) · [线头](work/wax/last5.py) |

笔触在 [wax.py](work/wax/wax.py) 和 [wax.wgsl](work/wax/wax.wgsl) 里。人物看 [kid.py](work/wax/kid.py)，歪歪扭扭的字看 [hand.py](work/wax/hand.py)，乱线看 [scrawl.py](work/wax/scrawl.py)。文件名里的旧版数字保留了模块之间的引用关系。

## 音频和改编

整片 60 fps。下列命令适用于你有权使用、且与原时间线一致的录音。准备步骤通过响度起伏估算开头偏移，不会自动重排镜头。录音版本不同时请先检查同步。

```sh
python pv.py 准备 本地音频.flac
python pv.py 出片 片段.mp4 720 66 74
python pv.py 出片 全片.mp4 1080
```

换歌要重写时间表和镜头。可以复用绘图模块，或者用隔壁[厚颜料工具包](../gang/README.md)分析节拍。保留的两个研究脚本供自行编排时参考，不参与上面的预览。

- 在 `mine` 中放分离出的 `drums.wav`，进入该目录运行 `python ../work/audio/drums.py`，会生成鼓点表。
- 在 `mine` 中放分离出的 `vocals.wav`，照 [lines.json](work/lyrics/lines.json) 写好自己的 `lines.json`，再从 `crayon` 运行 `python work/lyrics/align.py`。得到的 `mine/chars.json` 供改写时间线时参考。此脚本额外需要支持 MMS_FA 的 torch、torchaudio、pypinyin 和 soundfile，首次运行会下载模型。鼓点脚本也需要 soundfile。
