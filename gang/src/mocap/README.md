# 动作库

96 段，17,391 帧，60 fps。首批 62 段的顺序、帧和标注均保留。侧视表按 JSON 顺序排列，每行等时间隔取 14 帧，浅色为人物左侧。开合跳、拍掌和摆臂从侧面看会重叠。

## 读取

```python
from mocap import load, at
arrays, index = load()
i = index["jump_fwd_1"]
s = int(arrays["start"][i])
n = int(arrays["count"][i])
pose = at("jump_fwd_1", 0.7)          # 原地姿势 (22, 3)
path = arrays["root"][s:s+n]          # 相对起点的水平轨迹 (x, z)
look = arrays["look"][s:s+n]          # 头部朝向单位向量，非眼球追踪
```

- 右手系，+y 向上，+z 为初始朝前或平均行进方向，+x 为人物左方。以各人校准姿态最低足点到头顶为 1。髋中点 x、z 恒零，垂直运动留在姿势中。地面动作以最低足接触为零。还原位移时把 root 加到所有关节的 x、z，循环时每圈累加一次末帧位移。speed 是沿 +z 的有符号平均速度，单位为身高/秒。
- 关节 0–5 为髋中点、脊柱中段、上胸、颈根、头心、头顶。6–9 左肩肘腕指尖，10–13 右臂同序，14–17 左髋膝踝趾尖，18–21 右腿同序。肩接 2，髋接 0，其余沿链顺接。
- at 线性插值，非循环越界取端点。循环含重复末帧，周期为 (count−1)/60 秒。加载结果会缓存，已读取首批的进程需重新加载模块。
- source 为 CMU 试次号。source_frames_60 是去掉 T 姿势后以 60 fps 编号的闭区间，从 0 起算。events 用片内秒数。crouch、takeoff、apex、landing 为蓄力、离地、腾空高点和落地。手翻取倒立高点，鱼跃取手撑地，连跳标首个完整跳跃。hold_until 为蓄力保持结束，mouth 至 mouth_end 为就口区间，impact 为估计击中时刻或首次敲击。无瓶口、器械或碰撞传感器。

## 来源与局限

[CMU Graphics Lab](https://mocap.cs.cmu.edu/) 数据，Bruce Hahne 2010 BVH 转换。[镜像与署名说明](https://github.com/una-dinosauria/cmu-mocap/blob/09a07f54f3bbb58797325f009282d0b2048a2871/READMEFIRST.txt) · [试次索引](https://github.com/una-dinosauria/cmu-mocap/blob/09a07f54f3bbb58797325f009282d0b2048a2871/cmu-mocap-index-text.txt)

> The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.

按索引和骨架图从 166 个候选中选用 80 个试次。120 fps 正向运动学后轻滤波、降采样、投影回固定骨长，按姿势和速度匹配循环并混合接缝。已逐张检查 10 张动作表，33 个循环首尾重合，各段骨长极差相对最短值不超过 0.91%。未在成片中验看。

- 泳姿原地模拟，髋高和水平位移为零，游速由镜头指定。已校平躯干并限制脚部下探，打腿幅度有所改变。水中手臂可以低于髋部。
- 前空翻倒放后空翻，预备姿势延长保持，甩头叠加在扭腰舞上。疲步取沮丧走，迪斯科取 Twist，合掌取拜日式。攀绳与敬礼改用手臂逆运动学，受击取滑倒和受惊反应。重物为双臂搬运。指尖与脚尖是简化端点，手撑、落地和器械接触可能有少量滑动。
