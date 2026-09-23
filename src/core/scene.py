import math

from src.algorithms.rasterization import (
    dda_line,
    bresenham_line,
    bresenham_circle,
)

from src.core.models import (
    Circle,
    FillRegion,
    Line,
    Point,
    Polygon,
)


class Scene:

    def __init__(self):

        self.points: list[Point] = []

        self.dda_lines: list[Line] = []

        self.bresenham_lines: list[Line] = []

        self.circles: list[Circle] = []

        self.polygons: list[Polygon] = []

        self.fills: list[FillRegion] = []

        # Camada raster livre estilo Paint.
        self.paint_pixels: list[Point] = []

        self.pending_line_start: Point | None = None

        self.pending_circle_center: Point | None = None

        self.pending_polygon_vertices: list[Point] = []

    # =========================================================
    # PONTOS
    # =========================================================

    def add_point(self, x: int, y: int):

        self.points.append(
            Point(x, y)
        )

    # =========================================================
    # RETAS
    # =========================================================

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

            self.dda_lines.append(line)

        elif algorithm == "bresenham":

            self.bresenham_lines.append(line)

        else:

            raise ValueError(
                f"Algoritmo desconhecido: {algorithm}"
            )

        self.pending_line_start = None

        return "finish"

    # =========================================================
    # CIRCUNFERENCIA
    # =========================================================

    def start_or_finish_circle(
        self,
        x: int,
        y: int
    ):

        point = Point(x, y)

        if self.pending_circle_center is None:

            self.pending_circle_center = point

            return "center"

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

        self.circles.append(
            Circle(
                center=self.pending_circle_center,
                radius=radius
            )
        )

        self.pending_circle_center = None

        return "finish"

    # =========================================================
    # POLIGONO
    # =========================================================

    def add_polygon_vertex(
        self,
        x: int,
        y: int
    ):

        self.pending_polygon_vertices.append(
            Point(x, y)
        )

    def finish_polygon(self):

        if len(self.pending_polygon_vertices) < 3:

            return False

        polygon = Polygon(
            vertices=[
                Point(vertex.x, vertex.y)
                for vertex
                in self.pending_polygon_vertices
            ]
        )

        self.polygons.append(
            polygon
        )

        self.pending_polygon_vertices.clear()

        return True

    # =========================================================
    # SELECAO
    # =========================================================

    @staticmethod
    def _point_inside(
        point: Point,
        min_x: int,
        min_y: int,
        max_x: int,
        max_y: int
    ):

        return (
            min_x <= point.x <= max_x
            and
            min_y <= point.y <= max_y
        )

    @staticmethod
    def _box_intersects(
        object_min_x,
        object_min_y,
        object_max_x,
        object_max_y,
        selection_min_x,
        selection_min_y,
        selection_max_x,
        selection_max_y
    ):

        return not (
            object_max_x < selection_min_x
            or object_min_x > selection_max_x
            or object_max_y < selection_min_y
            or object_min_y > selection_max_y
        )

    def clear_selection(self):

        for point in self.points:
            point.selected = False

        for line in self.dda_lines:
            line.selected = False

        for line in self.bresenham_lines:
            line.selected = False

        for circle in self.circles:
            circle.selected = False

        for polygon in self.polygons:
            polygon.selected = False

    def select_rectangle(
        self,
        x0: int,
        y0: int,
        x1: int,
        y1: int
    ):

        min_x = min(x0, x1)
        max_x = max(x0, x1)

        min_y = min(y0, y1)
        max_y = max(y0, y1)

        self.clear_selection()

        # -------------------------
        # Pontos
        # -------------------------

        for point in self.points:

            point.selected = self._point_inside(
                point,
                min_x,
                min_y,
                max_x,
                max_y
            )

        # -------------------------
        # Retas
        # -------------------------

        all_lines = (
            self.dda_lines
            + self.bresenham_lines
        )

        for line in all_lines:

            line_min_x = min(
                line.start.x,
                line.end.x
            )

            line_max_x = max(
                line.start.x,
                line.end.x
            )

            line_min_y = min(
                line.start.y,
                line.end.y
            )

            line_max_y = max(
                line.start.y,
                line.end.y
            )

            line.selected = self._box_intersects(
                line_min_x,
                line_min_y,
                line_max_x,
                line_max_y,
                min_x,
                min_y,
                max_x,
                max_y
            )

        # -------------------------
        # Circulos
        # -------------------------

        for circle in self.circles:

            circle.selected = self._box_intersects(
                circle.center.x - circle.radius,
                circle.center.y - circle.radius,
                circle.center.x + circle.radius,
                circle.center.y + circle.radius,
                min_x,
                min_y,
                max_x,
                max_y
            )

        # -------------------------
        # Poligonos
        # -------------------------

        for polygon in self.polygons:

            if not polygon.vertices:
                continue

            xs = [
                vertex.x
                for vertex in polygon.vertices
            ]

            ys = [
                vertex.y
                for vertex in polygon.vertices
            ]

            polygon.selected = self._box_intersects(
                min(xs),
                min(ys),
                max(xs),
                max(ys),
                min_x,
                min_y,
                max_x,
                max_y
            )

    # =========================================================
    # CONTAGEM DE SELECIONADOS
    # =========================================================

    def selected_count(self):

        count = 0

        count += sum(
            point.selected
            for point in self.points
        )

        count += sum(
            line.selected
            for line in self.dda_lines
        )

        count += sum(
            line.selected
            for line in self.bresenham_lines
        )

        count += sum(
            circle.selected
            for circle in self.circles
        )

        count += sum(
            polygon.selected
            for polygon in self.polygons
        )

        return count

    # =========================================================
    # CANCELAMENTO
    # =========================================================

    def cancel_pending(self):

        self.pending_line_start = None

        self.pending_circle_center = None

        self.pending_polygon_vertices.clear()

    # =========================================================
    # LIMPAR
    # =========================================================

    def clear(self):

        self.points.clear()

        self.dda_lines.clear()

        self.bresenham_lines.clear()

        self.circles.clear()

        self.polygons.clear()

        self.fills.clear()

        self.paint_pixels.clear()

        self.cancel_pending()

    # =========================================================
    # DESENHO
    # =========================================================

    def draw(
        self,
        surface,
        canvas
    ):

        # =================================
        # PREENCHIMENTOS
        # =================================
        #
        # Sao desenhados antes dos contornos
        # para manter as arestas visiveis.

        for region in self.fills:

            for point in region.pixels:

                canvas.draw_pixel(
                    surface,
                    point.x,
                    point.y,
                    region.color
                )

        # -------------------------
        # DDA
        # -------------------------

        for line in self.dda_lines:

            color = (
                (230, 60, 60)
                if line.selected
                else getattr(
                    line,
                    "color",
                    (45, 145, 75)
                )
            )

            for x, y in dda_line(
                line.start.x,
                line.start.y,
                line.end.x,
                line.end.y
            ):

                canvas.draw_pixel(
                    surface,
                    x,
                    y,
                    color
                )

        # -------------------------
        # Bresenham
        # -------------------------

        for line in self.bresenham_lines:

            color = (
                (230, 60, 60)
                if line.selected
                else getattr(
                    line,
                    "color",
                    (145, 70, 190)
                )
            )

            for x, y in bresenham_line(
                line.start.x,
                line.start.y,
                line.end.x,
                line.end.y
            ):

                canvas.draw_pixel(
                    surface,
                    x,
                    y,
                    color
                )

        # -------------------------
        # Circulos
        # -------------------------

        for circle in self.circles:

            color = (
                (230, 60, 60)
                if circle.selected
                else getattr(
                    circle,
                    "color",
                    (215, 80, 55)
                )
            )

            for x, y in bresenham_circle(
                circle.center.x,
                circle.center.y,
                circle.radius
            ):

                canvas.draw_pixel(
                    surface,
                    x,
                    y,
                    color
                )

        # -------------------------
        # Poligonos
        # -------------------------

        for polygon in self.polygons:

            if len(polygon.vertices) < 2:
                continue

            color = (
                (230, 60, 60)
                if polygon.selected
                else getattr(
                    polygon,
                    "color",
                    (20, 155, 165)
                )
            )

            count = len(
                polygon.vertices
            )

            for index in range(count):

                start = polygon.vertices[index]

                end = polygon.vertices[
                    (index + 1) % count
                ]

                for x, y in bresenham_line(
                    start.x,
                    start.y,
                    end.x,
                    end.y
                ):

                    canvas.draw_pixel(
                        surface,
                        x,
                        y,
                        color
                    )

        # -------------------------
        # Pontos
        # -------------------------

        for point in self.points:

            color = (
                (230, 60, 60)
                if point.selected
                else getattr(
                    point,
                    "color",
                    (30, 90, 200)
                )
            )

            canvas.draw_pixel(
                surface,
                point.x,
                point.y,
                color
            )

        # =================================
        # CAMADA PAINT
        # =================================

        for paint_point in self.paint_pixels:

            canvas.draw_pixel(
                surface,
                paint_point.x,
                paint_point.y,
                getattr(
                    paint_point,
                    "color",
                    (20, 20, 20)
                )
            )

        # -------------------------
        # Poligono sendo criado
        # -------------------------

        for vertex in self.pending_polygon_vertices:

            canvas.draw_pixel(
                surface,
                vertex.x,
                vertex.y,
                (235, 145, 30)
            )

        if len(
            self.pending_polygon_vertices
        ) >= 2:

            for index in range(
                len(
                    self.pending_polygon_vertices
                ) - 1
            ):

                start = (
                    self.pending_polygon_vertices[
                        index
                    ]
                )

                end = (
                    self.pending_polygon_vertices[
                        index + 1
                    ]
                )

                for x, y in bresenham_line(
                    start.x,
                    start.y,
                    end.x,
                    end.y
                ):

                    canvas.draw_pixel(
                        surface,
                        x,
                        y,
                        (235, 145, 30)
                    )

        # -------------------------
        # Marcadores temporarios
        # -------------------------

        if self.pending_line_start:

            canvas.draw_pixel(
                surface,
                self.pending_line_start.x,
                self.pending_line_start.y,
                (235, 145, 30)
            )

        if self.pending_circle_center:

            canvas.draw_pixel(
                surface,
                self.pending_circle_center.x,
                self.pending_circle_center.y,
                (235, 145, 30)
            )
