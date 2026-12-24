from Types.pointType import Point

def load_points(path: str) -> list[Point]:
    points = []
    with open(path, encoding="utf-8") as f:
        next(f)
        for line in f:
            parts = line.strip().split(",")
            p = Point(float(parts[0]), float(parts[1]), float(parts[2]), int(parts[3]))
            points.append(p)

        return points