"""
Abstract Base State for State Machine
"""
class State:
    def __init__(self, state_machine):
        self.state_machine = state_machine

    def enter(self, params=None):
        pass

    def exit(self):
        pass

    def handle_events(self, events):
        pass

    def update(self, dt):
        pass

    def render(self, screen):
        pass
