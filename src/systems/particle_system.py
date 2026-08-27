"""
Visual Particle Effect System & Damage Number Popups
"""
import pygame
import random
import config

class Particle:
    def __init__(self, x, y, vx, vy, color, size, lifetime):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.color = color
        self.size = size
        self.lifetime = lifetime
        self.max_lifetime = lifetime

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.lifetime -= 1

    def render(self, screen, camera_x=0, camera_y=0):
        if self.lifetime <= 0:
            return
        draw_x = int(self.x - camera_x)
        draw_y = int(self.y - camera_y)
        alpha_scale = max(0.0, self.lifetime / self.max_lifetime)
        current_size = max(1, int(self.size * alpha_scale))
        pygame.draw.circle(screen, self.color, (draw_x, draw_y), current_size)

class FloatingText:
    def __init__(self, x, y, text, color=(255, 255, 100), font=None):
        self.x = x
        self.y = y
        self.text = str(text)
        self.color = color
        self.vy = -1.2
        self.lifetime = 30
        self.max_lifetime = 30
        self.font = font

    def update(self):
        self.y += self.vy
        self.lifetime -= 1

    def render(self, screen, camera_x=0, camera_y=0):
        if self.lifetime <= 0 or not self.font:
            return
        draw_x = int(self.x - camera_x)
        draw_y = int(self.y - camera_y)
        txt_surf = self.font.render(self.text, True, self.color)
        screen.blit(txt_surf, (draw_x, draw_y))

class ParticleSystem:
    def __init__(self):
        self.particles = []
        self.floating_texts = []
        self.font = None
        if pygame.font.get_init():
            self.font = pygame.font.SysFont("Arial", 18, bold=True)

    def spawn_damage_number(self, x, y, damage, is_critical=False):
        color = (255, 50, 50) if not is_critical else (255, 215, 0)
        prefix = f"-{damage}" if not is_critical else f"CRIT -{damage}!"
        self.floating_texts.append(FloatingText(x, y, prefix, color, self.font))

    def spawn_dust(self, x, y, count=8):
        for _ in range(count):
            vx = random.uniform(-1.5, 1.5)
            vy = random.uniform(-1.0, -0.2)
            self.particles.append(Particle(x, y, vx, vy, (200, 210, 230), random.randint(2, 4), random.randint(10, 20)))

    def spawn_sparks(self, x, y, color=config.COLOR_ACCENT, count=12):
        for _ in range(count):
            vx = random.uniform(-3.5, 3.5)
            vy = random.uniform(-3.5, 3.5)
            self.particles.append(Particle(x, y, vx, vy, color, random.randint(2, 5), random.randint(12, 25)))

    def spawn_explosion(self, x, y, count=20):
        colors = [(255, 60, 60), (255, 160, 0), (255, 230, 100)]
        for _ in range(count):
            vx = random.uniform(-4.0, 4.0)
            vy = random.uniform(-4.0, 4.0)
            c = random.choice(colors)
            self.particles.append(Particle(x, y, vx, vy, c, random.randint(3, 7), random.randint(15, 30)))

    def update(self):
        for p in self.particles:
            p.update()
        self.particles = [p for p in self.particles if p.lifetime > 0]

        for ft in self.floating_texts:
            ft.update()
        self.floating_texts = [ft for ft in self.floating_texts if ft.lifetime > 0]

    def render(self, screen, camera_x=0, camera_y=0):
        for p in self.particles:
            p.render(screen, camera_x, camera_y)
        for ft in self.floating_texts:
            ft.render(screen, camera_x, camera_y)
