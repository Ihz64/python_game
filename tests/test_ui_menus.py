"""
Unit Tests for UI Menus & Settings
"""
import pytest
import pygame
from src.states.state_machine import StateMachine
from src.states.menu_state import MenuState
from src.states.settings_state import SettingsState

def test_menu_state_navigation():
    sm = StateMachine()
    menu = MenuState(sm)
    sm.change(menu)

    assert menu.selected_idx == 0

    event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_DOWN)
    menu.handle_events([event])
    assert menu.selected_idx == 1

def test_settings_state_volume_change():
    sm = StateMachine()
    settings = SettingsState(sm)
    sm.change(settings)

    initial_vol = settings.volume
    event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_LEFT)
    settings.handle_events([event])
    assert settings.volume == initial_vol - 10
