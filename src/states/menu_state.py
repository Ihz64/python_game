"""
Main Menu Application State
"""
import pygame
import config
from src.states.state import State
from src.systems.audio_manager import AudioManager

class MenuState(State):
    def __init__(self, state_machine):
        super().__init__(state_machine)
        self.options = ["Neues Spiel", "Spiel Laden", "Einstellungen", "Beenden"]
        self.selected_idx = 0
        self.font_title = None
        self.font_option = None
        self.audio = AudioManager()

    def enter(self, params=None):
        if pygame.font.get_init():
            self.font_title = pygame.font.SysFont("Arial", 48, bold=True)
            self.font_option = pygame.font.SysFont("Arial", 28)
        self.audio.play_bgm("bgm_menu.wav")

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_UP, pygame.K_w):
                    self.selected_idx = (self.selected_idx - 1) % len(self.options)
                    self.audio.play_sfx("click")
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    self.selected_idx = (self.selected_idx + 1) % len(self.options)
                    self.audio.play_sfx("click")
                elif event.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_j):
                    self.audio.play_sfx("click")
                    self.select_option()

    def select_option(self):
        if self.selected_idx == 0:
            from src.states.game_state import GameState
            self.state_machine.change(GameState(self.state_machine), params={"new_game": True})
        elif self.selected_idx == 1:
            from src.states.game_state import GameState
            self.state_machine.change(GameState(self.state_machine), params={"new_game": False})
        elif self.selected_idx == 2:
            from src.states.settings_state import SettingsState
            self.state_machine.push(SettingsState(self.state_machine))
        elif self.selected_idx == 3:
            pygame.event.post(pygame.event.Event(pygame.QUIT))

    def update(self, dt):
        pass

    def render(self, screen):
        screen.fill(config.COLOR_BG)

        if self.font_title:
            title_surf = self.font_title.render("SHADOWS OF AETHERIA", True, config.COLOR_ACCENT)
            title_rect = title_surf.get_rect(center=(config.SCREEN_WIDTH // 2, 120))
            screen.blit(title_surf, title_rect)

            sub_surf = self.font_option.render("An Epic Metroidvania Adventure", True, (160, 170, 200))
            sub_rect = sub_surf.get_rect(center=(config.SCREEN_WIDTH // 2, 170))
            screen.blit(sub_surf, sub_rect)

        if self.font_option:
            for i, option in enumerate(self.options):
                color = config.COLOR_SHARD if i == self.selected_idx else config.COLOR_TEXT
                prefix = "> " if i == self.selected_idx else "  "
                text_surf = self.font_option.render(prefix + option, True, color)
                text_rect = text_surf.get_rect(center=(config.SCREEN_WIDTH // 2, 280 + i * 50))
                screen.blit(text_surf, text_rect)
