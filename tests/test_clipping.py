import pytest

from src.algorithms.clipping import (
    BOTTOM,
    INSIDE,
    LEFT,
    RIGHT,
    TOP,
    cohen_sutherland,
    compute_outcode,
    liang_barsky,
)


# =========================================================
# AUXILIAR
# =========================================================


def assert_segment_close(
    result,
    expected
):

    assert result is not None

    assert result[0][0] == pytest.approx(
        expected[0][0]
    )

    assert result[0][1] == pytest.approx(
        expected[0][1]
    )

    assert result[1][0] == pytest.approx(
        expected[1][0]
    )

    assert result[1][1] == pytest.approx(
        expected[1][1]
    )


WINDOW = (
    2,
    2,
    8,
    8
)


# =========================================================
# OUTCODES
# =========================================================


def test_outcode_inside():

    assert compute_outcode(
        5,
        5,
        *WINDOW
    ) == INSIDE


def test_outcode_left():

    assert compute_outcode(
        1,
        5,
        *WINDOW
    ) & LEFT


def test_outcode_right():

    assert compute_outcode(
        9,
        5,
        *WINDOW
    ) & RIGHT


def test_outcode_bottom():

    assert compute_outcode(
        5,
        1,
        *WINDOW
    ) & BOTTOM


def test_outcode_top():

    assert compute_outcode(
        5,
        9,
        *WINDOW
    ) & TOP


def test_outcode_corner():

    code = compute_outcode(
        1,
        9,
        *WINDOW
    )

    assert code & LEFT
    assert code & TOP


# =========================================================
# COHEN-SUTHERLAND
# =========================================================


def test_cohen_line_inside():

    result = cohen_sutherland(
        3,
        3,
        7,
        7,
        *WINDOW
    )

    assert_segment_close(
        result,
        (
            (3, 3),
            (7, 7),
        )
    )


def test_cohen_line_outside():

    result = cohen_sutherland(
        0,
        0,
        1,
        1,
        *WINDOW
    )

    assert result is None


def test_cohen_horizontal_crossing():

    result = cohen_sutherland(
        0,
        5,
        10,
        5,
        *WINDOW
    )

    assert_segment_close(
        result,
        (
            (2, 5),
            (8, 5),
        )
    )


def test_cohen_vertical_crossing():

    result = cohen_sutherland(
        5,
        0,
        5,
        10,
        *WINDOW
    )

    assert_segment_close(
        result,
        (
            (5, 2),
            (5, 8),
        )
    )


def test_cohen_diagonal_crossing():

    result = cohen_sutherland(
        0,
        0,
        10,
        10,
        *WINDOW
    )

    assert_segment_close(
        result,
        (
            (2, 2),
            (8, 8),
        )
    )


def test_cohen_reversed_window():

    result = cohen_sutherland(
        0,
        5,
        10,
        5,
        8,
        8,
        2,
        2
    )

    assert_segment_close(
        result,
        (
            (2, 5),
            (8, 5),
        )
    )


# =========================================================
# LIANG-BARSKY
# =========================================================


def test_liang_line_inside():

    result = liang_barsky(
        3,
        3,
        7,
        7,
        *WINDOW
    )

    assert_segment_close(
        result,
        (
            (3, 3),
            (7, 7),
        )
    )


def test_liang_line_outside():

    result = liang_barsky(
        0,
        0,
        1,
        1,
        *WINDOW
    )

    assert result is None


def test_liang_horizontal_crossing():

    result = liang_barsky(
        0,
        5,
        10,
        5,
        *WINDOW
    )

    assert_segment_close(
        result,
        (
            (2, 5),
            (8, 5),
        )
    )


def test_liang_vertical_crossing():

    result = liang_barsky(
        5,
        0,
        5,
        10,
        *WINDOW
    )

    assert_segment_close(
        result,
        (
            (5, 2),
            (5, 8),
        )
    )


def test_liang_diagonal_crossing():

    result = liang_barsky(
        0,
        0,
        10,
        10,
        *WINDOW
    )

    assert_segment_close(
        result,
        (
            (2, 2),
            (8, 8),
        )
    )


def test_liang_parallel_inside():

    result = liang_barsky(
        3,
        5,
        7,
        5,
        *WINDOW
    )

    assert_segment_close(
        result,
        (
            (3, 5),
            (7, 5),
        )
    )


def test_liang_parallel_outside():

    result = liang_barsky(
        3,
        10,
        7,
        10,
        *WINDOW
    )

    assert result is None


def test_liang_reversed_window():

    result = liang_barsky(
        0,
        5,
        10,
        5,
        8,
        8,
        2,
        2
    )

    assert_segment_close(
        result,
        (
            (2, 5),
            (8, 5),
        )
    )


# =========================================================
# COMPARACAO DOS DOIS ALGORITMOS
# =========================================================


@pytest.mark.parametrize(
    "segment",
    [
        (0, 5, 10, 5),
        (5, 0, 5, 10),
        (0, 0, 10, 10),
        (3, 3, 7, 7),
        (1, 4, 9, 6),
        (9, 1, 1, 9),
    ]
)
def test_algorithms_produce_same_result(
    segment
):

    cohen = cohen_sutherland(
        *segment,
        *WINDOW
    )

    liang = liang_barsky(
        *segment,
        *WINDOW
    )

    if cohen is None:

        assert liang is None
        return

    assert liang is not None

    assert_segment_close(
        liang,
        cohen
    )
