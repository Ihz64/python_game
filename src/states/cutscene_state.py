"""
Cutscene Application State
"""
import pygame
from src.states.state import State
from src.ui.dialogue import DialogueBox

class CutsceneState(State):
    def __init__(self, state_machine, dialogue_lines, next_state_callback=None):
        super().__init__(state_machine)
        self.dialogue_lines = dialogue_lines
        self.current_idx = 0
        self.current_box = None
        self.next_state_callback = next_state_callback

    def enter(self, params=None):
        if self.dialogue_lines:
            sp, txt = self.dialogue_lines[0]
            self.current_box = DialogueBox(sp, txt)

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_SPACE, pygame.K_e, pygame.K_j, pygame.K_RETURN):
                    if not self.current_box.finished:
                        self.current_box.skip()
                    else:
                        self.current_idx += 1
                        if self.current_idx < len(self.dialogue_lines):
                            sp, txt = self.dialogue_lines[self.current_idx]
                            self.current_box = DialogueBox(sp, txt)
                        else:
                            if self.next_state_callback:
                                self.next_state_callback()
                            else:
                                self.state_machine.pop()

    def update(self, dt):
        if self.current_box:
            self.current_box.update()

    def render(self, screen):
        screen.fill((10, 15, 25))
        if self.current_box:
            self.current_box.render(screen)
