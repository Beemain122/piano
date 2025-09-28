import os
from pygame import mixer

def load_sounds(keys):
    sounds = {}
    for key, filename in keys.items():
        path_mp3 = os.path.join("assets", "sounds", filename.replace(".wav", ".mp3"))
        path_wav = os.path.join("assets", "sounds", filename.replace(".mp3", ".wav"))

        if os.path.exists(path_mp3):
            sounds[key] = mixer.Sound(path_mp3)
        elif os.path.exists(path_wav):
            sounds[key] = mixer.Sound(path_wav)
        else:
            print(f"[WARNING] Файл для клавіші {key} не знайдено ({filename})")

    return sounds   # ← ОБОВ’ЯЗКОВО, і має бути на рівні з for, а не всередині нього!

