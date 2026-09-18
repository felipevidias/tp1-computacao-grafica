from src.algorithms.rasterization import (
    dda_line,
    bresenham_line,
)

from src.core.models import Line, Point


class Scene:
    def __init__(self):
        self.points: list[Point] = []

        self.dda_lines: list[Line] = []
        self.bresenham_lines: list[Line] = []

        # Primeiro extremo da reta que está sendo criada.
        self.pending_line_start: Point | None = None

    def add_point(self, x: int, y: int):
        """
        Adiciona um ponto independente.
        """

        for point in self.points:
            if point.x == x and point.y == y:
                return

        self.points.append(
            Point(x, y)
        )

    def start_or_finish_line(
        self,
        x: int,
        y: int,
        algorithm: str
    ):
        """
        Primeiro clique:
            guarda o ponto inicial.

        Segundo clique:
            cria a reta usando o algoritmo selecionado.
        """

        point = Point(x, y)

        if self.pending_line_start is None:

            self.pending_line_start = point

            return "start"

        line = Line(
            start=self.pending_line_start,
            end=point
        )

        if algorithm == "dda":

            self.dda_lines.append(
                line
            )

        elif algorithm == "bresenham":

            self.bresenham_lines.append(
                line
            )

        else:

            raise ValueError(
                f"Algoritmo desconhecido: {algorithm}"
            )

        self.pending_line_start = None

        return "finish"

    def clear(self):

        self.points.clear()

        self.dda_lines.clear()

        self.bresenham_lines.clear()

        self.pending_line_start = None

    def cancel_pending_line(self):

        self.pending_line_start = None

    def draw(self, surface, canvas):

        # =================================
        # RETAS DDA
        # =================================

        for line in self.dda_lines:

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

        # =================================
        # RETAS BRESENHAM
        # =================================

        for line in self.bresenham_lines:

            pixels = bresenham_line(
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
                    (145, 70, 190)
                )

        # =================================
        # PONTOS
        # =================================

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

        # =================================
        # PRIMEIRO EXTREMO
        # =================================

        if self.pending_line_start is not None:

            canvas.draw_pixel(
                surface,
                self.pending_line_start.x,
                self.pending_line_start.y,
                (235, 145, 30)
            )
