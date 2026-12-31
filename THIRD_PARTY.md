# 代码、示例与第三方素材

根目录的 [MIT 许可](LICENSE) 适用于项目原创代码。以下数据按各自的条件使用和分发。素材名称与工程中的调用名可查[素材表](gang/docs/素材来源.md)。

## 两套字形

- 汉字笔画来自 [Make Me a Hanzi](https://github.com/skishore/makemeahanzi) 的 `graphics.txt`，原字体来自文鼎科技。2026 年 12 月 31 日提取笔画中线，按字建立索引。厚颜料数据压缩为 [strokes.json.gz](gang/src/data/strokes.json.gz)，蜡笔另取[所需子集](crayon/work/src/data/medians.json)。两份数据内都记有转换说明，沿用 Arphic Public License。随附[厚颜料版许可原文](gang/LICENSES/Make-Me-a-Hanzi_ARPHICPL.txt)和[蜡笔版许可原文](crayon/work/src/data/medians_LICENSE_APL.txt)。
- [假名笔画](gang/src/data/kana.json)来自 Noto Sans SC 的轮廓，按 [SIL OFL 1.1](gang/LICENSES/NotoSansSC_OFL.txt) 分发。手绘的字母、数字和标点存放在独立的 [letters.json](gang/src/data/letters.json)。
- 若再次分发修改后的笔画文件，请随附相应的许可，并在数据文件中保留、补充修改说明和日期。

## 厚颜料的动作与人物

- [CMU Graphics Lab](https://mocap.cs.cmu.edu/) 动作经 Bruce Hahne 转换，本项目再裁切、重采样并调整骨架。[动作库说明](gang/src/mocap/README.md)记录了处理方法和限制。CMU 允许在产品中使用这些数据，禁止直接转售动作数据本身，包括转换格式后的数据。
- CMU 署名可直接使用下方的文字。

> The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.

- 人体网格与骨架来自 [MakeHuman](https://github.com/makehumancommunity/makehuman)，原始素材标为 CC0。脸部数据来自 [USC ICT-FaceKit](https://github.com/USC-ICT/ICT-FaceKit)，附 [ICT 的 MIT 许可](gang/LICENSES/ICT-FaceKit_MIT.txt)。

## 厚颜料的雕塑和物件

`gang/src/data/s_*.npz` 保存从模型表面采样生成的笔触。按工程素材档案归类如下。

- [Three D Scans](https://threedscans.com/info/) 由 Oliver Laric 发起。关于扫描件的使用，见 [Digital Art Museum 的作品说明](https://dam.org/museum/artists_ui/artists/laric-oliver/)。
- [Poly Haven 的 CC0 资产](https://polyhaven.com/license)和 [Smithsonian Open Access](https://www.si.edu/openaccess) 的 CC0 扫描件。后者包括刺鲀和 Cosmic Buddha。
- Wikimedia Commons 的头骨模型（Paul Kotelevets、Tonatiuh de San Julián，CC0）及大卫头像石膏（SMK KAS2232，公有领域）。

## 示例、音频与运行库

- 两个歌名指草东没有派对的作品。工程保留动作触发时间和强弱数据。参考场景中的占位文字与蜡笔版的示例文字均为演示用途。请自行取得作品发布所需的歌曲、歌词及其他授权。
- 唯一随附的音频是厚颜料工具包的[合成练习曲](gang/demo/song/song.wav)，[生成脚本](gang/demo/make_song.py)和示例词一同提供，可用于试做和改编。过程截图展示创作案例。
- `gang/src/bvh.c` 附带 Windows 和 macOS 构建，安装程序也能使用本机编译器构建。去噪库 [Open Image Denoise](https://github.com/RenderKit/oidn) 和 Python 依赖在安装时另行获取，适用各自许可。选装的自动对词模型有单独的使用条件，发布前请核对所选模型及权重的授权。
