from src.algorithms.rasterization import dda_line
from src.core.models import Line, Point


class Scene:
    def __init__(self):
        self.points: list[Point] = []
        self.lines: list[Line] = []

        # Primeiro extremo de uma reta ainda em construção.
        self.pending_line_start: Point | None = None

    def add_point(self, x: int, y: int):
        """
        Adiciona um ponto independente à cena.
        """
        for point in self.points:
            if point.x == x and point.y == y:
                return

        self.points.append(Point(x, y))

    def add_dda_point(self, x: int, y: int):
        """
        Recebe os cliques usados para construir uma reta.

        Primeiro clique:
            armazena o ponto inicial.

        Segundo clique:
            cria a reta completa.
        """

        point = Point(x, y)

        if self.pending_line_start is None:
            self.pending_line_start = point

            return "start"

        line = Line(
            start=self.pending_line_start,
            end=point
        )

        self.lines.append(line)

        self.pending_line_start = None

        return "finish"

    def clear(self):
        self.points.clear()
        self.lines.clear()
        self.pending_line_start = None

    def cancel_pending_line(self):
        self.pending_line_start = None

    def draw(self, surface, canvas):
        # ---------------------------------
        # Retas rasterizadas com DDA
        # ---------------------------------

        for line in self.lines:
            pixels = dda_line(
                line.start.x,
                line.start.y,
                line.end.x,
                line.end.y
            )

            for x, y in pixels:
                canvas.draw_pixel(
                    surface,
                    x,
                    y,
                    (45, 145, 75)
                )

        # ---------------------------------
        # Pontos independentes
        # ---------------------------------

        for point in self.points:
            color = (
                (220, 50, 50)
                if point.selected
                else (30, 90, 200)
            )

            canvas.draw_pixel(
                surface,
                point.x,
                point.y,
                color
            )

        # ---------------------------------
        # Primeiro ponto da próxima reta
        # ---------------------------------

        if self.pending_line_start is not None:
            canvas.draw_pixel(
                surface,
                self.pending_line_start.x,
                self.pending_line_start.y,
                (235, 145, 30)
            )
