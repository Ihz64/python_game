"""
Unit Tests for Dialogue and Cutscene Systems
"""
import pytest
from src.ui.dialogue import DialogueBox

def test_dialogue_box_typewriter_and_skip():
    box = DialogueBox("Astra", "Aetheria calls upon my blade.")
    assert box.finished is False
    assert box.current_chars == 0

    for _ in range(10):
        box.update()
    assert box.current_chars > 0

    box.skip()
    assert box.finished is True
    assert box.current_chars == len("Aetheria calls upon my blade.")
