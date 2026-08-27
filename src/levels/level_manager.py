"""
Level Manager for Level Generation & Progression
"""
import pygame
import config
from src.levels.tilemap import Tilemap
from src.levels.level_data import ALL_LEVELS
from src.entities.enemy import Enemy
from src.entities.boss import AetherGuardian

class Collectible:
    def __init__(self, x, y, item_type="shard"):
        self.rect = pygame.Rect(x, y, 16, 16)
        self.item_type = item_type
        self.alive = True

    def render(self, screen, camera_x=0, camera_y=0):
        if not self.alive:
            return
        draw_x = self.rect.x - camera_x
        draw_y = self.rect.y - camera_y
        if self.item_type == "shard":
            pygame.draw.polygon(screen, config.COLOR_SHARD, [
                (draw_x + 8, draw_y), (draw_x + 16, draw_y + 8),
                (draw_x + 8, draw_y + 16), (draw_x, draw_y + 8)
            ])

class LevelManager:
    def __init__(self):
        self.current_level_idx = 0
        self.current_data = None
        self.tilemap = None
        self.enemies = []
        self.boss = None
        self.collectibles = []
        self.shrine_rect = None
        self.exit_rect = None

    def load_level(self, level_idx):
        self.current_level_idx = max(0, min(level_idx, len(ALL_LEVELS) - 1))
        data = ALL_LEVELS[self.current_level_idx]
        self.current_data = data

        self.tilemap = Tilemap(data["width"], data["height"])
        tile_id = data["tile_id"]

        floor_y = data["height"] - 2
        for x in range(data["width"]):
            self.tilemap.set_tile(x, floor_y, tile_id)
            self.tilemap.set_tile(x, floor_y + 1, tile_id)

        for i in range(1, 5):
            plat_x = i * 10
            plat_y = floor_y - 4
            for x in range(plat_x, plat_x + 6):
                if x < data["width"] - 2:
                    self.tilemap.set_tile(x, plat_y, tile_id)

        for hx, hy in data.get("hazards", []):
            tx = hx // config.TILE_SIZE
            ty = hy // config.TILE_SIZE
            self.tilemap.set_tile(tx, ty, 5 if data["theme"] != "molten" else 6)

        self.enemies = []
        for e in data["enemies"]:
            self.enemies.append(Enemy(e["pos"][0], e["pos"][1], enemy_type=e["type"]))

        if "boss_spawn" in data:
            bx, by = data["boss_spawn"]
            self.boss = AetherGuardian(bx, by)
        else:
            self.boss = None

        self.collectibles = []
        for sx, sy in data["shards"]:
            self.collectibles.append(Collectible(sx, sy, "shard"))

        shrine_pos = data["shrine"]
        self.shrine_rect = pygame.Rect(shrine_pos[0], shrine_pos[1] - 32, 32, 32)

        exit_pos = data["exit"]
        self.exit_rect = pygame.Rect(exit_pos[0], exit_pos[1] - 32, 32, 32)

        return data["spawn"]

    def update(self, player):
        for c in self.collectibles:
            if c.alive and player.rect.colliderect(c.rect):
                c.alive = False
                if c.item_type == "shard":
                    player.shards += 10

        for e in self.enemies:
            e.update(player, self.tilemap)

        if self.boss:
            self.boss.update(player, self)

    def is_exit_reached(self, player_rect):
        if self.boss and self.boss.alive:
            return False
        return self.exit_rect and player_rect.colliderect(self.exit_rect)

    def is_shrine_reached(self, player_rect):
        return self.shrine_rect and player_rect.colliderect(self.shrine_rect)

    def render(self, screen, camera_x=0, camera_y=0):
        self.tilemap.render(screen, camera_x, camera_y)

        if self.shrine_rect:
            dx = self.shrine_rect.x - camera_x
            dy = self.shrine_rect.y - camera_y
            pygame.draw.rect(screen, (0, 210, 255), (dx + 8, dy + 8, 16, 24))
            pygame.draw.circle(screen, (255, 255, 200), (dx + 16, dy + 4), 6)

        if self.exit_rect:
            dx = self.exit_rect.x - camera_x
            dy = self.exit_rect.y - camera_y
            pygame.draw.ellipse(screen, (0, 255, 200), (dx, dy, 32, 32), 3)

        for c in self.collectibles:
            c.render(screen, camera_x, camera_y)

        for e in self.enemies:
            e.render(screen, camera_x, camera_y)

        if self.boss:
            self.boss.render(screen, camera_x, camera_y)
