"""
Procedural Audio & Music Generator for Shadows of Aetheria
Generates 16-bit PCM WAV audio effects and chiptune BGM loops using pure math wave functions.
"""
import os
import math
import struct
import wave
import config

SAMPLE_RATE = 22050

def ensure_audio_generated():
    os.makedirs(config.AUDIO_DIR, exist_ok=True)
    generate_sfx_jump()
    generate_sfx_dash()
    generate_sfx_attack()
    generate_sfx_shoot()
    generate_sfx_hit()
    generate_sfx_shard()
    generate_sfx_click()
    generate_sfx_boss_laser()

    generate_bgm_track("bgm_menu.wav", base_freq=220, melody=[220, 261, 329, 392, 329, 261])
    generate_bgm_track("bgm_level1.wav", base_freq=261, melody=[261, 293, 329, 349, 392, 440, 523, 440])
    generate_bgm_track("bgm_boss.wav", base_freq=146, melody=[146, 155, 174, 155, 146, 138, 146, 174])

def write_wav(filename, samples):
    filepath = os.path.join(config.AUDIO_DIR, filename)
    with wave.open(filepath, 'w') as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SAMPLE_RATE)
        packed_data = bytearray()
        for s in samples:
            val = max(-32767, min(32767, int(s * 32767)))
            packed_data.extend(struct.pack('<h', val))
        f.writeframes(packed_data)

def generate_sfx_jump():
    duration = 0.2
    num_samples = int(duration * SAMPLE_RATE)
    samples = []
    for i in range(num_samples):
        t = i / SAMPLE_RATE
        freq = 200 + t * 1200
        val = math.sin(2 * math.pi * freq * t) * (1 - t / duration)
        samples.append(val * 0.4)
    write_wav("sfx_jump.wav", samples)

def generate_sfx_dash():
    duration = 0.15
    num_samples = int(duration * SAMPLE_RATE)
    samples = []
    import random
    for i in range(num_samples):
        t = i / SAMPLE_RATE
        noise = (random.random() * 2 - 1)
        envelope = (1 - t / duration) ** 2
        samples.append(noise * envelope * 0.3)
    write_wav("sfx_dash.wav", samples)

def generate_sfx_attack():
    duration = 0.18
    num_samples = int(duration * SAMPLE_RATE)
    samples = []
    for i in range(num_samples):
        t = i / SAMPLE_RATE
        freq = 400 - t * 1500
        val = (1 if math.sin(2 * math.pi * freq * t) > 0 else -1) * (1 - t / duration)
        samples.append(val * 0.25)
    write_wav("sfx_attack.wav", samples)

def generate_sfx_shoot():
    duration = 0.25
    num_samples = int(duration * SAMPLE_RATE)
    samples = []
    for i in range(num_samples):
        t = i / SAMPLE_RATE
        freq = 800 - t * 2000
        val = math.sin(2 * math.pi * freq * t) * (1 - t / duration)
        samples.append(val * 0.3)
    write_wav("sfx_shoot.wav", samples)

def generate_sfx_hit():
    duration = 0.2
    num_samples = int(duration * SAMPLE_RATE)
    samples = []
    import random
    for i in range(num_samples):
        t = i / SAMPLE_RATE
        noise = random.random() * 2 - 1
        freq = 120 - t * 300
        low = math.sin(2 * math.pi * freq * t)
        val = (noise * 0.6 + low * 0.4) * (1 - t / duration)
        samples.append(val * 0.5)
    write_wav("sfx_hit.wav", samples)

def generate_sfx_shard():
    duration = 0.3
    num_samples = int(duration * SAMPLE_RATE)
    samples = []
    for i in range(num_samples):
        t = i / SAMPLE_RATE
        freq = 523 + t * 1200
        val = math.sin(2 * math.pi * freq * t) * math.exp(-t * 8)
        samples.append(val * 0.4)
    write_wav("sfx_shard.wav", samples)

def generate_sfx_click():
    duration = 0.05
    num_samples = int(duration * SAMPLE_RATE)
    samples = []
    for i in range(num_samples):
        t = i / SAMPLE_RATE
        val = math.sin(2 * math.pi * 800 * t) * (1 - t / duration)
        samples.append(val * 0.3)
    write_wav("sfx_click.wav", samples)

def generate_sfx_boss_laser():
    duration = 0.6
    num_samples = int(duration * SAMPLE_RATE)
    samples = []
    import random
    for i in range(num_samples):
        t = i / SAMPLE_RATE
        freq = 100 + math.sin(t * 50) * 80
        val = (1 if math.sin(2 * math.pi * freq * t) > 0 else -1) * 0.5 + (random.random() * 0.2)
        samples.append(val * 0.3)
    write_wav("sfx_laser.wav", samples)

def generate_bgm_track(filename, base_freq, melody):
    note_duration = 0.25
    total_duration = note_duration * len(melody) * 2
    num_samples = int(total_duration * SAMPLE_RATE)
    samples = []

    for i in range(num_samples):
        t = i / SAMPLE_RATE
        note_idx = int((t / note_duration)) % len(melody)
        freq = melody[note_idx]
        note_t = t % note_duration

        lead = (1 if math.sin(2 * math.pi * freq * t) > 0.2 else -1) * 0.15 * (1 - note_t / note_duration * 0.3)
        bass = math.sin(2 * math.pi * (freq / 2) * t) * 0.2
        val = lead + bass
        samples.append(val)

    write_wav(filename, samples)
