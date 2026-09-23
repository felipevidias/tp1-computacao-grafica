"""
Algoritmos de preenchimento de regioes.

Implementados:
- Flood Fill 4-connected
- Flood Fill 8-connected
- Boundary Fill 4-connected
- Boundary Fill 8-connected

As implementacoes sao iterativas para evitar
estouro da pilha de recursao em regioes grandes.
"""


def get_neighbors(
    x,
    y,
    width,
    height,
    connectivity=4
):
    """
    Retorna vizinhos validos da celula.

    4-connected:
        esquerda, direita, cima, baixo

    8-connected:
        inclui as quatro diagonais
    """

    if connectivity not in (4, 8):
        raise ValueError(
            "Conectividade deve ser 4 ou 8."
        )

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1),
    ]

    if connectivity == 8:
        directions.extend([
            (-1, -1),
            (1, -1),
            (-1, 1),
            (1, 1),
        ])

    result = []

    for dx, dy in directions:
        nx = x + dx
        ny = y + dy

        if (
            0 <= nx < width
            and
            0 <= ny < height
        ):
            result.append(
                (nx, ny)
            )

    return result


def flood_fill(
    grid,
    seed_x,
    seed_y,
    replacement_value,
    connectivity=4
):
    """
    Flood Fill.

    Substitui todos os pixels conectados ao
    pixel semente que possuem o mesmo valor
    inicial da semente.

    O grid e alterado durante a execucao.

    Retorna a lista de pixels preenchidos.
    """

    if not grid:
        return []

    height = len(grid)
    width = len(grid[0])

    if (
        seed_x < 0
        or seed_x >= width
        or seed_y < 0
        or seed_y >= height
    ):
        return []

    target_value = grid[
        seed_y
    ][seed_x]

    if target_value == replacement_value:
        return []

    stack = [
        (seed_x, seed_y)
    ]

    filled = []

    while stack:
        x, y = stack.pop()

        if (
            grid[y][x]
            != target_value
        ):
            continue

        grid[y][x] = (
            replacement_value
        )

        filled.append(
            (x, y)
        )

        for neighbor in get_neighbors(
            x,
            y,
            width,
            height,
            connectivity
        ):
            nx, ny = neighbor

            if (
                grid[ny][nx]
                == target_value
            ):
                stack.append(
                    (nx, ny)
                )

    return filled


def boundary_fill(
    width,
    height,
    seed_x,
    seed_y,
    boundary_pixels,
    filled_pixels=None,
    connectivity=4
):
    """
    Boundary Fill.

    Parte da semente e continua enquanto
    nao encontra um pixel de fronteira.

    boundary_pixels:
        conjunto de pixels que formam as bordas.

    filled_pixels:
        pixels ja preenchidos anteriormente.

    Retorna os novos pixels preenchidos.
    """

    if (
        seed_x < 0
        or seed_x >= width
        or seed_y < 0
        or seed_y >= height
    ):
        return []

    boundary_pixels = set(
        boundary_pixels
    )

    blocked = set(
        filled_pixels or []
    )

    if (
        (seed_x, seed_y)
        in boundary_pixels
        or
        (seed_x, seed_y)
        in blocked
    ):
        return []

    stack = [
        (seed_x, seed_y)
    ]

    visited = set()
    result = []

    while stack:
        x, y = stack.pop()

        point = (
            x,
            y
        )

        if point in visited:
            continue

        visited.add(point)

        if point in boundary_pixels:
            continue

        if point in blocked:
            continue

        result.append(
            point
        )

        for neighbor in get_neighbors(
            x,
            y,
            width,
            height,
            connectivity
        ):
            if neighbor not in visited:
                stack.append(
                    neighbor
                )

    return result
