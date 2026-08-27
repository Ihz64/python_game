"""
Shadows of Aetheria - Main Entry Point
"""
import sys
import os

if os.environ.get("HEADLESS") == "1":
    os.environ['SDL_VIDEODRIVER'] = 'dummy'
    os.environ['SDL_AUDIODRIVER'] = 'dummy'

import pygame
import config

def main():
    pygame.init()
    pygame.mixer.init()

    screen = pygame.display.set_mode((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
    pygame.display.set_caption(config.TITLE)
    clock = pygame.time.Clock()

    from src.systems.asset_generator import ensure_assets_generated
    from src.systems.audio_generator import ensure_audio_generated
    ensure_assets_generated()
    ensure_audio_generated()

    from src.states.state_machine import StateMachine
    from src.states.menu_state import MenuState

    state_machine = StateMachine()
    state_machine.change(MenuState(state_machine))

    running = True
    while running:
        dt = clock.tick(config.FPS) / 1000.0

        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                running = False

        state_machine.handle_events(events)
        state_machine.update(dt)

        screen.fill(config.COLOR_BG)
        state_machine.render(screen)
        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
