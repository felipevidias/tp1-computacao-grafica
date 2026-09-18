from copy import deepcopy

from src.core.persistence import (
    scene_from_dict,
    scene_to_dict,
)


class HistoryManager:
    def __init__(self, scene, max_states=100):
        self.max_states = max_states
        self.states = [
            deepcopy(scene_to_dict(scene))
        ]
        self.index = 0

    @property
    def can_undo(self):
        return self.index > 0

    @property
    def can_redo(self):
        return self.index < len(self.states) - 1

    def observe(self, scene):
        state = scene_to_dict(scene)

        if state == self.states[self.index]:
            return False

        self.states = self.states[
            :self.index + 1
        ]

        self.states.append(
            deepcopy(state)
        )

        if len(self.states) > self.max_states:
            self.states.pop(0)

        self.index = len(self.states) - 1

        return True

    def undo(self):
        if not self.can_undo:
            return None

        self.index -= 1

        return scene_from_dict(
            deepcopy(
                self.states[self.index]
            )
        )

    def redo(self):
        if not self.can_redo:
            return None

        self.index += 1

        return scene_from_dict(
            deepcopy(
                self.states[self.index]
            )
        )

    def reset(self, scene):
        self.states = [
            deepcopy(scene_to_dict(scene))
        ]
        self.index = 0
