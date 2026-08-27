"""
Enemy Entities & AI Logic
"""
import pygame
import math
import config
from src.entities.projectile import Projectile

class Enemy:
    def __init__(self, x, y, width=28, height=28, hp=50, enemy_type="crawler"):
        self.rect = pygame.Rect(x, y, width, height)
        self.max_hp = hp
        self.hp = hp
        self.enemy_type = enemy_type
        self.alive = True
        self.vx = 0.0
        self.vy = 0.0
        self.facing_right = True
        self.shoot_cooldown = 0
        self.projectiles = []

    def take_damage(self, amount):
        self.hp -= amount
        if self.hp <= 0:
            self.alive = False
            return True
        return False

    def update(self, player, tilemap=None):
        if not self.alive:
            return

        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= 1

        if self.enemy_type == "crawler":
            self.update_crawler(tilemap)
        elif self.enemy_type == "drone":
            self.update_drone(player)
        elif self.enemy_type == "sentry":
            self.update_sentry(player)

        for p in self.projectiles:
            p.update(tilemap)
        self.projectiles = [p for p in self.projectiles if p.alive]

    def update_crawler(self, tilemap):
        speed = 1.5
        self.vx = speed if self.facing_right else -speed
        self.vy = min(self.vy + config.GRAVITY, config.TERMINAL_VELOCITY)

        if tilemap:
            self.rect.x += int(self.vx)
            for block in tilemap.get_solid_rects_around(self.rect):
                if self.rect.colliderect(block):
                    if self.vx > 0:
                        self.rect.right = block.left
                        self.facing_right = False
                    elif self.vx < 0:
                        self.rect.left = block.right
                        self.facing_right = True

            check_x = self.rect.right + 2 if self.facing_right else self.rect.left - 2
            check_y = self.rect.bottom + 2
            tile_at_foot = tilemap.get_tile(int(check_x // tilemap.tile_size), int(check_y // tilemap.tile_size))
            if tile_at_foot == 0:
                self.facing_right = not self.facing_right

            self.rect.y += int(self.vy)
            for block in tilemap.get_solid_rects_around(self.rect):
                if self.rect.colliderect(block):
                    if self.vy > 0:
                        self.rect.bottom = block.top
                        self.vy = 0

    def update_drone(self, player):
        dist_x = player.rect.centerx - self.rect.centerx
        dist_y = (player.rect.centery - 80) - self.rect.centery
        dist = math.hypot(dist_x, dist_y)

        if dist > 10:
            self.rect.x += int((dist_x / dist) * 2)
            self.rect.y += int((dist_y / dist) * 2)

        if dist < 250 and self.shoot_cooldown <= 0:
            self.shoot_cooldown = 90
            angle = math.atan2(player.rect.centery - self.rect.centery, player.rect.centerx - self.rect.centerx)
            p_vx = math.cos(angle) * 6
            p_vy = math.sin(angle) * 6
            self.projectiles.append(Projectile(self.rect.centerx, self.rect.centery, p_vx, p_vy, is_player=False, damage=10))

    def update_sentry(self, player):
        dist_x = player.rect.centerx - self.rect.centerx
        dist_y = player.rect.centery - self.rect.centery
        dist = math.hypot(dist_x, dist_y)

        if dist < 300 and self.shoot_cooldown <= 0:
            self.shoot_cooldown = 75
            angle = math.atan2(dist_y, dist_x)
            p_vx = math.cos(angle) * 7
            p_vy = math.sin(angle) * 7
            self.projectiles.append(Projectile(self.rect.centerx, self.rect.centery, p_vx, p_vy, is_player=False, damage=12))

    def render(self, screen, camera_x=0, camera_y=0):
        if not self.alive:
            return
        draw_x = self.rect.x - camera_x
        draw_y = self.rect.y - camera_y

        if self.enemy_type == "crawler":
            pygame.draw.rect(screen, (220, 40, 60), (draw_x, draw_y, self.rect.width, self.rect.height))
            eye_x = draw_x + 20 if self.facing_right else draw_x + 4
            pygame.draw.circle(screen, (255, 200, 0), (eye_x, draw_y + 8), 3)
        elif self.enemy_type == "drone":
            pygame.draw.ellipse(screen, (255, 140, 0), (draw_x, draw_y, self.rect.width, self.rect.height))
            pygame.draw.circle(screen, (255, 230, 100), (draw_x + 14, draw_y + 14), 5)
        elif self.enemy_type == "sentry":
            pygame.draw.rect(screen, (70, 80, 95), (draw_x, draw_y, self.rect.width, self.rect.height))
            pygame.draw.circle(screen, (255, 0, 50), (draw_x + 14, draw_y + 10), 4)

        if self.hp < self.max_hp:
            hp_pct = max(0.0, self.hp / self.max_hp)
            pygame.draw.rect(screen, (50, 0, 0), (draw_x, draw_y - 8, self.rect.width, 4))
            pygame.draw.rect(screen, (255, 50, 50), (draw_x, draw_y - 8, int(self.rect.width * hp_pct), 4))

        for p in self.projectiles:
            p.render(screen, camera_x, camera_y)
