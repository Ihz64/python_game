"""
Unit Tests for Audio Manager
"""
import pytest
from src.systems.audio_manager import AudioManager

def test_audio_manager_singleton_and_volume():
    audio1 = AudioManager()
    audio2 = AudioManager()
    assert audio1 is audio2

    audio1.set_volume(0.5, 0.4)
    assert audio1.sfx_volume == 0.5
    assert audio1.music_volume == 0.4

def test_audio_play_sfx_safe_execution():
    audio = AudioManager()
    audio.play_sfx("unknown_sfx_key")
    audio.play_sfx("jump")
