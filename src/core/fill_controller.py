from src.algorithms.filling import (
    boundary_fill,
    flood_fill,
)

from src.algorithms.rasterization import (
    bresenham_circle,
    bresenham_line,
    dda_line,
)

from src.core.models import (
    FillRegion,
    Point,
)


FLOOD_COLOR = (
    245,
    190,
    70
)

BOUNDARY_COLOR = (
    70,
    190,
    220
)


def object_pixels(scene):
    """
    Retorna todos os pixels ocupados pelos
    objetos que funcionam como contornos.
    """

    pixels = set()

    for point in scene.points:
        pixels.add(
            (
                point.x,
                point.y
            )
        )

    for line in scene.dda_lines:
        pixels.update(
            dda_line(
                line.start.x,
                line.start.y,
                line.end.x,
                line.end.y
            )
        )

    for line in scene.bresenham_lines:
        pixels.update(
            bresenham_line(
                line.start.x,
                line.start.y,
                line.end.x,
                line.end.y
            )
        )

    for circle in scene.circles:
        pixels.update(
            bresenham_circle(
                circle.center.x,
                circle.center.y,
                circle.radius
            )
        )

    for polygon in scene.polygons:
        vertices = polygon.vertices

        if len(vertices) < 2:
            continue

        for index in range(
            len(vertices)
        ):
            start = vertices[index]

            end = vertices[
                (index + 1)
                % len(vertices)
            ]

            pixels.update(
                bresenham_line(
                    start.x,
                    start.y,
                    end.x,
                    end.y
                )
            )

    return pixels


def existing_fill_pixels(scene):
    result = set()

    for region in scene.fills:
        for point in region.pixels:
            result.add(
                (
                    point.x,
                    point.y
                )
            )

    return result


def apply_fill(
    scene,
    seed_x,
    seed_y,
    width,
    height,
    algorithm,
    connectivity,
    color=None
):
    """
    Aplica o algoritmo escolhido na matriz
    logica do canvas.

    algorithm:
        "flood"
        "boundary"

    Retorna a quantidade de pixels preenchidos.
    """

    boundaries = object_pixels(
        scene
    )

    previous_fill = (
        existing_fill_pixels(
            scene
        )
    )

    seed = (
        seed_x,
        seed_y
    )

    # Nao preenche diretamente sobre
    # contornos ou areas ja preenchidas.
    if (
        seed in boundaries
        or seed in previous_fill
    ):
        return 0

    if algorithm == "flood":

        # 0 = fundo
        # 1 = contorno
        # 2 = preenchimento anterior
        # 3 = novo preenchimento

        grid = [
            [
                0
                for _ in range(width)
            ]
            for _ in range(height)
        ]

        for x, y in boundaries:
            if (
                0 <= x < width
                and
                0 <= y < height
            ):
                grid[y][x] = 1

        for x, y in previous_fill:
            if (
                0 <= x < width
                and
                0 <= y < height
            ):
                grid[y][x] = 2

        pixels = flood_fill(
            grid,
            seed_x,
            seed_y,
            replacement_value=3,
            connectivity=connectivity
        )

        if color is None:
            color = FLOOD_COLOR

        color = tuple(color)

    elif algorithm == "boundary":

        pixels = boundary_fill(
            width,
            height,
            seed_x,
            seed_y,
            boundaries,
            previous_fill,
            connectivity
        )

        if color is None:
            color = BOUNDARY_COLOR

        color = tuple(color)

    else:
        raise ValueError(
            "Algoritmo deve ser "
            "'flood' ou 'boundary'."
        )

    if not pixels:
        return 0

    region = FillRegion(
        pixels=[
            Point(x, y)
            for x, y in pixels
        ],
        algorithm=algorithm,
        connectivity=connectivity,
        color=color
    )

    scene.fills.append(
        region
    )

    return len(pixels)
