# player/video_player.py

import os
import time
import ctypes.util
import sys

from config import CACHE_FILE

# ✅ Spécifie le chemin complet vers libvlc.dll
VLC_DLL_PATH = r"C:\Program Files\VideoLAN\VLC\libvlc.dll"


# ✅ Charge la DLL manuellement
ctypes.CDLL(VLC_DLL_PATH)

# 🔄 Maintenant, on peut importer vlc
import vlc

def play_video():
    print("⏳ En attente que le cache soit prêt...")
    while not os.path.exists(CACHE_FILE) or os.path.getsize(CACHE_FILE) < 1024 * 500:
        time.sleep(1)

    print("▶️ Lecture de la vidéo depuis le cache...")
    player = vlc.MediaPlayer(CACHE_FILE)
    player.play()

    while player.is_playing():
        time.sleep(1)
