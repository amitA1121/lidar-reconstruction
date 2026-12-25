from Types.Point import Point


def load_points(file_path: str) -> list[Point]:

    points = []

    with open(file_path, "r") as f:
        next(f)
        for line in f:
            x, y, z, intensity = map(float, line.strip().split(","))

            point = Point(x, y, z, int(intensity))
            points.append(point)
            
    return points