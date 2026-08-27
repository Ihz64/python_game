"""
Unit Tests for Player Physics and Movement
"""
import pytest
import pygame
from src.entities.player import Player

def test_player_gravity_and_jump():
    player = Player(100, 100)
    assert player.vy == 0
    assert player.on_ground is False

    keys = {k: False for k in range(500)}
    player.update(keys)
    assert player.vy > 0

    player.on_ground = True
    jump_success = player.jump()
    assert jump_success is True
    assert player.vy < 0

def test_player_double_jump():
    player = Player(100, 100)
    player.on_ground = True
    player.jump()

    player.on_ground = False
    assert player.has_double_jumped is False

    double_jump_success = player.jump()
    assert double_jump_success is True
    assert player.has_double_jumped is True

    triple_jump_success = player.jump()
    assert triple_jump_success is False

def test_player_dash_cooldown():
    player = Player(100, 100)
    assert player.dash() is True
    assert player.is_dashing is True
    assert player.dash() is False

def test_player_take_damage_and_iframes():
    player = Player(100, 100)
    initial_hp = player.hp

    damaged = player.take_damage(20)
    assert damaged is True
    assert player.hp == initial_hp - 20
    assert player.invincible_timer > 0

    second_damage = player.take_damage(20)
    assert second_damage is False
    assert player.hp == initial_hp - 20
