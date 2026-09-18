from src.ui.widgets import Button


class Toolbar:
    def __init__(self):

        self.point_button = Button(
            (810, 110, 160, 42),
            "Ponto"
        )

        self.dda_button = Button(
            (810, 160, 160, 42),
            "Reta DDA"
        )

        self.bresenham_button = Button(
            (810, 210, 160, 42),
            "Reta Bresenham"
        )

        self.circle_button = Button(
            (810, 260, 160, 42),
            "Circunferencia"
        )

        self.clear_button = Button(
            (810, 310, 160, 42),
            "Limpar"
        )

    def handle_click(
        self,
        position
    ):

        if self.point_button.contains(position):
            return "point"

        if self.dda_button.contains(position):
            return "dda"

        if self.bresenham_button.contains(position):
            return "bresenham"

        if self.circle_button.contains(position):
            return "circle"

        if self.clear_button.contains(position):
            return "clear"

        return None

    def draw(
        self,
        surface,
        title_font,
        button_font
    ):

        title = title_font.render(
            "Ferramentas",
            True,
            (40, 40, 40)
        )

        surface.blit(
            title,
            (810, 70)
        )

        self.point_button.draw(
            surface,
            button_font
        )

        self.dda_button.draw(
            surface,
            button_font
        )

        self.bresenham_button.draw(
            surface,
            button_font
        )

        self.circle_button.draw(
            surface,
            button_font
        )

        self.clear_button.draw(
            surface,
            button_font
        )
