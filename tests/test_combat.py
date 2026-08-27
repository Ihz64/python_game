"""
Unit Tests for Combat and Enemy System
"""
import pytest
import pygame
from src.entities.player import Player
from src.entities.enemy import Enemy
from src.systems.combat import resolve_combat

def test_enemy_take_damage_and_death():
    enemy = Enemy(100, 100, hp=30, enemy_type="crawler")
    assert enemy.alive is True

    killed = enemy.take_damage(20)
    assert killed is False
    assert enemy.hp == 10
    assert enemy.alive is True

    killed = enemy.take_damage(15)
    assert killed is True
    assert enemy.alive is False

def test_player_melee_hits_enemy():
    player = Player(100, 100)
    enemy = Enemy(120, 100, hp=30)
    enemies = [enemy]

    player.attack()
    shards = resolve_combat(player, enemies)

    assert enemy.hp < 30

def test_player_projectile_hits_enemy():
    player = Player(100, 100)
    player.shoot()

    enemy = Enemy(130, 100, hp=30)
    enemies = [enemy]

    for p in player.projectiles:
        p.rect.x = 130

    resolve_combat(player, enemies)
    assert enemy.hp < 30
    assert len([p for p in player.projectiles if p.alive]) == 0
