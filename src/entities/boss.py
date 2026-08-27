"""
Aether Guardian Boss Entity (Multi-Phase)
"""
import pygame
import math
import random
import config
from src.entities.projectile import Projectile

class AetherGuardian:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 80, 80)
        self.max_hp = 300
        self.hp = 300
        self.phase = 1
        self.alive = True
        self.attack_timer = 0
        self.projectiles = []

    def take_damage(self, amount):
        if not self.alive:
            return False
        self.hp -= amount

        hp_pct = self.hp / self.max_hp
        if hp_pct <= 0.33:
            self.phase = 3
        elif hp_pct <= 0.66:
            self.phase = 2

        if self.hp <= 0:
            self.hp = 0
            self.alive = False
            return True
        return False

    def update(self, player, level_manager=None):
        if not self.alive:
            return

        self.attack_timer += 1

        if self.phase == 1:
            if self.attack_timer % 90 == 0:
                self.fire_spread(player, count=3)
        elif self.phase == 2:
            if self.attack_timer % 120 == 0:
                self.fire_spread(player, count=5)
            if self.attack_timer % 240 == 0 and level_manager:
                from src.entities.enemy import Enemy
                minion = Enemy(self.rect.centerx + random.randint(-60, 60), self.rect.bottom, enemy_type="crawler")
                level_manager.enemies.append(minion)
        elif self.phase == 3:
            if self.attack_timer % 40 == 0:
                self.fire_radial_burst(count=8)

        for p in self.projectiles:
            p.update()
        self.projectiles = [p for p in self.projectiles if p.alive]

    def fire_spread(self, player, count=3):
        angle_base = math.atan2(player.rect.centery - self.rect.centery, player.rect.centerx - self.rect.centerx)
        spread = 0.3
        for i in range(count):
            angle = angle_base + (i - count // 2) * spread
            vx = math.cos(angle) * 6
            vy = math.sin(angle) * 6
            self.projectiles.append(Projectile(self.rect.centerx, self.rect.centery, vx, vy, is_player=False, damage=12))

    def fire_radial_burst(self, count=8):
        for i in range(count):
            angle = (2 * math.pi / count) * i
            vx = math.cos(angle) * 5
            vy = math.sin(angle) * 5
            self.projectiles.append(Projectile(self.rect.centerx, self.rect.centery, vx, vy, is_player=False, damage=10))

    def render(self, screen, camera_x=0, camera_y=0):
        if not self.alive:
            return
        draw_x = self.rect.x - camera_x
        draw_y = self.rect.y - camera_y

        color = (180, 50, 220) if self.phase < 3 else (255, 30, 30)
        pygame.draw.rect(screen, color, (draw_x, draw_y, self.rect.width, self.rect.height))
        core_col = (0, 255, 255) if self.phase == 1 else ((255, 255, 0) if self.phase == 2 else (255, 0, 0))
        pygame.draw.circle(screen, core_col, (draw_x + 40, draw_y + 40), 18)

        bar_w = 400
        bar_x = (config.SCREEN_WIDTH - bar_w) // 2
        bar_y = 20
        pygame.draw.rect(screen, (40, 10, 10), (bar_x, bar_y, bar_w, 16))
        hp_pct = max(0.0, self.hp / self.max_hp)
        pygame.draw.rect(screen, (220, 40, 40), (bar_x, bar_y, int(bar_w * hp_pct), 16))
        pygame.draw.rect(screen, (255, 255, 255), (bar_x, bar_y, bar_w, 16), 2)

        for p in self.projectiles:
            p.render(screen, camera_x, camera_y)
