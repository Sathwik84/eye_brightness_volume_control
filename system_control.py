# system_control.py (updated)

import screen_brightness_control as sbc
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL

def set_brightness(level):
    level = max(0, min(100, int(level)))
    sbc.set_brightness(level)

def set_volume(percent):
    """
    Sets system volume using Pycaw's scalar method (0-100%).
    More reliable than dB-based approach.
    """
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    volume = cast(interface, POINTER(IAudioEndpointVolume))
    volume.SetMasterVolumeLevelScalar(percent/100, None)  # 0.0-1.0 range
