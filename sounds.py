from pygame import mixer

def load_sounsd(keys):
    sounds = {}
    for key, filename in keys.items():
        sounds[key] = mixer.Sound(f"assets/souns/{filename}")
    return sounds