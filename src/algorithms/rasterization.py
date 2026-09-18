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
