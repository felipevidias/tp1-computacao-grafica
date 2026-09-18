from src.core.models import Point


class Scene:
    def __init__(self):
        self.points: list[Point] = []

    def add_point(self, x: int, y: int):
        """
        Adiciona um ponto à cena.
        Evita inserir exatamente o mesmo ponto duas vezes.
        """
        for point in self.points:
            if point.x == x and point.y == y:
                return

        self.points.append(Point(x, y))

    def clear(self):
        self.points.clear()

    def draw(self, surface, canvas):
        for point in self.points:
            color = (220, 50, 50) if point.selected else (30, 90, 200)

            canvas.draw_pixel(
                surface,
                point.x,
                point.y,
                color
            )
