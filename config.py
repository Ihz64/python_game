"""
Central Configuration & Constants for Shadows of Aetheria
"""
import os
import pygame

# Display Settings
SCREEN_WIDTH = 1024
SCREEN_HEIGHT = 576
FPS = 60
TITLE = "Shadows of Aetheria"

# Tile Settings
TILE_SIZE = 32

# Colors (RGB)
COLOR_BG = (15, 15, 26)
COLOR_TEXT = (240, 240, 250)
COLOR_ACCENT = (0, 210, 255)
COLOR_HEALTH = (220, 50, 50)
COLOR_ENERGY = (50, 180, 255)
COLOR_SHARD = (255, 215, 0)
COLOR_DARK_PANEL = (25, 25, 40, 220)

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
SPRITES_DIR = os.path.join(ASSETS_DIR, "sprites")
AUDIO_DIR = os.path.join(ASSETS_DIR, "audio")
FONTS_DIR = os.path.join(ASSETS_DIR, "fonts")
SAVE_FILE = os.path.join(BASE_DIR, "savegame.json")

# Physics & Player Controls
GRAVITY = 0.6
TERMINAL_VELOCITY = 12.0
PLAYER_SPEED = 4.0
PLAYER_JUMP_FORCE = -11.5
PLAYER_DASH_SPEED = 10.0
PLAYER_DASH_DURATION = 12  # frames
PLAYER_DASH_COOLDOWN = 45  # frames

# Key Bindings (Pygame Key Constants)
KEY_LEFT = pygame.K_a
KEY_RIGHT = pygame.K_d
KEY_JUMP = pygame.K_SPACE
KEY_DASH = pygame.K_LSHIFT
KEY_ATTACK = pygame.K_j
KEY_SHOOT = pygame.K_k
KEY_INTERACT = pygame.K_e
KEY_PAUSE = pygame.K_ESCAPE
