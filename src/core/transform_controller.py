from src.algorithms.transformations import (
    apply_matrix,
    around_pivot,
    reflection_x_matrix,
    reflection_xy_matrix,
    reflection_y_matrix,
    rotation_matrix,
    scale_matrix,
    translation_matrix,
)


def _selected_points(scene):
    """
    Retorna referencias aos pontos pertencentes
    aos objetos selecionados.

    Usa id() para evitar transformar duas vezes
    uma mesma referencia caso ela seja compartilhada.
    """

    points = []
    seen = set()

    def add(point):

        identifier = id(point)

        if identifier not in seen:

            seen.add(identifier)

            points.append(point)

    # Pontos independentes.
    for point in scene.points:

        if point.selected:
            add(point)

    # Retas DDA.
    for line in scene.dda_lines:

        if line.selected:

            add(line.start)
            add(line.end)

    # Retas Bresenham.
    for line in scene.bresenham_lines:

        if line.selected:

            add(line.start)
            add(line.end)

    # Poligonos.
    for polygon in scene.polygons:

        if polygon.selected:

            for vertex in polygon.vertices:
                add(vertex)

    return points


def _selected_circles(scene):

    return [
        circle
        for circle in scene.circles
        if circle.selected
    ]


def selection_bounds(scene):
    """
    Calcula a bounding box de todos os
    objetos selecionados.

    Retorna:

        min_x, min_y, max_x, max_y

    ou None caso nada esteja selecionado.
    """

    coordinates = []

    for point in _selected_points(scene):

        coordinates.append(
            (point.x, point.y)
        )

    for circle in _selected_circles(scene):

        coordinates.extend([
            (
                circle.center.x
                - circle.radius,
                circle.center.y
                - circle.radius
            ),
            (
                circle.center.x
                + circle.radius,
                circle.center.y
                + circle.radius
            ),
        ])

    if not coordinates:
        return None

    xs = [
        coordinate[0]
        for coordinate in coordinates
    ]

    ys = [
        coordinate[1]
        for coordinate in coordinates
    ]

    return (
        min(xs),
        min(ys),
        max(xs),
        max(ys)
    )


def selection_center(scene):
    """
    Centro geometrico da bounding box
    dos objetos selecionados.
    """

    bounds = selection_bounds(
        scene
    )

    if bounds is None:
        return None

    min_x, min_y, max_x, max_y = bounds

    return (
        (min_x + max_x) / 2,
        (min_y + max_y) / 2,
    )


def _apply_to_points(
    scene,
    matrix
):

    points = _selected_points(
        scene
    )

    for point in points:

        point.x, point.y = apply_matrix(
            point.x,
            point.y,
            matrix
        )

    return len(points)


def translate_selected(
    scene,
    dx: float,
    dy: float
):
    """
    Translacao dos objetos selecionados.
    """

    matrix = translation_matrix(
        dx,
        dy
    )

    affected_points = _apply_to_points(
        scene,
        matrix
    )

    affected_circles = 0

    for circle in _selected_circles(scene):

        (
            circle.center.x,
            circle.center.y
        ) = apply_matrix(
            circle.center.x,
            circle.center.y,
            matrix
        )

        affected_circles += 1

    return (
        affected_points
        + affected_circles
    )


def rotate_selected(
    scene,
    angle_degrees: float
):
    """
    Rotaciona os objetos selecionados
    ao redor do centro da selecao.

    Como o eixo Y da tela cresce para baixo,
    usamos o angulo negativo para que um
    angulo positivo seja visualmente
    anti-horario.
    """

    center = selection_center(
        scene
    )

    if center is None:
        return 0

    pivot_x, pivot_y = center

    matrix = around_pivot(
        rotation_matrix(
            -angle_degrees
        ),
        pivot_x,
        pivot_y
    )

    affected_points = _apply_to_points(
        scene,
        matrix
    )

    affected_circles = 0

    for circle in _selected_circles(scene):

        (
            circle.center.x,
            circle.center.y
        ) = apply_matrix(
            circle.center.x,
            circle.center.y,
            matrix
        )

        # Rotacionar uma circunferencia em torno
        # de seu centro nao altera seu raio.

        affected_circles += 1

    return (
        affected_points
        + affected_circles
    )


def scale_selected(
    scene,
    sx: float,
    sy: float
):
    """
    Aplica escala em torno do centro
    da selecao.

    Circunferencias aceitam escala uniforme.
    Uma escala nao uniforme transformaria a
    circunferencia em elipse; nesse caso ela
    nao e modificada e e contabilizada como
    ignorada.
    """

    center = selection_center(
        scene
    )

    if center is None:

        return {
            "affected": 0,
            "skipped_circles": 0
        }

    pivot_x, pivot_y = center

    matrix = around_pivot(
        scale_matrix(
            sx,
            sy
        ),
        pivot_x,
        pivot_y
    )

    affected_points = _apply_to_points(
        scene,
        matrix
    )

    affected_circles = 0
    skipped_circles = 0

    for circle in _selected_circles(scene):

        # Circunferencia so permanece circunferencia
        # se |sx| == |sy|.
        if abs(
            abs(sx) - abs(sy)
        ) > 1e-9:

            skipped_circles += 1
            continue

        (
            circle.center.x,
            circle.center.y
        ) = apply_matrix(
            circle.center.x,
            circle.center.y,
            matrix
        )

        circle.radius = max(
            0,
            round(
                circle.radius
                * abs(sx)
            )
        )

        affected_circles += 1

    return {
        "affected": (
            affected_points
            + affected_circles
        ),
        "skipped_circles": (
            skipped_circles
        )
    }


def reflect_selected(
    scene,
    axis: str,
    origin_x: float,
    origin_y: float
):
    """
    Reflexao em relacao aos eixos cartesianos
    que passam pela origem informada.

    axis:
        "x"
        "y"
        "xy"
    """

    if axis == "x":

        base_matrix = (
            reflection_x_matrix()
        )

    elif axis == "y":

        base_matrix = (
            reflection_y_matrix()
        )

    elif axis == "xy":

        base_matrix = (
            reflection_xy_matrix()
        )

    else:

        raise ValueError(
            "Eixo deve ser 'x', 'y' ou 'xy'."
        )

    matrix = around_pivot(
        base_matrix,
        origin_x,
        origin_y
    )

    affected_points = _apply_to_points(
        scene,
        matrix
    )

    affected_circles = 0

    for circle in _selected_circles(scene):

        (
            circle.center.x,
            circle.center.y
        ) = apply_matrix(
            circle.center.x,
            circle.center.y,
            matrix
        )

        affected_circles += 1

    return (
        affected_points
        + affected_circles
    )
