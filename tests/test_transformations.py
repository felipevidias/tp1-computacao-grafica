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

from src.core.scene import Scene

from src.core.transform_controller import (
    reflect_selected,
    rotate_selected,
    scale_selected,
    translate_selected,
)


# =========================================================
# MATRIZES
# =========================================================


def test_translation_matrix():

    matrix = translation_matrix(
        3,
        -1
    )

    assert apply_matrix(
        1,
        2,
        matrix
    ) == (
        4,
        1
    )


def test_rotation_90_degrees():

    matrix = rotation_matrix(
        90
    )

    assert apply_matrix(
        1,
        0,
        matrix
    ) == (
        0,
        1
    )


def test_scale_matrix():

    matrix = scale_matrix(
        2,
        3
    )

    assert apply_matrix(
        2,
        4,
        matrix
    ) == (
        4,
        12
    )


def test_reflection_x():

    assert apply_matrix(
        4,
        3,
        reflection_x_matrix()
    ) == (
        4,
        -3
    )


def test_reflection_y():

    assert apply_matrix(
        4,
        3,
        reflection_y_matrix()
    ) == (
        -4,
        3
    )


def test_reflection_xy():

    assert apply_matrix(
        4,
        3,
        reflection_xy_matrix()
    ) == (
        -4,
        -3
    )


def test_rotation_around_pivot():

    matrix = around_pivot(
        rotation_matrix(90),
        1,
        1
    )

    assert apply_matrix(
        2,
        1,
        matrix
    ) == (
        1,
        2
    )


# =========================================================
# OBJETOS DA CENA
# =========================================================


def test_translate_only_selected_point():

    scene = Scene()

    scene.add_point(
        2,
        3
    )

    scene.add_point(
        10,
        10
    )

    scene.points[0].selected = True

    translate_selected(
        scene,
        4,
        2
    )

    assert (
        scene.points[0].x,
        scene.points[0].y
    ) == (
        6,
        5
    )

    assert (
        scene.points[1].x,
        scene.points[1].y
    ) == (
        10,
        10
    )


def test_rotate_selected_line():

    scene = Scene()

    scene.start_or_finish_line(
        2,
        2,
        "bresenham"
    )

    scene.start_or_finish_line(
        4,
        2,
        "bresenham"
    )

    line = scene.bresenham_lines[0]

    line.selected = True

    rotate_selected(
        scene,
        90
    )

    # Centro da reta = (3, 2).
    #
    # Rotacao positiva e mostrada
    # anti-horaria na tela.

    assert (
        line.start.x,
        line.start.y
    ) == (
        3,
        3
    )

    assert (
        line.end.x,
        line.end.y
    ) == (
        3,
        1
    )


def test_scale_selected_polygon():

    scene = Scene()

    scene.add_polygon_vertex(
        2,
        2
    )

    scene.add_polygon_vertex(
        4,
        2
    )

    scene.add_polygon_vertex(
        4,
        4
    )

    scene.add_polygon_vertex(
        2,
        4
    )

    scene.finish_polygon()

    polygon = scene.polygons[0]

    polygon.selected = True

    result = scale_selected(
        scene,
        2,
        2
    )

    coordinates = {
        (vertex.x, vertex.y)
        for vertex
        in polygon.vertices
    }

    assert coordinates == {
        (1, 1),
        (5, 1),
        (5, 5),
        (1, 5),
    }

    assert (
        result["skipped_circles"]
        == 0
    )


def test_reflect_point_across_x_axis():

    scene = Scene()

    scene.add_point(
        4,
        6
    )

    scene.points[0].selected = True

    # Eixo X localizado em y = 10.
    reflect_selected(
        scene,
        "x",
        origin_x=0,
        origin_y=10
    )

    assert (
        scene.points[0].x,
        scene.points[0].y
    ) == (
        4,
        14
    )


def test_no_selected_objects():

    scene = Scene()

    scene.add_point(
        3,
        3
    )

    affected = translate_selected(
        scene,
        10,
        10
    )

    assert affected == 0

    assert (
        scene.points[0].x,
        scene.points[0].y
    ) == (
        3,
        3
    )


def test_translate_selected_circle():

    scene = Scene()

    scene.start_or_finish_circle(
        10,
        10
    )

    scene.start_or_finish_circle(
        13,
        10
    )

    circle = scene.circles[0]

    circle.selected = True

    translate_selected(
        scene,
        2,
        -1
    )

    assert (
        circle.center.x,
        circle.center.y
    ) == (
        12,
        9
    )

    assert circle.radius == 3


def test_uniform_scale_circle():

    scene = Scene()

    scene.start_or_finish_circle(
        10,
        10
    )

    scene.start_or_finish_circle(
        13,
        10
    )

    circle = scene.circles[0]

    circle.selected = True

    result = scale_selected(
        scene,
        2,
        2
    )

    assert (
        circle.center.x,
        circle.center.y
    ) == (
        10,
        10
    )

    assert circle.radius == 6

    assert (
        result["skipped_circles"]
        == 0
    )


def test_nonuniform_scale_skips_circle():

    scene = Scene()

    scene.start_or_finish_circle(
        10,
        10
    )

    scene.start_or_finish_circle(
        13,
        10
    )

    circle = scene.circles[0]

    circle.selected = True

    result = scale_selected(
        scene,
        2,
        1
    )

    assert circle.radius == 3

    assert (
        circle.center.x,
        circle.center.y
    ) == (
        10,
        10
    )

    assert (
        result["skipped_circles"]
        == 1
    )


def test_reflect_selected_polygon_y():

    scene = Scene()

    scene.add_polygon_vertex(
        6,
        1
    )

    scene.add_polygon_vertex(
        8,
        1
    )

    scene.add_polygon_vertex(
        7,
        3
    )

    scene.finish_polygon()

    polygon = scene.polygons[0]

    polygon.selected = True

    reflect_selected(
        scene,
        "y",
        origin_x=5,
        origin_y=0
    )

    coordinates = {
        (
            vertex.x,
            vertex.y
        )
        for vertex
        in polygon.vertices
    }

    assert coordinates == {
        (4, 1),
        (2, 1),
        (3, 3),
    }
