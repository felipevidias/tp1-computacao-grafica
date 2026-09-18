from src.ui.widgets import Button


class Toolbar:
    def __init__(self):

        self.point_button = Button(
            (810, 105, 160, 38),
            "Ponto"
        )

        self.dda_button = Button(
            (810, 151, 160, 38),
            "Reta DDA"
        )

        self.bresenham_button = Button(
            (810, 197, 160, 38),
            "Reta Bresenham"
        )

        self.circle_button = Button(
            (810, 243, 160, 38),
            "Circunferencia"
        )

        self.polygon_button = Button(
            (810, 289, 160, 38),
            "Poligono"
        )

        self.finish_polygon_button = Button(
            (810, 335, 160, 38),
            "Finalizar Pol."
        )

        self.select_button = Button(
            (810, 381, 160, 38),
            "Selecionar"
        )

        self.clear_button = Button(
            (810, 427, 160, 38),
            "Limpar"
        )

    def handle_click(self, position):

        if self.point_button.contains(position):
            return "point"

        if self.dda_button.contains(position):
            return "dda"

        if self.bresenham_button.contains(position):
            return "bresenham"

        if self.circle_button.contains(position):
            return "circle"

        if self.polygon_button.contains(position):
            return "polygon"

        if self.finish_polygon_button.contains(position):
            return "finish_polygon"

        if self.select_button.contains(position):
            return "select"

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
            (810, 65)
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

        self.polygon_button.draw(
            surface,
            button_font
        )

        self.finish_polygon_button.draw(
            surface,
            button_font
        )

        self.select_button.draw(
            surface,
            button_font
        )

        self.clear_button.draw(
            surface,
            button_font
        )
