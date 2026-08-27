"""
Heads-Up Display (HUD) Interface
"""
import pygame
import config

class HUD:
    def __init__(self):
        self.font = None
        self.icons_img = None

    def load_assets(self):
        if pygame.font.get_init():
            self.font = pygame.font.SysFont("Arial", 18, bold=True)
        try:
            import os
            path = os.path.join(config.SPRITES_DIR, "ui_icons.png")
            if os.path.exists(path):
                self.icons_img = pygame.image.load(path).convert_alpha()
        except Exception:
            self.icons_img = None

    def render(self, screen, player, level_id=1):
        if not self.font:
            self.load_assets()

        panel = pygame.Surface((280, 70), pygame.SRCALPHA)
        panel.fill((20, 25, 40, 200))
        pygame.draw.rect(panel, (0, 180, 255), (0, 0, 280, 70), 2)
        screen.blit(panel, (15, 15))

        pygame.draw.rect(screen, (50, 20, 20), (55, 25, 160, 14))
        hp_pct = max(0.0, player.hp / player.max_hp)
        pygame.draw.rect(screen, config.COLOR_HEALTH, (55, 25, int(160 * hp_pct), 14))
        pygame.draw.rect(screen, (255, 255, 255), (55, 25, 160, 14), 1)

        pygame.draw.rect(screen, (20, 40, 60), (55, 45, 160, 10))
        en_pct = max(0.0, player.energy / player.max_energy)
        pygame.draw.rect(screen, config.COLOR_ENERGY, (55, 45, int(160 * en_pct), 10))
        pygame.draw.rect(screen, (255, 255, 255), (55, 45, 160, 10), 1)

        if self.font:
            hp_txt = self.font.render(f"{int(player.hp)}", True, (255, 255, 255))
            screen.blit(hp_txt, (222, 23))

            shard_surf = self.font.render(f"Aether Shards: {player.shards}", True, config.COLOR_SHARD)
            screen.blit(shard_surf, (config.SCREEN_WIDTH - 180, 20))

            level_surf = self.font.render(f"Level {level_id}", True, config.COLOR_TEXT)
            screen.blit(level_surf, (config.SCREEN_WIDTH - 180, 45))
