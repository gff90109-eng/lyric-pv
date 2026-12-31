# -*- coding: utf-8 -*-
import os
def ffmpeg():
    """PV_FFMPEG 指定的，或者 imageio-ffmpeg 自带的，或者系统里的"""
    if os.environ.get('PV_FFMPEG'): return os.environ['PV_FFMPEG']
    try: import imageio_ffmpeg; return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception: return 'ffmpeg'
