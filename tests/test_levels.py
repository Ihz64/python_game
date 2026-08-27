"""
Unit Tests for Level Manager and Progression
"""
import pytest
from src.entities.player import Player
from src.levels.level_manager import LevelManager

def test_level_loading_and_spawn():
    lm = LevelManager()
    spawn_pos = lm.load_level(0)

    assert spawn_pos == (100, 300)
    assert lm.tilemap is not None
    assert len(lm.enemies) > 0
    assert len(lm.collectibles) > 0

def test_level_progression_exit():
    lm = LevelManager()
    lm.load_level(0)

    player = Player(100, 100)
    assert lm.is_exit_reached(player.rect) is False

    player.rect.x = lm.exit_rect.x
    player.rect.y = lm.exit_rect.y
    assert lm.is_exit_reached(player.rect) is True
