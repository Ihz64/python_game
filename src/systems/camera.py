"""
Camera System with Screen Shake & Parallax Layers
"""
import pygame
import random
import config

class Camera:
    def __init__(self, width, height):
        self.x = 0.0
        self.y = 0.0
        self.world_width = width * config.TILE_SIZE
        self.world_height = height * config.TILE_SIZE
        self.shake_intensity = 0.0
        self.shake_duration = 0

    def trigger_shake(self, intensity=6.0, duration=15):
        self.shake_intensity = intensity
        self.shake_duration = duration

    def update(self, target_rect):
        target_x = target_rect.centerx - config.SCREEN_WIDTH // 2
        target_y = target_rect.centery - config.SCREEN_HEIGHT // 2

        max_x = max(0, self.world_width - config.SCREEN_WIDTH)
        max_y = max(0, self.world_height - config.SCREEN_HEIGHT)

        desired_x = max(0, min(target_x, max_x))
        desired_y = max(0, min(target_y, max_y))

        self.x += (desired_x - self.x) * 0.1
        self.y += (desired_y - self.y) * 0.1

        if self.shake_duration > 0:
            self.shake_duration -= 1
        else:
            self.shake_intensity = 0.0

    def get_render_offset(self):
        shake_x = random.uniform(-self.shake_intensity, self.shake_intensity) if self.shake_intensity > 0 else 0
        shake_y = random.uniform(-self.shake_intensity, self.shake_intensity) if self.shake_intensity > 0 else 0
        return int(self.x + shake_x), int(self.y + shake_y)

    def render_parallax_background(self, screen, theme="outpost"):
        off_x, _ = self.get_render_offset()
        bg_offset = (off_x * 0.3) % config.SCREEN_WIDTH

        if theme == "crystal":
            bg_col = (20, 10, 35)
            mountain_col = (45, 25, 70)
        elif theme == "molten":
            bg_col = (30, 10, 10)
            mountain_col = (70, 25, 20)
        elif theme == "citadel":
            bg_col = (15, 15, 25)
            mountain_col = (40, 40, 60)
        else:
            bg_col = (15, 20, 35)
            mountain_col = (35, 50, 80)

        screen.fill(bg_col)

        points1 = [(0 - bg_offset, 576), (150 - bg_offset, 350), (300 - bg_offset, 576)]
        points2 = [(300 - bg_offset, 576), (500 - bg_offset, 300), (700 - bg_offset, 576)]
        points3 = [(700 - bg_offset, 576), (900 - bg_offset, 380), (1100 - bg_offset, 576)]
        points4 = [(1100 - bg_offset, 576), (1300 - bg_offset, 320), (1500 - bg_offset, 576)]

        for pts in [points1, points2, points3, points4]:
            pygame.draw.polygon(screen, mountain_col, pts)
