"""
Projectile Entity for Player Energy Blasts and Enemy Fire
"""
import pygame

class Projectile:
    def __init__(self, x, y, dx, dy, is_player=True, damage=15):
        self.rect = pygame.Rect(x, y, 12, 12)
        self.dx = dx
        self.dy = dy
        self.is_player = is_player
        self.damage = damage
        self.alive = True
        self.lifetime = 120

    def update(self, tilemap=None):
        self.rect.x += int(self.dx)
        self.rect.y += int(self.dy)
        self.lifetime -= 1
        if self.lifetime <= 0:
            self.alive = False

        if tilemap:
            for solid in tilemap.get_solid_rects_around(self.rect):
                if self.rect.colliderect(solid):
                    self.alive = False
                    break

    def render(self, screen, camera_x=0, camera_y=0):
        if not self.alive:
            return
        draw_x = self.rect.x - camera_x
        draw_y = self.rect.y - camera_y
        color = (0, 230, 255) if self.is_player else (255, 60, 60)
        pygame.draw.circle(screen, color, (draw_x + 6, draw_y + 6), 6)
        pygame.draw.circle(screen, (255, 255, 255), (draw_x + 6, draw_y + 6), 3)
