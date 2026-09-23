from src.core.paint_controller import (
    delete_selected,
    erase_brush,
    paint_brush,
    recolor_selected,
    sample_scene_color,
)

from src.core.persistence import (
    load_scene,
    save_scene,
)

from src.core.scene import Scene


def test_brush_single_pixel():

    scene = Scene()

    count = paint_brush(
        scene,
        3,
        4,
        (255, 0, 0),
        1,
        10,
        10
    )

    assert count == 1
    assert len(
        scene.paint_pixels
    ) == 1

    assert (
        scene.paint_pixels[0].color
        == (255, 0, 0)
    )


def test_brush_size_three():

    scene = Scene()

    paint_brush(
        scene,
        5,
        5,
        (0, 255, 0),
        3,
        20,
        20
    )

    assert len(
        scene.paint_pixels
    ) == 9


def test_brush_repaints_pixel():

    scene = Scene()

    paint_brush(
        scene,
        2,
        2,
        (255, 0, 0),
        1,
        10,
        10
    )

    paint_brush(
        scene,
        2,
        2,
        (0, 0, 255),
        1,
        10,
        10
    )

    assert len(
        scene.paint_pixels
    ) == 1

    assert (
        scene.paint_pixels[0].color
        == (0, 0, 255)
    )


def test_eraser():

    scene = Scene()

    paint_brush(
        scene,
        5,
        5,
        (0, 0, 0),
        3,
        20,
        20
    )

    removed = erase_brush(
        scene,
        5,
        5,
        3
    )

    assert removed == 9

    assert (
        scene.paint_pixels
        == []
    )


def test_picker_paint_pixel():

    scene = Scene()

    paint_brush(
        scene,
        3,
        3,
        (123, 45, 67),
        1,
        10,
        10
    )

    assert sample_scene_color(
        scene,
        3,
        3
    ) == (
        123,
        45,
        67
    )


def test_recolor_selected_point():

    scene = Scene()

    scene.add_point(
        2,
        2
    )

    scene.points[0].selected = (
        True
    )

    count = recolor_selected(
        scene,
        (10, 20, 30)
    )

    assert count == 1

    assert (
        scene.points[0].color
        == (10, 20, 30)
    )


def test_delete_selected():

    scene = Scene()

    scene.add_point(
        1,
        1
    )

    scene.add_point(
        2,
        2
    )

    scene.points[0].selected = (
        True
    )

    count = delete_selected(
        scene
    )

    assert count == 1

    assert len(
        scene.points
    ) == 1

    assert (
        scene.points[0].x,
        scene.points[0].y
    ) == (
        2,
        2
    )


def test_paint_persistence(
    tmp_path
):

    scene = Scene()

    paint_brush(
        scene,
        4,
        4,
        (90, 100, 110),
        1,
        10,
        10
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
        loaded.paint_pixels
    ) == 1

    assert (
        loaded.paint_pixels[0].color
        == (90, 100, 110)
    )
