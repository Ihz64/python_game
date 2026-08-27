"""
Tests for Application State Machine
"""
import pytest
from src.states.state import State
from src.states.state_machine import StateMachine

class DummyState(State):
    def __init__(self, state_machine, name):
        super().__init__(state_machine)
        self.name = name
        self.entered = False
        self.exited = False

    def enter(self, params=None):
        self.entered = True

    def exit(self):
        self.exited = True

def test_state_machine_change():
    sm = StateMachine()
    s1 = DummyState(sm, "State1")
    s2 = DummyState(sm, "State2")

    sm.change(s1)
    assert sm.current_state == s1
    assert s1.entered is True

    sm.change(s2)
    assert sm.current_state == s2
    assert s1.exited is True
    assert s2.entered is True

def test_state_machine_push_pop():
    sm = StateMachine()
    s1 = DummyState(sm, "Base")
    s2 = DummyState(sm, "Overlay")

    sm.change(s1)
    sm.push(s2)
    assert sm.current_state == s2
    assert len(sm.stack) == 2

    sm.pop()
    assert sm.current_state == s1
    assert s2.exited is True
    assert len(sm.stack) == 1
