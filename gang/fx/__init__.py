# -*- coding: utf-8 -*-
"""八个效果。时间线（film.py）里 from fx import * 就能用：
    rim    一圈人绕着缸口跑，跳下去          heads  一颗头挨一下鼓换一颗
    splash 字从颜料里溅起来                  wind   脸被风吹走，笔触落成字
    table  一桌菜变成骷髅                    wall   把字从墙上砸出去，最后整面墙飞开
    sea    字从海里站起来，被风吹远          whirl  水流把字写成一圈，镜头一直退
每个效果都是 名字(从第几秒, 到第几秒, 字, 各种可以改的)。字不给，就用这一段唱的字"""
from .base import *
from .rim import rim
from .heads import heads
from .splash import splash
from .wind import wind
from .table import table
from .wall import wall
from .sea import sea
from .whirl import whirl
import kit as _kit
S = _kit.begin()      # 时间线上的镜头都登记在这里
