from src.algorithms.rasterization import dda_line


def test_dda_horizontal():
    result = dda_line(
        1, 2,
        5, 2
    )

    assert result == [
        (1, 2),
        (2, 2),
        (3, 2),
        (4, 2),
        (5, 2),
    ]


def test_dda_vertical():
    result = dda_line(
        3, 1,
        3, 5
    )

    assert result == [
        (3, 1),
        (3, 2),
        (3, 3),
        (3, 4),
        (3, 5),
    ]


def test_dda_diagonal():
    result = dda_line(
        1, 1,
        5, 5
    )

    assert result == [
        (1, 1),
        (2, 2),
        (3, 3),
        (4, 4),
        (5, 5),
    ]


def test_dda_inclinacao():
    result = dda_line(
        0, 0,
        4, 2
    )

    assert result == [
        (0, 0),
        (1, 1),
        (2, 1),
        (3, 2),
        (4, 2),
    ]


def test_dda_sentido_inverso():
    result = dda_line(
        5, 5,
        1, 1
    )

    assert result == [
        (5, 5),
        (4, 4),
        (3, 3),
        (2, 2),
        (1, 1),
    ]


def test_dda_mesmo_ponto():
    result = dda_line(
        7, 9,
        7, 9
    )

    assert result == [
        (7, 9)
    ]


from src.algorithms.rasterization import bresenham_line


def test_bresenham_horizontal():
    assert bresenham_line(1, 2, 5, 2) == [
        (1, 2),
        (2, 2),
        (3, 2),
        (4, 2),
        (5, 2),
    ]


def test_bresenham_vertical():
    assert bresenham_line(3, 1, 3, 5) == [
        (3, 1),
        (3, 2),
        (3, 3),
        (3, 4),
        (3, 5),
    ]


def test_bresenham_diagonal():
    assert bresenham_line(1, 1, 5, 5) == [
        (1, 1),
        (2, 2),
        (3, 3),
        (4, 4),
        (5, 5),
    ]


def test_bresenham_negative():
    assert bresenham_line(0, 4, 4, 0) == [
        (0, 4),
        (1, 3),
        (2, 2),
        (3, 1),
        (4, 0),
    ]


def test_bresenham_reverse():
    assert bresenham_line(5, 5, 1, 1) == [
        (5, 5),
        (4, 4),
        (3, 3),
        (2, 2),
        (1, 1),
    ]


def test_bresenham_single_point():
    assert bresenham_line(7, 9, 7, 9) == [(7, 9)]


from src.algorithms.rasterization import bresenham_circle


def test_circle_radius_zero():
    assert bresenham_circle(
        5,
        5,
        0
    ) == [(5, 5)]


def test_circle_has_axis_points():

    pixels = bresenham_circle(
        10,
        10,
        4
    )

    assert (10, 14) in pixels
    assert (10, 6) in pixels
    assert (14, 10) in pixels
    assert (6, 10) in pixels


def test_circle_symmetry():

    pixels = set(
        bresenham_circle(
            0,
            0,
            5
        )
    )

    for x, y in list(pixels):

        assert (-x, y) in pixels
        assert (x, -y) in pixels
        assert (-x, -y) in pixels


def test_circle_negative_radius():

    import pytest

    with pytest.raises(ValueError):

        bresenham_circle(
            0,
            0,
            -1
        )
