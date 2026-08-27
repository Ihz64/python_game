"""
Tilemap and Tile Collision System
"""
import pygame
import config

class Tilemap:
    def __init__(self, width, height, tile_size=config.TILE_SIZE):
        self.width = width
        self.height = height
        self.tile_size = tile_size
        self.grid = [[0 for _ in range(width)] for _ in range(height)]
        self.tileset_img = None
        self.solid_tile_ids = {1, 2, 3, 4}
        self.hazard_tile_ids = {5, 6}

    def load_tileset(self):
        try:
            import os
            path = os.path.join(config.SPRITES_DIR, "tileset.png")
            if os.path.exists(path):
                self.tileset_img = pygame.image.load(path).convert_alpha()
        except Exception:
            self.tileset_img = None

    def set_tile(self, x, y, tile_id):
        if 0 <= x < self.width and 0 <= y < self.height:
            self.grid[y][x] = tile_id

    def get_tile(self, x, y):
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.grid[y][x]
        return 0

    def get_solid_rects_around(self, rect):
        solid_rects = []
        min_x = max(0, int(rect.left // self.tile_size) - 1)
        max_x = min(self.width, int(rect.right // self.tile_size) + 2)
        min_y = max(0, int(rect.top // self.tile_size) - 1)
        max_y = min(self.height, int(rect.bottom // self.tile_size) + 2)

        for y in range(min_y, max_y):
            for x in range(min_x, max_x):
                tile_id = self.grid[y][x]
                if tile_id in self.solid_tile_ids:
                    tile_rect = pygame.Rect(x * self.tile_size, y * self.tile_size, self.tile_size, self.tile_size)
                    solid_rects.append(tile_rect)
        return solid_rects

    def check_hazard_collision(self, rect):
        min_x = max(0, int(rect.left // self.tile_size))
        max_x = min(self.width, int(rect.right // self.tile_size) + 1)
        min_y = max(0, int(rect.top // self.tile_size))
        max_y = min(self.height, int(rect.bottom // self.tile_size) + 1)

        for y in range(min_y, max_y):
            for x in range(min_x, max_x):
                if self.grid[y][x] in self.hazard_tile_ids:
                    tile_rect = pygame.Rect(x * self.tile_size, y * self.tile_size, self.tile_size, self.tile_size)
                    if rect.colliderect(tile_rect):
                        return True
        return False

    def render(self, screen, camera_x=0, camera_y=0):
        if not self.tileset_img:
            self.load_tileset()

        min_x = max(0, int(camera_x // self.tile_size))
        max_x = min(self.width, int((camera_x + config.SCREEN_WIDTH) // self.tile_size) + 2)
        min_y = max(0, int(camera_y // self.tile_size))
        max_y = min(self.height, int((camera_y + config.SCREEN_HEIGHT) // self.tile_size) + 2)

        for y in range(min_y, max_y):
            for x in range(min_x, max_x):
                tile_id = self.grid[y][x]
                if tile_id > 0:
                    dest_x = x * self.tile_size - camera_x
                    dest_y = y * self.tile_size - camera_y
                    if self.tileset_img:
                        src_rect = pygame.Rect(tile_id * self.tile_size, 0, self.tile_size, self.tile_size)
                        screen.blit(self.tileset_img, (dest_x, dest_y), src_rect)
                    else:
                        color = (100, 100, 100) if tile_id in self.solid_tile_ids else (255, 0, 0)
                        pygame.draw.rect(screen, color, (dest_x, dest_y, self.tile_size, self.tile_size))
