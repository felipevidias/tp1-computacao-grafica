from src.algorithms.rasterization import (
    bresenham_circle,
    bresenham_line,
    dda_line,
)

from src.core.models import Point


WHITE = (255, 255, 255)


def _color_tuple(color):
    return tuple(
        int(value)
        for value in color[:3]
    )


def _find_paint_pixel(
    scene,
    x,
    y
):
    for point in reversed(
        scene.paint_pixels
    ):
        if (
            point.x == x
            and point.y == y
        ):
            return point

    return None


def set_paint_pixel(
    scene,
    x,
    y,
    color
):
    """
    Cria ou atualiza um pixel da camada raster livre.
    """

    color = _color_tuple(
        color
    )

    existing = _find_paint_pixel(
        scene,
        x,
        y
    )

    if existing is not None:
        existing.color = color
        return

    point = Point(
        x,
        y
    )

    point.color = color

    scene.paint_pixels.append(
        point
    )


def paint_brush(
    scene,
    center_x,
    center_y,
    color,
    size,
    width,
    height
):
    """
    Pincel quadrado de 1 a 5 pixels logicos.
    """

    size = max(
        1,
        int(size)
    )

    radius = (
        size - 1
    ) // 2

    painted = 0

    for dy in range(
        -radius,
        radius + 1
    ):
        for dx in range(
            -radius,
            radius + 1
        ):

            x = center_x + dx
            y = center_y + dy

            if (
                0 <= x < width
                and
                0 <= y < height
            ):
                set_paint_pixel(
                    scene,
                    x,
                    y,
                    color
                )

                painted += 1

    return painted


def erase_brush(
    scene,
    center_x,
    center_y,
    size
):
    """
    Borracha da camada raster e dos preenchimentos.
    Objetos vetoriais nao sao apagados aqui.
    """

    size = max(
        1,
        int(size)
    )

    radius = (
        size - 1
    ) // 2

    targets = set()

    for dy in range(
        -radius,
        radius + 1
    ):
        for dx in range(
            -radius,
            radius + 1
        ):
            targets.add(
                (
                    center_x + dx,
                    center_y + dy
                )
            )

    before = len(
        scene.paint_pixels
    )

    scene.paint_pixels = [
        point
        for point
        in scene.paint_pixels
        if (
            point.x,
            point.y
        ) not in targets
    ]

    removed = (
        before
        - len(scene.paint_pixels)
    )

    for region in scene.fills:

        old_count = len(
            region.pixels
        )

        region.pixels = [
            point
            for point
            in region.pixels
            if (
                point.x,
                point.y
            ) not in targets
        ]

        removed += (
            old_count
            - len(region.pixels)
        )

    scene.fills = [
        region
        for region
        in scene.fills
        if region.pixels
    ]

    return removed


def recolor_selected(
    scene,
    color
):
    """
    Aplica a cor atual a todos os objetos selecionados.
    """

    color = _color_tuple(
        color
    )

    count = 0

    collections = [
        scene.points,
        scene.dda_lines,
        scene.bresenham_lines,
        scene.circles,
        scene.polygons,
    ]

    for collection in collections:

        for obj in collection:

            if getattr(
                obj,
                "selected",
                False
            ):
                obj.color = color
                count += 1

    return count


def delete_selected(
    scene
):
    """
    Exclui objetos selecionados.
    """

    count = 0

    names = [
        "points",
        "dda_lines",
        "bresenham_lines",
        "circles",
        "polygons",
    ]

    for name in names:

        collection = getattr(
            scene,
            name
        )

        remaining = [
            obj
            for obj in collection
            if not getattr(
                obj,
                "selected",
                False
            )
        ]

        count += (
            len(collection)
            - len(remaining)
        )

        setattr(
            scene,
            name,
            remaining
        )

    return count


def _object_color(
    obj,
    default
):
    return tuple(
        getattr(
            obj,
            "color",
            default
        )
    )


def sample_scene_color(
    scene,
    x,
    y
):
    """
    Conta-gotas sem depender do framebuffer.

    Prioridade:
    1. camada Paint
    2. preenchimentos
    3. pontos
    4. retas
    5. circunferencias
    6. poligonos
    """

    paint = _find_paint_pixel(
        scene,
        x,
        y
    )

    if paint is not None:
        return tuple(
            paint.color
        )

    for region in reversed(
        scene.fills
    ):
        for point in region.pixels:

            if (
                point.x == x
                and point.y == y
            ):
                return tuple(
                    region.color
                )

    for point in reversed(
        scene.points
    ):
        if (
            point.x == x
            and point.y == y
        ):
            return _object_color(
                point,
                (30, 90, 200)
            )

    for line in reversed(
        scene.dda_lines
    ):

        if (
            x,
            y
        ) in dda_line(
            line.start.x,
            line.start.y,
            line.end.x,
            line.end.y
        ):
            return _object_color(
                line,
                (45, 145, 75)
            )

    for line in reversed(
        scene.bresenham_lines
    ):

        if (
            x,
            y
        ) in bresenham_line(
            line.start.x,
            line.start.y,
            line.end.x,
            line.end.y
        ):
            return _object_color(
                line,
                (145, 70, 190)
            )

    for circle in reversed(
        scene.circles
    ):

        if (
            x,
            y
        ) in bresenham_circle(
            circle.center.x,
            circle.center.y,
            circle.radius
        ):
            return _object_color(
                circle,
                (215, 80, 55)
            )

    for polygon in reversed(
        scene.polygons
    ):

        vertices = (
            polygon.vertices
        )

        if len(vertices) < 2:
            continue

        for index in range(
            len(vertices)
        ):

            start = vertices[
                index
            ]

            end = vertices[
                (index + 1)
                % len(vertices)
            ]

            if (
                x,
                y
            ) in bresenham_line(
                start.x,
                start.y,
                end.x,
                end.y
            ):
                return _object_color(
                    polygon,
                    (20, 155, 165)
                )

    return WHITE
