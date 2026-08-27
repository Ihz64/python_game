"""
Settings Application State
"""
import pygame
import config
from src.states.state import State

class SettingsState(State):
    def __init__(self, state_machine):
        super().__init__(state_machine)
        self.font = None
        self.volume = 80

    def enter(self, params=None):
        if pygame.font.get_init():
            self.font = pygame.font.SysFont("Arial", 28)

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_ESCAPE, pygame.K_RETURN, pygame.K_SPACE):
                    self.state_machine.pop()
                elif event.key in (pygame.K_LEFT, pygame.K_a):
                    self.volume = max(0, self.volume - 10)
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    self.volume = min(100, self.volume + 10)

    def render(self, screen):
        overlay = pygame.Surface((config.SCREEN_WIDTH, config.SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((10, 15, 30, 230))
        screen.blit(overlay, (0, 0))

        if self.font:
            t = self.font.render("EINSTELLUNGEN", True, config.COLOR_ACCENT)
            screen.blit(t, t.get_rect(center=(config.SCREEN_WIDTH // 2, 150)))

            v = self.font.render(f"Lautstärke: < {self.volume}% >", True, config.COLOR_TEXT)
            screen.blit(v, v.get_rect(center=(config.SCREEN_WIDTH // 2, 240)))

            c = self.font.render("Steuerung: A/D (Laufen), Space (Sprung), Shift (Dash), J (Angriff), K (Schuss)", True, (180, 190, 210))
            screen.blit(c, c.get_rect(center=(config.SCREEN_WIDTH // 2, 320)))

            esc = self.font.render("Drücke ESC zum Zurückkehren", True, config.COLOR_SHARD)
            screen.blit(esc, esc.get_rect(center=(config.SCREEN_WIDTH // 2, 420)))
