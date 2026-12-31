# -*- coding: utf-8 -*-
"""自带例子的时间线。你自己的片子就照这个写在 mine/film.py 里：一行一个镜头，头尾要接上，时间都落在小节线和鼓上"""
from fx import *
B = list(C.bars); B = [0.] + B[1:]; Q = 60 / 128      # B[i]：第 i 小节从第几秒开始；Q：一拍多长
END = 38.4

# 压着：黑地白字，一个字站上来一个人，最后一起往里跳
rim(0, B[2] - .28, jump=B[1] + 3 * Q)
# 跳进去，溅起来第一个字
splash(B[2] - .28, B[4], cols=RED_)
# 每一下军鼓换一颗头，头发一直甩
heads(B[4], B[6], names=['lion_head', 'skull2', 'Television_01', 'horned', 'david', 'bull_head', 'grotesque'])
# 忽然安静：风把脸吹走，落成字
wind(B[6], B[8])
# 一桌菜，第 11 小节的头一下变成骷髅
table(B[8], B[11], turn_=B[10])
# 往墙上砸，砸完最后一个字停一口气，第 15 小节整面墙飞开
wall(B[11], B[15] + Q, open_=B[14])
# 外面是海
sea(B[15] + Q, B[17], let_go=B[17] - .55)
# 水流把最后一句写成一圈，镜头退到看见缸沿
whirl(B[17], END)

# 转场：颜料扑到镜头上，淌下去，底下已经是另一个地方。只在换地方的时候用
wash(B[8], RED_)
wash(B[17], BLUE_)
