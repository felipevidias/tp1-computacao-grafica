import math

from src.algorithms.rasterization import (
    dda_line,
    bresenham_line,
    bresenham_circle,
)

from src.core.models import (
    Circle,
    Line,
    Point,
)


class Scene:
    def __init__(self):

        self.points: list[Point] = []

        self.dda_lines: list[Line] = []

        self.bresenham_lines: list[Line] = []

        self.circles: list[Circle] = []

        self.pending_line_start: Point | None = None

        self.pending_circle_center: Point | None = None

    def add_point(self, x: int, y: int):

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

    def start_or_finish_circle(
        self,
        x: int,
        y: int
    ):

        point = Point(x, y)

        # Primeiro clique define o centro.
        if self.pending_circle_center is None:

            self.pending_circle_center = point

            return "center"

        # Segundo clique determina o raio.
        dx = (
            x
            - self.pending_circle_center.x
        )

        dy = (
            y
            - self.pending_circle_center.y
        )

        radius = round(
            math.sqrt(
                dx * dx
                + dy * dy
            )
        )

        circle = Circle(
            center=self.pending_circle_center,
            radius=radius
        )

        self.circles.append(
            circle
        )

        self.pending_circle_center = None

        return "finish"

    def clear(self):

        self.points.clear()

        self.dda_lines.clear()

        self.bresenham_lines.clear()

        self.circles.clear()

        self.pending_line_start = None

        self.pending_circle_center = None

    def cancel_pending(self):

        self.pending_line_start = None

        self.pending_circle_center = None

    def draw(
        self,
        surface,
        canvas
    ):

        # =================================
        # DDA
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
        # BRESENHAM - RETA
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
        # BRESENHAM - CIRCUNFERENCIA
        # =================================

        for circle in self.circles:

            pixels = bresenham_circle(
                circle.center.x,
                circle.center.y,
                circle.radius
            )

            for x, y in pixels:

                canvas.draw_pixel(
                    surface,
                    x,
                    y,
                    (215, 80, 55)
                )

        # =================================
        # PONTOS
        # =================================

        for point in self.points:

            canvas.draw_pixel(
                surface,
                point.x,
                point.y,
                (30, 90, 200)
            )

        # =================================
        # MARCADORES TEMPORARIOS
        # =================================

        if self.pending_line_start is not None:

            canvas.draw_pixel(
                surface,
                self.pending_line_start.x,
                self.pending_line_start.y,
                (235, 145, 30)
            )

        if self.pending_circle_center is not None:

            canvas.draw_pixel(
                surface,
                self.pending_circle_center.x,
                self.pending_circle_center.y,
                (235, 145, 30)
            )
