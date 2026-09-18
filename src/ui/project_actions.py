from src.ui.widgets import Button


class ProjectActions:
    def __init__(self):
        y = 25
        width = 86
        height = 34
        gap = 5
        x = 775

        self.buttons = {
            "undo": Button(
                (x, y, width, height),
                "Desfazer"
            ),

            "redo": Button(
                (
                    x + (width + gap),
                    y,
                    width,
                    height
                ),
                "Refazer"
            ),

            "save": Button(
                (
                    x + 2 * (width + gap),
                    y,
                    width,
                    height
                ),
                "Salvar"
            ),

            "load": Button(
                (
                    x + 3 * (width + gap),
                    y,
                    width,
                    height
                ),
                "Carregar"
            ),

            "help": Button(
                (
                    x + 4 * (width + gap),
                    y,
                    width,
                    height
                ),
                "Ajuda"
            ),
        }

    def handle_click(self, position):
        for action, button in self.buttons.items():
            if button.contains(position):
                return action

        return None

    def draw(self, surface, font):
        for button in self.buttons.values():
            button.draw(surface, font)
