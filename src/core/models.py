from dataclasses import dataclass, field


@dataclass
class Point:
    x: int
    y: int
    selected: bool = False


@dataclass
class Line:
    start: Point
    end: Point
    selected: bool = False


@dataclass
class Polygon:
    vertices: list[Point] = field(default_factory=list)
    selected: bool = False


@dataclass
class Circle:
    center: Point
    radius: int
    selected: bool = False



@dataclass
class FillRegion:
    pixels: list[Point] = field(default_factory=list)
    algorithm: str = "flood"
    connectivity: int = 4
    color: tuple[int, int, int] = (245, 190, 70)
