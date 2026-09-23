import json
from pathlib import Path

from src.core.models import (
    Circle,
    FillRegion,
    Line,
    Point,
    Polygon,
)

from src.core.scene import Scene


SCENE_VERSION = 3

DEFAULT_SCENE_PATH = Path(
    "data/scene.json"
)


def _color(
    obj,
    default
):
    return list(
        getattr(
            obj,
            "color",
            default
        )
    )


def point_to_dict(
    point,
    default_color=(
        30,
        90,
        200
    )
):
    return {
        "x": point.x,
        "y": point.y,
        "selected": bool(
            point.selected
        ),
        "color": _color(
            point,
            default_color
        ),
    }


def point_from_dict(
    data,
    default_color=(
        30,
        90,
        200
    )
):
    point = Point(
        int(data["x"]),
        int(data["y"]),
        bool(
            data.get(
                "selected",
                False
            )
        ),
    )

    point.color = tuple(
        data.get(
            "color",
            default_color
        )
    )

    return point


def line_to_dict(
    line,
    default_color
):
    return {
        "start": point_to_dict(
            line.start
        ),
        "end": point_to_dict(
            line.end
        ),
        "selected": bool(
            line.selected
        ),
        "color": _color(
            line,
            default_color
        ),
    }


def line_from_dict(
    data,
    default_color
):
    line = Line(
        start=point_from_dict(
            data["start"]
        ),
        end=point_from_dict(
            data["end"]
        ),
        selected=bool(
            data.get(
                "selected",
                False
            )
        ),
    )

    line.color = tuple(
        data.get(
            "color",
            default_color
        )
    )

    return line


def circle_to_dict(
    circle
):
    return {
        "center": point_to_dict(
            circle.center
        ),
        "radius": int(
            circle.radius
        ),
        "selected": bool(
            circle.selected
        ),
        "color": _color(
            circle,
            (
                215,
                80,
                55
            )
        ),
    }


def circle_from_dict(
    data
):
    circle = Circle(
        center=point_from_dict(
            data["center"]
        ),
        radius=int(
            data["radius"]
        ),
        selected=bool(
            data.get(
                "selected",
                False
            )
        ),
    )

    circle.color = tuple(
        data.get(
            "color",
            (
                215,
                80,
                55
            )
        )
    )

    return circle


def polygon_to_dict(
    polygon
):
    return {
        "vertices": [
            point_to_dict(
                vertex
            )
            for vertex
            in polygon.vertices
        ],
        "selected": bool(
            polygon.selected
        ),
        "color": _color(
            polygon,
            (
                20,
                155,
                165
            )
        ),
    }


def polygon_from_dict(
    data
):
    polygon = Polygon(
        vertices=[
            point_from_dict(
                vertex
            )
            for vertex
            in data.get(
                "vertices",
                []
            )
        ],
        selected=bool(
            data.get(
                "selected",
                False
            )
        ),
    )

    polygon.color = tuple(
        data.get(
            "color",
            (
                20,
                155,
                165
            )
        )
    )

    return polygon


def fill_to_dict(
    region
):
    return {
        "pixels": [
            point_to_dict(
                point,
                region.color
            )
            for point
            in region.pixels
        ],
        "algorithm": (
            region.algorithm
        ),
        "connectivity": (
            region.connectivity
        ),
        "color": list(
            region.color
        ),
    }


def fill_from_dict(
    data
):
    color = tuple(
        data.get(
            "color",
            (
                245,
                190,
                70
            )
        )
    )

    return FillRegion(
        pixels=[
            point_from_dict(
                point,
                color
            )
            for point
            in data.get(
                "pixels",
                []
            )
        ],
        algorithm=data.get(
            "algorithm",
            "flood"
        ),
        connectivity=int(
            data.get(
                "connectivity",
                4
            )
        ),
        color=color,
    )


def paint_to_dict(
    point
):
    return point_to_dict(
        point,
        (
            20,
            20,
            20
        )
    )


def scene_to_dict(
    scene
):
    return {
        "version": (
            SCENE_VERSION
        ),

        "points": [
            point_to_dict(
                point
            )
            for point
            in scene.points
        ],

        "dda_lines": [
            line_to_dict(
                line,
                (
                    45,
                    145,
                    75
                )
            )
            for line
            in scene.dda_lines
        ],

        "bresenham_lines": [
            line_to_dict(
                line,
                (
                    145,
                    70,
                    190
                )
            )
            for line
            in scene.bresenham_lines
        ],

        "circles": [
            circle_to_dict(
                circle
            )
            for circle
            in scene.circles
        ],

        "polygons": [
            polygon_to_dict(
                polygon
            )
            for polygon
            in scene.polygons
        ],

        "fills": [
            fill_to_dict(
                region
            )
            for region
            in scene.fills
        ],

        "paint_pixels": [
            paint_to_dict(
                point
            )
            for point
            in scene.paint_pixels
        ],
    }


def scene_from_dict(
    data
):
    if not isinstance(
        data,
        dict
    ):
        raise ValueError(
            "Cena invalida."
        )

    version = data.get(
        "version"
    )

    if version not in (
        1,
        2,
        3
    ):
        raise ValueError(
            "Versao de cena nao suportada."
        )

    scene = Scene()

    scene.points = [
        point_from_dict(
            item
        )
        for item
        in data.get(
            "points",
            []
        )
    ]

    scene.dda_lines = [
        line_from_dict(
            item,
            (
                45,
                145,
                75
            )
        )
        for item
        in data.get(
            "dda_lines",
            []
        )
    ]

    scene.bresenham_lines = [
        line_from_dict(
            item,
            (
                145,
                70,
                190
            )
        )
        for item
        in data.get(
            "bresenham_lines",
            []
        )
    ]

    scene.circles = [
        circle_from_dict(
            item
        )
        for item
        in data.get(
            "circles",
            []
        )
    ]

    scene.polygons = [
        polygon_from_dict(
            item
        )
        for item
        in data.get(
            "polygons",
            []
        )
    ]

    scene.fills = [
        fill_from_dict(
            item
        )
        for item
        in data.get(
            "fills",
            []
        )
    ]

    scene.paint_pixels = [
        point_from_dict(
            item,
            (
                20,
                20,
                20
            )
        )
        for item
        in data.get(
            "paint_pixels",
            []
        )
    ]

    scene.cancel_pending()

    return scene


def save_scene(
    scene,
    path=DEFAULT_SCENE_PATH
):
    path = Path(
        path
    )

    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with path.open(
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            scene_to_dict(
                scene
            ),
            file,
            ensure_ascii=False,
            indent=2
        )

    return path


def load_scene(
    path=DEFAULT_SCENE_PATH
):
    path = Path(
        path
    )

    with path.open(
        "r",
        encoding="utf-8"
    ) as file:

        data = json.load(
            file
        )

    return scene_from_dict(
        data
    )
