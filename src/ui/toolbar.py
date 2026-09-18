from src.ui.widgets import Button


class Toolbar:
    def __init__(self):

        self.point_button = Button(
            (810, 120, 160, 45),
            "Ponto"
        )

        self.dda_button = Button(
            (810, 175, 160, 45),
            "Reta DDA"
        )

        self.bresenham_button = Button(
            (810, 230, 160, 45),
            "Reta Bresenham"
        )

        self.clear_button = Button(
            (810, 285, 160, 45),
            "Limpar"
        )

    def handle_click(self, position):

        if self.point_button.contains(position):
            return "point"

        if self.dda_button.contains(position):
            return "dda"

        if self.bresenham_button.contains(position):
            return "bresenham"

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
            (810, 80)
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

        self.clear_button.draw(
            surface,
            button_font
        )
