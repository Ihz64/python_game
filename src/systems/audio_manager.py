"""
Audio Manager for Sound FX and Music Playback
"""
import os
import pygame
import config

class AudioManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.initialized = False
        return cls._instance

    def __init__(self):
        if self.initialized:
            return
        self.sounds = {}
        self.music_volume = 0.8
        self.sfx_volume = 0.8
        self.audio_available = False
        self.current_bgm = None
        self.init_audio()
        self.initialized = True

    def init_audio(self):
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init()
            self.audio_available = True
            self.load_sfx()
        except Exception as e:
            print(f"Audio device not available: {e}")
            self.audio_available = False

    def load_sfx(self):
        if not self.audio_available:
            return
        sfx_files = {
            "jump": "sfx_jump.wav",
            "dash": "sfx_dash.wav",
            "attack": "sfx_attack.wav",
            "shoot": "sfx_shoot.wav",
            "hit": "sfx_hit.wav",
            "shard": "sfx_shard.wav",
            "click": "sfx_click.wav",
            "laser": "sfx_laser.wav",
        }
        for key, fname in sfx_files.items():
            path = os.path.join(config.AUDIO_DIR, fname)
            if os.path.exists(path):
                try:
                    snd = pygame.mixer.Sound(path)
                    snd.set_volume(self.sfx_volume)
                    self.sounds[key] = snd
                except Exception:
                    pass

    def play_sfx(self, key):
        if self.audio_available and key in self.sounds:
            try:
                self.sounds[key].play()
            except Exception:
                pass

    def play_bgm(self, filename):
        if not self.audio_available:
            return
        path = os.path.join(config.AUDIO_DIR, filename)
        if os.path.exists(path) and self.current_bgm != filename:
            try:
                pygame.mixer.music.load(path)
                pygame.mixer.music.set_volume(self.music_volume)
                pygame.mixer.music.play(-1)
                self.current_bgm = filename
            except Exception:
                pass

    def set_volume(self, sfx_vol, music_vol):
        self.sfx_volume = max(0.0, min(1.0, sfx_vol))
        self.music_volume = max(0.0, min(1.0, music_vol))
        for snd in self.sounds.values():
            snd.set_volume(self.sfx_volume)
        if self.audio_available:
            try:
                pygame.mixer.music.set_volume(self.music_volume)
            except Exception:
                pass
