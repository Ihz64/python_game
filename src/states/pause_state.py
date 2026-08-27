"""
Pause Menu Overlay State
"""
import pygame
import config
from src.states.state import State

class PauseState(State):
    def __init__(self, state_machine):
        super().__init__(state_machine)
        self.options = ["Fortsetzen", "Hauptmenü"]
        self.selected_idx = 0
        self.font = None

    def enter(self, params=None):
        if pygame.font.get_init():
            self.font = pygame.font.SysFont("Arial", 32)

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == config.KEY_PAUSE or event.key == pygame.K_r:
                    self.state_machine.pop()
                elif event.key in (pygame.K_UP, pygame.K_w):
                    self.selected_idx = (self.selected_idx - 1) % len(self.options)
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    self.selected_idx = (self.selected_idx + 1) % len(self.options)
                elif event.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_j):
                    if self.selected_idx == 0:
                        self.state_machine.pop()
                    elif self.selected_idx == 1:
                        from src.states.menu_state import MenuState
                        self.state_machine.change(MenuState(self.state_machine))

    def render(self, screen):
        overlay = pygame.Surface((config.SCREEN_WIDTH, config.SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))

        if self.font:
            title = self.font.render("PAUSIERT", True, config.COLOR_ACCENT)
            screen.blit(title, title.get_rect(center=(config.SCREEN_WIDTH // 2, 200)))
            for i, opt in enumerate(self.options):
                col = config.COLOR_SHARD if i == self.selected_idx else config.COLOR_TEXT
                t = self.font.render(opt, True, col)
                screen.blit(t, t.get_rect(center=(config.SCREEN_WIDTH // 2, 280 + i * 50)))
