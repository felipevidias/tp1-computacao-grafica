from src.algorithms.filling import (
    boundary_fill,
    flood_fill,
    get_neighbors,
)

from src.core.fill_controller import (
    apply_fill,
)

from src.core.persistence import (
    load_scene,
    save_scene,
)

from src.core.scene import Scene


def test_neighbors_4():

    result = get_neighbors(
        1,
        1,
        3,
        3,
        4
    )

    assert len(result) == 4


def test_neighbors_8():

    result = get_neighbors(
        1,
        1,
        3,
        3,
        8
    )

    assert len(result) == 8


def test_flood_fill_closed_region():

    grid = [
        [1, 1, 1, 1, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 1, 1, 1, 1],
    ]

    pixels = flood_fill(
        grid,
        2,
        2,
        9,
        4
    )

    assert len(pixels) == 9


def test_flood_fill_connectivity():

    grid4 = [
        [0, 1, 1],
        [1, 0, 1],
        [1, 1, 0],
    ]

    grid8 = [
        row[:]
        for row in grid4
    ]

    result4 = flood_fill(
        grid4,
        0,
        0,
        9,
        4
    )

    result8 = flood_fill(
        grid8,
        0,
        0,
        9,
        8
    )

    assert len(result4) == 1
    assert len(result8) == 3


def test_boundary_fill_closed_region():

    boundary = set()

    for i in range(5):
        boundary.add((i, 0))
        boundary.add((i, 4))
        boundary.add((0, i))
        boundary.add((4, i))

    pixels = boundary_fill(
        5,
        5,
        2,
        2,
        boundary,
        connectivity=4
    )

    assert len(pixels) == 9


def test_boundary_fill_seed_on_border():

    boundary = {
        (2, 2)
    }

    pixels = boundary_fill(
        5,
        5,
        2,
        2,
        boundary,
        connectivity=8
    )

    assert pixels == []


def build_square_scene():

    scene = Scene()

    scene.add_polygon_vertex(
        2,
        2
    )

    scene.add_polygon_vertex(
        6,
        2
    )

    scene.add_polygon_vertex(
        6,
        6
    )

    scene.add_polygon_vertex(
        2,
        6
    )

    scene.finish_polygon()

    return scene


def test_controller_flood_fill():

    scene = build_square_scene()

    count = apply_fill(
        scene,
        4,
        4,
        10,
        10,
        "flood",
        4
    )

    assert count == 9
    assert len(scene.fills) == 1

    assert (
        scene.fills[0].algorithm
        == "flood"
    )


def test_controller_boundary_fill():

    scene = build_square_scene()

    count = apply_fill(
        scene,
        4,
        4,
        10,
        10,
        "boundary",
        8
    )

    assert count == 9
    assert len(scene.fills) == 1

    assert (
        scene.fills[0].connectivity
        == 8
    )


def test_fill_persistence(
    tmp_path
):

    scene = build_square_scene()

    apply_fill(
        scene,
        4,
        4,
        10,
        10,
        "flood",
        4
    )

    path = (
        tmp_path
        / "scene.json"
    )

    save_scene(
        scene,
        path
    )

    loaded = load_scene(
        path
    )

    assert len(
        loaded.fills
    ) == 1

    assert len(
        loaded.fills[0].pixels
    ) == 9

    assert (
        loaded.fills[0].algorithm
        == "flood"
    )


def test_paint_pixels_are_boundary():

    from src.core.fill_controller import (
        apply_fill,
    )

    from src.core.paint_controller import (
        paint_brush,
    )

    scene = Scene()

    # Quadrado criado manualmente pelo pincel.
    for x in range(2, 7):

        paint_brush(
            scene,
            x,
            2,
            (0, 0, 255),
            1,
            10,
            10
        )

        paint_brush(
            scene,
            x,
            6,
            (0, 0, 255),
            1,
            10,
            10
        )

    for y in range(2, 7):

        paint_brush(
            scene,
            2,
            y,
            (0, 0, 255),
            1,
            10,
            10
        )

        paint_brush(
            scene,
            6,
            y,
            (0, 0, 255),
            1,
            10,
            10
        )

    count = apply_fill(
        scene,
        4,
        4,
        10,
        10,
        "boundary",
        4,
        color=(
            255,
            0,
            0
        )
    )

    # Interior 3x3.
    assert count == 9


def test_boundary_fill_can_recolor_region():

    from src.core.fill_controller import (
        apply_fill,
    )

    scene = build_square_scene()

    first = apply_fill(
        scene,
        4,
        4,
        10,
        10,
        "boundary",
        4,
        color=(
            255,
            0,
            0
        )
    )

    second = apply_fill(
        scene,
        4,
        4,
        10,
        10,
        "boundary",
        4,
        color=(
            0,
            255,
            0
        )
    )

    assert first == 9
    assert second == 9

    assert (
        scene.fills[-1].color
        == (
            0,
            255,
            0
        )
    )


def test_flood_fill_uses_actual_color():

    from src.core.fill_controller import (
        apply_fill,
    )

    from src.core.paint_controller import (
        paint_brush,
    )

    scene = Scene()

    # Tres pixels vermelhos conectados.
    for x in range(3):

        paint_brush(
            scene,
            x,
            0,
            (
                255,
                0,
                0
            ),
            1,
            10,
            10
        )

    # Um azul logo ao lado.
    paint_brush(
        scene,
        3,
        0,
        (
            0,
            0,
            255
        ),
        1,
        10,
        10
    )

    count = apply_fill(
        scene,
        0,
        0,
        10,
        10,
        "flood",
        4,
        color=(
            0,
            255,
            0
        )
    )

    assert count == 3
