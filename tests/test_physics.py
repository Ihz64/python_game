"""
Unit Tests for Tilemap Physics Collisions
"""
import pytest
import pygame
from src.entities.player import Player
from src.levels.tilemap import Tilemap

def test_tilemap_solid_collision():
    tilemap = Tilemap(10, 10, tile_size=32)
    for x in range(10):
        tilemap.set_tile(x, 5, 1)

    player = Player(32, 32*4)
    keys = {k: False for k in range(500)}

    for _ in range(15):
        player.update(keys, tilemap)

    assert player.rect.bottom == 160
    assert player.on_ground is True

def test_hazard_collision():
    tilemap = Tilemap(10, 10, tile_size=32)
    tilemap.set_tile(3, 3, 5)

    test_rect = pygame.Rect(3*32, 3*32, 32, 32)
    assert tilemap.check_hazard_collision(test_rect) is True

    safe_rect = pygame.Rect(0, 0, 32, 32)
    assert tilemap.check_hazard_collision(safe_rect) is False
