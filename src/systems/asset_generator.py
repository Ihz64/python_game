"""
Procedural Asset Generator for Shadows of Aetheria
Generates sprite sheets, tilesets, background layers, particles, and UI elements.
"""
import os
import pygame
import config

def ensure_assets_generated():
    os.makedirs(config.SPRITES_DIR, exist_ok=True)
    os.makedirs(config.FONTS_DIR, exist_ok=True)

    generate_player_spritesheet()
    generate_enemy_spritesheets()
    generate_boss_spritesheet()
    generate_tileset_spritesheet()
    generate_particle_spritesheet()
    generate_ui_assets()

def generate_player_spritesheet():
    width = 32 * 8
    height = 32 * 6
    surface = pygame.Surface((width, height), pygame.SRCALPHA)

    body_col = (0, 210, 255)
    cloak_col = (40, 50, 90)
    skin_col = (255, 218, 185)
    sword_col = (230, 240, 255)
    glow_col = (0, 255, 255, 150)

    def draw_hero(x_off, y_off, frame_idx, anim_type):
        pygame.draw.rect(surface, skin_col, (x_off + 11, y_off + 6, 10, 8))
        pygame.draw.rect(surface, body_col, (x_off + 9, y_off + 4, 14, 5))
        pygame.draw.rect(surface, (255, 255, 255), (x_off + 17, y_off + 8, 3, 2))
        pygame.draw.rect(surface, cloak_col, (x_off + 10, y_off + 14, 12, 10))
        pygame.draw.rect(surface, body_col, (x_off + 12, y_off + 15, 8, 6))

        if anim_type == "run":
            leg_offset = (frame_idx % 2) * 2 - 1
            pygame.draw.rect(surface, body_col, (x_off + 10 + leg_offset, y_off + 24, 5, 8))
            pygame.draw.rect(surface, body_col, (x_off + 17 - leg_offset, y_off + 24, 5, 8))
        elif anim_type == "jump":
            pygame.draw.rect(surface, body_col, (x_off + 9, y_off + 22, 6, 6))
            pygame.draw.rect(surface, body_col, (x_off + 17, y_off + 22, 6, 6))
        elif anim_type == "dash":
            pygame.draw.rect(surface, body_col, (x_off + 6, y_off + 16, 18, 12))
            pygame.draw.line(surface, glow_col, (x_off, y_off + 16), (x_off + 10, y_off + 16), 3)
        elif anim_type == "attack":
            pygame.draw.rect(surface, body_col, (x_off + 11, y_off + 24, 5, 8))
            pygame.draw.rect(surface, body_col, (x_off + 16, y_off + 24, 5, 8))
            arc_x = x_off + 20 + frame_idx * 2
            pygame.draw.line(surface, sword_col, (x_off + 16, y_off + 12), (arc_x, y_off + 6 + frame_idx * 4), 3)
            pygame.draw.circle(surface, (0, 220, 255), (arc_x, y_off + 12), 4)
        else:
            idle_bob = 1 if frame_idx % 2 == 1 else 0
            pygame.draw.rect(surface, body_col, (x_off + 11, y_off + 24 + idle_bob, 4, 8 - idle_bob))
            pygame.draw.rect(surface, body_col, (x_off + 17, y_off + 24 + idle_bob, 4, 8 - idle_bob))

    for i in range(4): draw_hero(i * 32, 0, i, "idle")
    for i in range(6): draw_hero(i * 32, 32, i, "run")
    for i in range(2): draw_hero(i * 32, 64, i, "jump")
    for i in range(2): draw_hero(i * 32, 96, i, "dash")
    for i in range(4): draw_hero(i * 32, 128, i, "attack")
    for i in range(2): draw_hero(i * 32, 160, i, "hit")

    filepath = os.path.join(config.SPRITES_DIR, "player_sheet.png")
    pygame.image.save(surface, filepath)

def generate_enemy_spritesheets():
    surface = pygame.Surface((128, 96), pygame.SRCALPHA)
    for i in range(4):
        x = i * 32
        pygame.draw.ellipse(surface, (220, 40, 60), (x + 6, 12, 20, 14))
        pygame.draw.circle(surface, (255, 200, 0), (x + 22, 16), 3)
        leg_stagger = (i % 2) * 2
        pygame.draw.line(surface, (150, 30, 40), (x + 8, 26), (x + 4, 30 - leg_stagger), 2)
        pygame.draw.line(surface, (150, 30, 40), (x + 16, 26), (x + 16, 30 + leg_stagger), 2)
        pygame.draw.line(surface, (150, 30, 40), (x + 24, 26), (x + 28, 30 - leg_stagger), 2)

    for i in range(4):
        x = i * 32
        pygame.draw.circle(surface, (255, 140, 0), (x + 16, 48), 10)
        pygame.draw.circle(surface, (255, 230, 100), (x + 16, 48), 5)
        wing_off = (i % 2) * 3
        pygame.draw.line(surface, (200, 200, 255), (x + 4 - wing_off, 40), (x + 28 + wing_off, 40), 2)

    for i in range(4):
        x = i * 32
        pygame.draw.rect(surface, (70, 80, 95), (x + 8, 78, 16, 18))
        pygame.draw.rect(surface, (40, 50, 65), (x + 6, 90, 20, 6))
        pygame.draw.circle(surface, (255, 0, 50), (x + 16, 84), 4)

    filepath = os.path.join(config.SPRITES_DIR, "enemies_sheet.png")
    pygame.image.save(surface, filepath)

def generate_boss_spritesheet():
    surface = pygame.Surface((384, 96), pygame.SRCALPHA)
    for i in range(4):
        x = i * 96
        pygame.draw.circle(surface, (100, 0, 200, 100), (x + 48, 48), 42)
        armor_col = (180, 50, 220) if i < 3 else (255, 30, 30)
        pygame.draw.polygon(surface, armor_col, [(x + 48, 10), (x + 80, 48), (x + 48, 86), (x + 16, 48)])
        core_col = (0, 255, 255) if i < 3 else (255, 255, 0)
        pygame.draw.circle(surface, core_col, (x + 48, 48), 16)
        pygame.draw.circle(surface, (255, 255, 255), (x + 48, 48), 8)

    filepath = os.path.join(config.SPRITES_DIR, "boss_sheet.png")
    pygame.image.save(surface, filepath)

def generate_tileset_spritesheet():
    surface = pygame.Surface((320, 32), pygame.SRCALPHA)
    pygame.draw.rect(surface, (40, 60, 90), (32, 0, 32, 32))
    pygame.draw.rect(surface, (0, 180, 240), (32, 0, 32, 4))
    pygame.draw.rect(surface, (60, 30, 80), (64, 0, 32, 32))
    pygame.draw.rect(surface, (50, 20, 20), (96, 0, 32, 32))
    pygame.draw.rect(surface, (30, 30, 45), (128, 0, 32, 32))
    for k in range(4):
        pygame.draw.polygon(surface, (200, 200, 210), [(160 + k*8, 32), (160 + k*8 + 4, 12), (160 + k*8 + 8, 32)])
    pygame.draw.rect(surface, (0, 230, 120), (192, 8, 32, 24))
    pygame.draw.polygon(surface, (255, 215, 0), [(240, 6), (250, 16), (240, 26), (230, 16)])
    pygame.draw.rect(surface, (100, 110, 130), (264, 8, 16, 24))
    pygame.draw.ellipse(surface, (0, 255, 200), (292, 2, 24, 28), 3)

    filepath = os.path.join(config.SPRITES_DIR, "tileset.png")
    pygame.image.save(surface, filepath)

def generate_particle_spritesheet():
    surface = pygame.Surface((64, 32), pygame.SRCALPHA)
    pygame.draw.circle(surface, (255, 255, 255), (8, 8), 6)
    pygame.draw.circle(surface, (0, 210, 255), (24, 8), 6)
    filepath = os.path.join(config.SPRITES_DIR, "particles.png")
    pygame.image.save(surface, filepath)

def generate_ui_assets():
    surface = pygame.Surface((128, 64), pygame.SRCALPHA)
    pygame.draw.circle(surface, (230, 40, 50), (16, 16), 10)
    filepath = os.path.join(config.SPRITES_DIR, "ui_icons.png")
    pygame.image.save(surface, filepath)
