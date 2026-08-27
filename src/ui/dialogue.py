"""
Narrative Dialogue UI System
"""
import pygame
import config

class DialogueBox:
    def __init__(self, speaker, text):
        self.speaker = speaker
        self.full_text = text
        self.current_chars = 0
        self.timer = 0
        self.font_speaker = None
        self.font_text = None
        self.finished = False

    def load_fonts(self):
        if pygame.font.get_init():
            self.font_speaker = pygame.font.SysFont("Arial", 22, bold=True)
            self.font_text = pygame.font.SysFont("Arial", 20)

    def update(self):
        if not self.finished:
            self.timer += 1
            if self.timer % 2 == 0:
                self.current_chars = min(len(self.full_text), self.current_chars + 1)
                if self.current_chars >= len(self.full_text):
                    self.finished = True

    def skip(self):
        self.current_chars = len(self.full_text)
        self.finished = True

    def render(self, screen):
        if not self.font_speaker:
            self.load_fonts()

        panel = pygame.Surface((config.SCREEN_WIDTH - 80, 140), pygame.SRCALPHA)
        panel.fill((15, 20, 35, 230))
        pygame.draw.rect(panel, config.COLOR_ACCENT, (0, 0, config.SCREEN_WIDTH - 80, 140), 2)
        screen.blit(panel, (40, config.SCREEN_HEIGHT - 160))

        if self.font_speaker:
            s_surf = self.font_speaker.render(self.speaker, True, config.COLOR_SHARD)
            screen.blit(s_surf, (60, config.SCREEN_HEIGHT - 150))

        if self.font_text:
            disp_text = self.full_text[:self.current_chars]
            t_surf = self.font_text.render(disp_text, True, config.COLOR_TEXT)
            screen.blit(t_surf, (60, config.SCREEN_HEIGHT - 115))

        if self.finished and self.font_text:
            prompt = self.font_text.render("Drücke [E / Space] zum Fortfahren...", True, (160, 180, 210))
            screen.blit(prompt, (config.SCREEN_WIDTH - 320, config.SCREEN_HEIGHT - 45))
