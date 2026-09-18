import math


Matrix3 = tuple[
    tuple[float, float, float],
    tuple[float, float, float],
    tuple[float, float, float],
]


def _round_coordinate(value: float) -> int:
    """
    Arredonda coordenadas para a matriz discreta de pixels.

    Diferente do round() nativo, evita o comportamento
    de arredondamento para o par mais próximo.
    """

    if value >= 0:
        return math.floor(value + 0.5)

    return math.ceil(value - 0.5)


def identity_matrix() -> Matrix3:
    """
    Matriz identidade 3x3.
    """

    return (
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
    )


def multiply_matrices(
    a: Matrix3,
    b: Matrix3
) -> Matrix3:
    """
    Multiplicacao matricial 3x3.

    Retorna:
        a * b
    """

    result = []

    for row in range(3):

        result_row = []

        for column in range(3):

            value = sum(
                a[row][k] * b[k][column]
                for k in range(3)
            )

            result_row.append(value)

        result.append(
            tuple(result_row)
        )

    return tuple(result)


def apply_matrix(
    x: float,
    y: float,
    matrix: Matrix3
) -> tuple[int, int]:
    """
    Aplica uma matriz homogenea 3x3 ao ponto (x, y).

    O ponto e representado por:

        [x]
        [y]
        [1]
    """

    new_x = (
        matrix[0][0] * x
        + matrix[0][1] * y
        + matrix[0][2]
    )

    new_y = (
        matrix[1][0] * x
        + matrix[1][1] * y
        + matrix[1][2]
    )

    w = (
        matrix[2][0] * x
        + matrix[2][1] * y
        + matrix[2][2]
    )

    if w == 0:
        raise ValueError(
            "Coordenada homogenea w nao pode ser zero."
        )

    new_x /= w
    new_y /= w

    return (
        _round_coordinate(new_x),
        _round_coordinate(new_y),
    )


# =========================================================
# TRANSLACAO
# =========================================================


def translation_matrix(
    dx: float,
    dy: float
) -> Matrix3:
    """
    Matriz de translacao:

        [1  0  dx]
        [0  1  dy]
        [0  0   1]
    """

    return (
        (1.0, 0.0, dx),
        (0.0, 1.0, dy),
        (0.0, 0.0, 1.0),
    )


# =========================================================
# ROTACAO
# =========================================================


def rotation_matrix(
    angle_degrees: float
) -> Matrix3:
    """
    Matriz de rotacao 2D.

    Usa a convencao matematica cartesiana.
    """

    angle = math.radians(
        angle_degrees
    )

    cos_angle = math.cos(
        angle
    )

    sin_angle = math.sin(
        angle
    )

    return (
        (
            cos_angle,
            -sin_angle,
            0.0
        ),
        (
            sin_angle,
            cos_angle,
            0.0
        ),
        (
            0.0,
            0.0,
            1.0
        ),
    )


# =========================================================
# ESCALA
# =========================================================


def scale_matrix(
    sx: float,
    sy: float
) -> Matrix3:
    """
    Matriz de escala:

        [sx  0   0]
        [0   sy  0]
        [0   0   1]
    """

    return (
        (sx, 0.0, 0.0),
        (0.0, sy, 0.0),
        (0.0, 0.0, 1.0),
    )


# =========================================================
# REFLEXOES
# =========================================================


def reflection_x_matrix() -> Matrix3:
    """
    Reflexao em relacao ao eixo X.

        x' =  x
        y' = -y
    """

    return (
        (1.0, 0.0, 0.0),
        (0.0, -1.0, 0.0),
        (0.0, 0.0, 1.0),
    )


def reflection_y_matrix() -> Matrix3:
    """
    Reflexao em relacao ao eixo Y.

        x' = -x
        y' =  y
    """

    return (
        (-1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
    )


def reflection_xy_matrix() -> Matrix3:
    """
    Reflexao simultanea nos eixos X e Y.

        x' = -x
        y' = -y
    """

    return (
        (-1.0, 0.0, 0.0),
        (0.0, -1.0, 0.0),
        (0.0, 0.0, 1.0),
    )


# =========================================================
# TRANSFORMACAO EM TORNO DE UM PIVO
# =========================================================


def around_pivot(
    transformation: Matrix3,
    pivot_x: float,
    pivot_y: float
) -> Matrix3:
    """
    Aplica uma transformacao em torno de um pivo.

    Sequencia:

        1. leva o pivo para a origem;
        2. aplica a transformacao;
        3. retorna para a posicao original.

    Matematicamente:

        T(p) * M * T(-p)
    """

    move_to_origin = translation_matrix(
        -pivot_x,
        -pivot_y
    )

    move_back = translation_matrix(
        pivot_x,
        pivot_y
    )

    return multiply_matrices(
        move_back,
        multiply_matrices(
            transformation,
            move_to_origin
        )
    )
