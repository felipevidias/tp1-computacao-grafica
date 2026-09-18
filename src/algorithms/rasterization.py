def _round_pixel(value: float) -> int:
    """
    Arredondamento para a célula lógica mais próxima.

    Como as coordenadas do canvas são não negativas,
    somamos 0.5 antes da conversão para inteiro.
    """
    return int(value + 0.5)


def dda_line(x0: int, y0: int, x1: int, y1: int) -> list[tuple[int, int]]:
    """
    Rasteriza uma reta entre (x0, y0) e (x1, y1)
    usando o algoritmo DDA (Digital Differential Analyzer).

    Retorna uma lista contendo os pixels lógicos
    que representam a reta.

    Nenhuma função pronta de desenho de reta é usada.
    """

    dx = x1 - x0
    dy = y1 - y0

    steps = max(abs(dx), abs(dy))

    # Caso especial: os dois extremos são o mesmo ponto.
    if steps == 0:
        return [(x0, y0)]

    x_increment = dx / steps
    y_increment = dy / steps

    x = float(x0)
    y = float(y0)

    pixels = []

    for _ in range(steps + 1):
        pixel = (
            _round_pixel(x),
            _round_pixel(y)
        )

        # Evita pixels repetidos após arredondamento.
        if not pixels or pixels[-1] != pixel:
            pixels.append(pixel)

        x += x_increment
        y += y_increment

    return pixels


def bresenham_line(
    x0: int,
    y0: int,
    x1: int,
    y1: int
) -> list[tuple[int, int]]:
    """
    Rasteriza uma reta usando o algoritmo de Bresenham.

    A implementação funciona para:
    - retas horizontais;
    - retas verticais;
    - diagonais;
    - inclinação positiva;
    - inclinação negativa;
    - qualquer ordem dos pontos inicial e final.

    Utiliza apenas operações inteiras para a decisão
    do próximo pixel.
    """

    pixels = []

    dx = abs(x1 - x0)
    dy = abs(y1 - y0)

    # Direção em X
    if x0 < x1:
        sx = 1
    else:
        sx = -1

    # Direção em Y
    if y0 < y1:
        sy = 1
    else:
        sy = -1

    # Variável de erro
    error = dx - dy

    x = x0
    y = y0

    while True:

        pixels.append((x, y))

        # Chegamos ao ponto final.
        if x == x1 and y == y1:
            break

        doubled_error = 2 * error

        # Decide se avança em X.
        if doubled_error > -dy:
            error -= dy
            x += sx

        # Decide se avança em Y.
        if doubled_error < dx:
            error += dx
            y += sy

    return pixels


def bresenham_circle(
    xc: int,
    yc: int,
    radius: int
) -> list[tuple[int, int]]:
    """
    Rasteriza uma circunferencia usando o algoritmo
    de Bresenham / ponto medio.

    xc, yc:
        centro da circunferencia.

    radius:
        raio em pixels logicos.

    Retorna os pixels pertencentes a circunferencia.
    """

    if radius < 0:
        raise ValueError("O raio nao pode ser negativo.")

    if radius == 0:
        return [(xc, yc)]

    pixels = []
    seen = set()

    x = 0
    y = radius

    decision = 3 - 2 * radius

    while x <= y:

        symmetric_points = [
            (xc + x, yc + y),
            (xc - x, yc + y),
            (xc + x, yc - y),
            (xc - x, yc - y),

            (xc + y, yc + x),
            (xc - y, yc + x),
            (xc + y, yc - x),
            (xc - y, yc - x),
        ]

        for point in symmetric_points:
            if point not in seen:
                seen.add(point)
                pixels.append(point)

        if decision < 0:

            decision += (
                4 * x + 6
            )

        else:

            decision += (
                4 * (x - y) + 10
            )

            y -= 1

        x += 1

    return pixels
