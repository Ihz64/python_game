"""
Combat Resolution System
"""
import pygame

def resolve_combat(player, enemies, boss=None, particle_system=None):
    shards_earned = 0

    # 1. Player Melee Attack vs Enemies / Boss (Each swing hits target at most ONCE)
    if player.is_attacking and player.attack_hitbox:
        for enemy in enemies:
            if enemy.alive and id(enemy) not in player.hit_targets and player.attack_hitbox.colliderect(enemy.rect):
                player.hit_targets.add(id(enemy))
                dmg = player.attack_power
                killed = enemy.take_damage(dmg)
                if particle_system:
                    particle_system.spawn_damage_number(enemy.rect.centerx, enemy.rect.top, dmg, is_critical=(player.attack_combo == 2))
                    particle_system.spawn_sparks(enemy.rect.centerx, enemy.rect.centery, count=10)
                if killed:
                    shards_earned += 15

        if boss and boss.alive and id(boss) not in player.hit_targets and player.attack_hitbox.colliderect(boss.rect):
            player.hit_targets.add(id(boss))
            dmg = player.attack_power
            boss.take_damage(dmg)
            if particle_system:
                particle_system.spawn_damage_number(boss.rect.centerx, boss.rect.top, dmg, is_critical=True)

    # 2. Player Projectiles vs Enemies / Boss
    for p in player.projectiles:
        if not p.alive:
            continue
        for enemy in enemies:
            if enemy.alive and p.rect.colliderect(enemy.rect):
                p.alive = False
                dmg = p.damage
                killed = enemy.take_damage(dmg)
                if particle_system:
                    particle_system.spawn_damage_number(enemy.rect.centerx, enemy.rect.top, dmg)
                if killed:
                    shards_earned += 15
                break
        if boss and boss.alive and p.alive and p.rect.colliderect(boss.rect):
            p.alive = False
            dmg = p.damage
            boss.take_damage(dmg)
            if particle_system:
                particle_system.spawn_damage_number(boss.rect.centerx, boss.rect.top, dmg)

    # 3. Enemy Body Contact vs Player
    for enemy in enemies:
        if enemy.alive and enemy.rect.colliderect(player.rect):
            if player.take_damage(15):
                if particle_system:
                    particle_system.spawn_damage_number(player.rect.centerx, player.rect.top, 15)

    # 4. Enemy Projectiles vs Player
    for enemy in enemies:
        for p in enemy.projectiles:
            if p.alive and p.rect.colliderect(player.rect):
                p.alive = False
                if player.take_damage(p.damage):
                    if particle_system:
                        particle_system.spawn_damage_number(player.rect.centerx, player.rect.top, p.damage)

    # 5. Boss Projectiles vs Player
    if boss and boss.alive:
        for p in boss.projectiles:
            if p.alive and p.rect.colliderect(player.rect):
                p.alive = False
                if player.take_damage(p.damage):
                    if particle_system:
                        particle_system.spawn_damage_number(player.rect.centerx, player.rect.top, p.damage)
        if boss.rect.colliderect(player.rect):
            if player.take_damage(25):
                if particle_system:
                    particle_system.spawn_damage_number(player.rect.centerx, player.rect.top, 25)

    player.shards += shards_earned
    return shards_earned
