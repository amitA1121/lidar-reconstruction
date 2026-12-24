from Types.BoundingBox import BoundingBox
from Types.pointType import Point


def calcMeasurements(points: list[Point]) -> BoundingBox | None:
    if not points:
        return None

    width_x = max(point.x for point in points) - min(point.x for point in points)
    width_y = max(point.y for point in points) - min(point.y for point in points)
    height_z = max(point.z for point in points) - min(point.z for point in points)

    return {
        "width": width_x,
        "length": width_y,
        "height_range": height_z
    }
