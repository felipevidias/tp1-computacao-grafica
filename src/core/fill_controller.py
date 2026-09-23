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


BACKGROUND_COLOR = (
    255,
    255,
    255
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


def _get_color(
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


# =========================================================
# PIXELS DOS OBJETOS
# =========================================================


def object_pixels(scene):
    """
    Retorna TODOS os pixels que podem atuar
    como fronteira no Boundary Fill.

    IMPORTANTE:
    pixels desenhados manualmente pelo pincel
    tambem contam como fronteira.
    """

    pixels = set()

    # -------------------------------------
    # Pontos
    # -------------------------------------

    for point in scene.points:

        pixels.add(
            (
                point.x,
                point.y
            )
        )

    # -------------------------------------
    # Retas DDA
    # -------------------------------------

    for line in scene.dda_lines:

        pixels.update(
            dda_line(
                line.start.x,
                line.start.y,
                line.end.x,
                line.end.y
            )
        )

    # -------------------------------------
    # Retas Bresenham
    # -------------------------------------

    for line in scene.bresenham_lines:

        pixels.update(
            bresenham_line(
                line.start.x,
                line.start.y,
                line.end.x,
                line.end.y
            )
        )

    # -------------------------------------
    # Circunferencias
    # -------------------------------------

    for circle in scene.circles:

        pixels.update(
            bresenham_circle(
                circle.center.x,
                circle.center.y,
                circle.radius
            )
        )

    # -------------------------------------
    # Poligonos
    # -------------------------------------

    for polygon in scene.polygons:

        vertices = (
            polygon.vertices
        )

        if len(vertices) < 2:
            continue

        for index in range(
            len(vertices)
        ):

            start = (
                vertices[index]
            )

            end = (
                vertices[
                    (index + 1)
                    % len(vertices)
                ]
            )

            pixels.update(
                bresenham_line(
                    start.x,
                    start.y,
                    end.x,
                    end.y
                )
            )

    # -------------------------------------
    # CAMADA PAINT
    # -------------------------------------
    #
    # Esse era o problema:
    # antes o Boundary Fill nao enxergava
    # os pixels criados pelo pincel.

    for point in getattr(
        scene,
        "paint_pixels",
        []
    ):

        pixels.add(
            (
                point.x,
                point.y
            )
        )

    return pixels


# =========================================================
# MAPA VISUAL DE CORES
# =========================================================


def color_grid(
    scene,
    width,
    height
):
    """
    Constroi uma representacao da cor REAL
    de cada pixel logico.

    Usado pelo Flood Fill para reproduzir
    comportamento semelhante ao Paint:
    substitui somente pixels conectados que
    possuem a mesma cor da semente.
    """

    grid = [
        [
            BACKGROUND_COLOR
            for _ in range(width)
        ]
        for _ in range(height)
    ]

    def set_pixel(
        x,
        y,
        color
    ):

        if (
            0 <= x < width
            and
            0 <= y < height
        ):

            grid[y][x] = tuple(
                color
            )

    # -------------------------------------
    # Preenchimentos antigos
    # -------------------------------------

    for region in scene.fills:

        for point in region.pixels:

            set_pixel(
                point.x,
                point.y,
                region.color
            )

    # -------------------------------------
    # Pontos
    # -------------------------------------

    for point in scene.points:

        set_pixel(
            point.x,
            point.y,
            _get_color(
                point,
                (30, 90, 200)
            )
        )

    # -------------------------------------
    # DDA
    # -------------------------------------

    for line in scene.dda_lines:

        color = _get_color(
            line,
            (45, 145, 75)
        )

        for x, y in dda_line(
            line.start.x,
            line.start.y,
            line.end.x,
            line.end.y
        ):

            set_pixel(
                x,
                y,
                color
            )

    # -------------------------------------
    # Bresenham
    # -------------------------------------

    for line in scene.bresenham_lines:

        color = _get_color(
            line,
            (145, 70, 190)
        )

        for x, y in bresenham_line(
            line.start.x,
            line.start.y,
            line.end.x,
            line.end.y
        ):

            set_pixel(
                x,
                y,
                color
            )

    # -------------------------------------
    # Circulos
    # -------------------------------------

    for circle in scene.circles:

        color = _get_color(
            circle,
            (215, 80, 55)
        )

        for x, y in (
            bresenham_circle(
                circle.center.x,
                circle.center.y,
                circle.radius
            )
        ):

            set_pixel(
                x,
                y,
                color
            )

    # -------------------------------------
    # Poligonos
    # -------------------------------------

    for polygon in scene.polygons:

        vertices = (
            polygon.vertices
        )

        color = _get_color(
            polygon,
            (20, 155, 165)
        )

        if len(vertices) < 2:
            continue

        for index in range(
            len(vertices)
        ):

            start = (
                vertices[index]
            )

            end = (
                vertices[
                    (index + 1)
                    % len(vertices)
                ]
            )

            for x, y in (
                bresenham_line(
                    start.x,
                    start.y,
                    end.x,
                    end.y
                )
            ):

                set_pixel(
                    x,
                    y,
                    color
                )

    # -------------------------------------
    # Paint fica por cima
    # -------------------------------------

    for point in getattr(
        scene,
        "paint_pixels",
        []
    ):

        set_pixel(
            point.x,
            point.y,
            _get_color(
                point,
                (20, 20, 20)
            )
        )

    return grid


# =========================================================
# LIMPEZA DE SOBREPOSICAO
# =========================================================


def _remove_pixels_from_fills(
    scene,
    pixels
):
    """
    Quando uma regiao e preenchida novamente,
    remove esses pixels dos fills antigos.

    Assim:
        vermelho -> verde

    realmente substitui a cor, em vez de
    acumular preenchimentos eternamente.
    """

    pixel_set = set(
        pixels
    )

    for region in scene.fills:

        region.pixels = [
            point
            for point
            in region.pixels
            if (
                point.x,
                point.y
            )
            not in pixel_set
        ]

    scene.fills = [
        region
        for region
        in scene.fills
        if region.pixels
    ]


def _remove_paint_pixels(
    scene,
    pixels,
    target_color
):
    """
    Flood Fill pode substituir pixels da
    camada Paint caso eles tenham exatamente
    a cor original da semente.

    Boundary Fill NAO usa esta funcao,
    porque o pincel deve continuar sendo
    tratado como fronteira.
    """

    pixel_set = set(
        pixels
    )

    remaining = []

    for point in getattr(
        scene,
        "paint_pixels",
        []
    ):

        coordinate = (
            point.x,
            point.y
        )

        point_color = _get_color(
            point,
            (20, 20, 20)
        )

        if (
            coordinate in pixel_set
            and
            point_color
            == target_color
        ):
            continue

        remaining.append(
            point
        )

    scene.paint_pixels = (
        remaining
    )


# =========================================================
# APLICACAO
# =========================================================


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
    Aplica Flood Fill ou Boundary Fill.

    Flood Fill:
        usa a cor real da semente.

    Boundary Fill:
        usa objetos + pincel como fronteiras.
    """

    if color is None:

        color = (
            FLOOD_COLOR
            if algorithm == "flood"
            else BOUNDARY_COLOR
        )

    color = tuple(
        color
    )

    if (
        seed_x < 0
        or seed_x >= width
        or seed_y < 0
        or seed_y >= height
    ):
        return 0

    # =====================================
    # FLOOD FILL
    # =====================================

    if algorithm == "flood":

        grid = color_grid(
            scene,
            width,
            height
        )

        target_color = tuple(
            grid[
                seed_y
            ][seed_x]
        )

        # Clicar em uma regiao que ja possui
        # a cor escolhida nao precisa fazer nada.

        if target_color == color:
            return 0

        pixels = flood_fill(
            grid,
            seed_x,
            seed_y,
            replacement_value=color,
            connectivity=connectivity
        )

        if not pixels:
            return 0

        # Substitui fills anteriores.
        _remove_pixels_from_fills(
            scene,
            pixels
        )

        # Se o flood estiver substituindo
        # pixels desenhados com o pincel,
        # remove esses pixels da camada superior.
        _remove_paint_pixels(
            scene,
            pixels,
            target_color
        )

    # =====================================
    # BOUNDARY FILL
    # =====================================

    elif algorithm == "boundary":

        boundaries = object_pixels(
            scene
        )

        seed = (
            seed_x,
            seed_y
        )

        # Clique exatamente sobre a fronteira.
        if seed in boundaries:
            return 0

        pixels = boundary_fill(
            width,
            height,
            seed_x,
            seed_y,
            boundaries,
            filled_pixels=None,
            connectivity=connectivity
        )

        if not pixels:
            return 0

        # Permite repintar uma regiao que
        # ja possuia outro fill.
        _remove_pixels_from_fills(
            scene,
            pixels
        )

    else:

        raise ValueError(
            "Algoritmo deve ser "
            "'flood' ou 'boundary'."
        )

    # =====================================
    # NOVO PREENCHIMENTO
    # =====================================

    region = FillRegion(
        pixels=[
            Point(
                x,
                y
            )
            for x, y
            in pixels
        ],
        algorithm=algorithm,
        connectivity=connectivity,
        color=color
    )

    scene.fills.append(
        region
    )

    return len(
        pixels
    )
