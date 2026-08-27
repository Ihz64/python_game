"""
Unit Tests for Save/Load System and Upgrades
"""
import os
import pytest
from src.entities.player import Player
from src.systems.save_system import SaveSystem

def test_save_and_load_game(tmp_path):
    test_save_path = str(tmp_path / "test_save.json")
    save_sys = SaveSystem(filepath=test_save_path)

    player = Player(100, 100)
    player.hp = 80
    player.max_hp = 150
    player.shards = 250
    player.attack_power = 40

    success = save_sys.save_game(player, level_idx=2, unlocked_levels=[0, 1, 2], score=500)
    assert success is True
    assert os.path.exists(test_save_path) is True

    new_player = Player(0, 0)
    loaded_data = save_sys.load_game(new_player)

    assert loaded_data is not None
    assert loaded_data["level_idx"] == 2
    assert loaded_data["score"] == 500
    assert new_player.max_hp == 150
    assert new_player.shards == 250
    assert new_player.attack_power == 40

def test_upgrade_purchases():
    player = Player(100, 100)
    player.shards = 100

    atk_cost = 50
    if player.shards >= atk_cost:
        player.shards -= atk_cost
        player.attack_power += 10

    assert player.shards == 50
    assert player.attack_power == 35
