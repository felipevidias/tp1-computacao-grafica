"""
Algoritmos de recorte de retas.

Implementados:
- Cohen-Sutherland
- Liang-Barsky

Nenhuma funcao pronta de clipping grafico e utilizada.
"""


# =========================================================
# COHEN-SUTHERLAND
# =========================================================

INSIDE = 0
LEFT = 1
RIGHT = 2
BOTTOM = 4
TOP = 8


def compute_outcode(
    x: float,
    y: float,
    xmin: float,
    ymin: float,
    xmax: float,
    ymax: float,
) -> int:
    """
    Calcula o codigo de regiao de Cohen-Sutherland.

    Bits:

        LEFT   = 0001
        RIGHT  = 0010
        BOTTOM = 0100
        TOP    = 1000

    O ponto dentro da janela possui codigo 0000.
    """

    code = INSIDE

    if x < xmin:
        code |= LEFT

    elif x > xmax:
        code |= RIGHT

    if y < ymin:
        code |= BOTTOM

    elif y > ymax:
        code |= TOP

    return code


def cohen_sutherland(
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    xmin: float,
    ymin: float,
    xmax: float,
    ymax: float,
):
    """
    Recorta o segmento usando Cohen-Sutherland.

    Retorno:

        ((x0, y0), (x1, y1))

    se algum trecho da reta permanecer dentro da janela.

    Retorna None quando o segmento for totalmente rejeitado.
    """

    if xmin > xmax:
        xmin, xmax = xmax, xmin

    if ymin > ymax:
        ymin, ymax = ymax, ymin

    code0 = compute_outcode(
        x0,
        y0,
        xmin,
        ymin,
        xmax,
        ymax,
    )

    code1 = compute_outcode(
        x1,
        y1,
        xmin,
        ymin,
        xmax,
        ymax,
    )

    while True:

        # -----------------------------------------
        # Aceitacao trivial
        # -----------------------------------------

        if (code0 | code1) == 0:

            return (
                (x0, y0),
                (x1, y1),
            )

        # -----------------------------------------
        # Rejeicao trivial
        # -----------------------------------------

        if (code0 & code1) != 0:

            return None

        # Pelo menos um extremo esta fora.
        code_out = (
            code0
            if code0 != 0
            else code1
        )

        # -----------------------------------------
        # Intersecao com TOP
        # -----------------------------------------

        if code_out & TOP:

            if y1 == y0:
                return None

            x = (
                x0
                + (x1 - x0)
                * (ymax - y0)
                / (y1 - y0)
            )

            y = ymax

        # -----------------------------------------
        # Intersecao com BOTTOM
        # -----------------------------------------

        elif code_out & BOTTOM:

            if y1 == y0:
                return None

            x = (
                x0
                + (x1 - x0)
                * (ymin - y0)
                / (y1 - y0)
            )

            y = ymin

        # -----------------------------------------
        # Intersecao com RIGHT
        # -----------------------------------------

        elif code_out & RIGHT:

            if x1 == x0:
                return None

            y = (
                y0
                + (y1 - y0)
                * (xmax - x0)
                / (x1 - x0)
            )

            x = xmax

        # -----------------------------------------
        # Intersecao com LEFT
        # -----------------------------------------

        else:

            if x1 == x0:
                return None

            y = (
                y0
                + (y1 - y0)
                * (xmin - x0)
                / (x1 - x0)
            )

            x = xmin

        # Substitui o extremo externo
        # pelo ponto de intersecao.

        if code_out == code0:

            x0 = x
            y0 = y

            code0 = compute_outcode(
                x0,
                y0,
                xmin,
                ymin,
                xmax,
                ymax,
            )

        else:

            x1 = x
            y1 = y

            code1 = compute_outcode(
                x1,
                y1,
                xmin,
                ymin,
                xmax,
                ymax,
            )


# =========================================================
# LIANG-BARSKY
# =========================================================


def liang_barsky(
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    xmin: float,
    ymin: float,
    xmax: float,
    ymax: float,
):
    """
    Recorta uma reta usando o algoritmo Liang-Barsky.

    Forma parametrica:

        P(t) = P0 + t(P1 - P0)

    com:

        0 <= t <= 1

    Retorna:

        ((x0, y0), (x1, y1))

    ou None caso a reta seja totalmente rejeitada.
    """

    if xmin > xmax:
        xmin, xmax = xmax, xmin

    if ymin > ymax:
        ymin, ymax = ymax, ymin

    dx = x1 - x0
    dy = y1 - y0

    # p representa a direcao em relacao
    # a cada fronteira.
    p = (
        -dx,
        dx,
        -dy,
        dy,
    )

    # q representa a distancia do ponto inicial
    # ate cada fronteira.
    q = (
        x0 - xmin,
        xmax - x0,
        y0 - ymin,
        ymax - y0,
    )

    t_enter = 0.0
    t_exit = 1.0

    for pi, qi in zip(p, q):

        # Reta paralela a esta fronteira.
        if pi == 0:

            # Fora da janela.
            if qi < 0:
                return None

            # Dentro ou sobre a fronteira:
            # nenhuma restricao nova.
            continue

        r = qi / pi

        # -----------------------------------------
        # Fronteira de entrada
        # -----------------------------------------

        if pi < 0:

            if r > t_exit:
                return None

            if r > t_enter:
                t_enter = r

        # -----------------------------------------
        # Fronteira de saida
        # -----------------------------------------

        else:

            if r < t_enter:
                return None

            if r < t_exit:
                t_exit = r

    clipped_x0 = (
        x0
        + t_enter * dx
    )

    clipped_y0 = (
        y0
        + t_enter * dy
    )

    clipped_x1 = (
        x0
        + t_exit * dx
    )

    clipped_y1 = (
        y0
        + t_exit * dy
    )

    return (
        (
            clipped_x0,
            clipped_y0,
        ),
        (
            clipped_x1,
            clipped_y1,
        ),
    )
