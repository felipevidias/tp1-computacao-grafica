import json

import pytest

from src.core.persistence import (
    load_scene,
    save_scene,
    scene_from_dict,
)

from src.core.scene import Scene


def build_scene():
    scene = Scene()

    scene.add_point(2, 3)

    scene.start_or_finish_line(
        1, 1, "dda"
    )
    scene.start_or_finish_line(
        7, 5, "dda"
    )

    scene.start_or_finish_line(
        2, 8, "bresenham"
    )
    scene.start_or_finish_line(
        9, 4, "bresenham"
    )

    scene.start_or_finish_circle(
        10, 10
    )
    scene.start_or_finish_circle(
        14, 10
    )

    scene.add_polygon_vertex(4, 4)
    scene.add_polygon_vertex(6, 4)
    scene.add_polygon_vertex(5, 7)
    scene.finish_polygon()

    return scene


def test_save_load(tmp_path):
    scene = build_scene()

    path = tmp_path / "scene.json"

    save_scene(scene, path)
    loaded = load_scene(path)

    assert len(loaded.points) == 1
    assert len(loaded.dda_lines) == 1
    assert len(loaded.bresenham_lines) == 1
    assert len(loaded.circles) == 1
    assert len(loaded.polygons) == 1
    assert loaded.circles[0].radius == 4


def test_json_valid(tmp_path):
    scene = build_scene()
    path = tmp_path / "scene.json"

    save_scene(scene, path)

    with path.open(
        encoding="utf-8"
    ) as file:
        data = json.load(file)

    assert data["version"] == 1


def test_invalid_version():
    with pytest.raises(ValueError):
        scene_from_dict({
            "version": 999
        })
