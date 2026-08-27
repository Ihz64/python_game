"""
Unit Tests for Boss Entity and Multi-Phase Transitions
"""
import pytest
from src.entities.boss import AetherGuardian

def test_boss_phase_transitions():
    boss = AetherGuardian(500, 300)
    assert boss.phase == 1
    assert boss.alive is True

    boss.take_damage(120)
    assert boss.phase == 2

    boss.take_damage(100)
    assert boss.phase == 3

    boss.take_damage(100)
    assert boss.alive is False
