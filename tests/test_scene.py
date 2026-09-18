from src.core.scene import Scene


def test_polygon_requires_three_vertices():

    scene = Scene()

    scene.add_polygon_vertex(1, 1)
    scene.add_polygon_vertex(5, 1)

    result = scene.finish_polygon()

    assert result is False
    assert len(scene.polygons) == 0


def test_create_polygon():

    scene = Scene()

    scene.add_polygon_vertex(1, 1)
    scene.add_polygon_vertex(5, 1)
    scene.add_polygon_vertex(3, 5)

    result = scene.finish_polygon()

    assert result is True
    assert len(scene.polygons) == 1
    assert len(scene.polygons[0].vertices) == 3


def test_polygon_pending_is_cleared():

    scene = Scene()

    scene.add_polygon_vertex(1, 1)
    scene.add_polygon_vertex(5, 1)
    scene.add_polygon_vertex(3, 5)

    scene.finish_polygon()

    assert scene.pending_polygon_vertices == []


def test_select_point_inside_rectangle():

    scene = Scene()

    scene.add_point(5, 5)
    scene.add_point(20, 20)

    scene.select_rectangle(
        0,
        0,
        10,
        10
    )

    assert scene.points[0].selected is True
    assert scene.points[1].selected is False


def test_selection_works_in_reverse_direction():

    scene = Scene()

    scene.add_point(5, 5)

    scene.select_rectangle(
        10,
        10,
        0,
        0
    )

    assert scene.points[0].selected is True


def test_select_line():

    scene = Scene()

    scene.start_or_finish_line(
        2,
        2,
        "bresenham"
    )

    scene.start_or_finish_line(
        8,
        8,
        "bresenham"
    )

    scene.select_rectangle(
        4,
        4,
        6,
        6
    )

    assert (
        scene.bresenham_lines[0].selected
        is True
    )


def test_select_circle():

    scene = Scene()

    scene.start_or_finish_circle(
        10,
        10
    )

    scene.start_or_finish_circle(
        15,
        10
    )

    scene.select_rectangle(
        13,
        8,
        17,
        12
    )

    assert (
        scene.circles[0].selected
        is True
    )


def test_select_polygon():

    scene = Scene()

    scene.add_polygon_vertex(
        2,
        2
    )

    scene.add_polygon_vertex(
        8,
        2
    )

    scene.add_polygon_vertex(
        5,
        8
    )

    scene.finish_polygon()

    scene.select_rectangle(
        4,
        4,
        6,
        6
    )

    assert (
        scene.polygons[0].selected
        is True
    )


def test_clear_selection():

    scene = Scene()

    scene.add_point(
        5,
        5
    )

    scene.select_rectangle(
        0,
        0,
        10,
        10
    )

    assert (
        scene.selected_count()
        == 1
    )

    scene.clear_selection()

    assert (
        scene.selected_count()
        == 0
    )
