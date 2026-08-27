"""
State Machine for Application Management
"""
class StateMachine:
    def __init__(self):
        self.current_state = None
        self.stack = []

    def change(self, state, params=None):
        if self.current_state:
            self.current_state.exit()
        self.current_state = state
        self.stack = [state]
        self.current_state.enter(params)

    def push(self, state, params=None):
        self.stack.append(state)
        self.current_state = state
        self.current_state.enter(params)

    def pop(self):
        if len(self.stack) > 1:
            popped = self.stack.pop()
            popped.exit()
            self.current_state = self.stack[-1]

    def handle_events(self, events):
        if self.current_state:
            self.current_state.handle_events(events)

    def update(self, dt):
        if self.current_state:
            self.current_state.update(dt)

    def render(self, screen):
        for state in self.stack:
            state.render(screen)
