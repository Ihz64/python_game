"""
Game Over Application State
"""
import pygame
import config
from src.states.state import State

class GameOverState(State):
    def __init__(self, state_machine):
        super().__init__(state_machine)
        self.font = None

    def enter(self, params=None):
        if pygame.font.get_init():
            self.font = pygame.font.SysFont("Arial", 36)

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                from src.states.menu_state import MenuState
                self.state_machine.change(MenuState(self.state_machine))

    def render(self, screen):
        screen.fill((30, 10, 15))
        if self.font:
            t1 = self.font.render("GAME OVER", True, config.COLOR_HEALTH)
            screen.blit(t1, t1.get_rect(center=(config.SCREEN_WIDTH // 2, 220)))
            t2 = self.font.render("Drücke eine Taste fürs Hauptmenü", True, config.COLOR_TEXT)
            screen.blit(t2, t2.get_rect(center=(config.SCREEN_WIDTH // 2, 320)))
