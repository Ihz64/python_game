"""
Victory / Game Clear Application State
"""
import pygame
import config
from src.states.state import State

class VictoryState(State):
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
        screen.fill((10, 30, 25))
        if self.font:
            t1 = self.font.render("SIEG! AETHERIA IST GERETTET!", True, config.COLOR_SHARD)
            screen.blit(t1, t1.get_rect(center=(config.SCREEN_WIDTH // 2, 220)))
            t2 = self.font.render("Vielen Dank fürs Spielen! Drücke eine Taste.", True, config.COLOR_TEXT)
            screen.blit(t2, t2.get_rect(center=(config.SCREEN_WIDTH // 2, 320)))
