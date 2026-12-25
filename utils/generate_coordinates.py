def gen_xyz(points) -> tuple[list[float], list[float], list[float]]:

    x = [point.x for point in points]
    y = [point.y for point in points]
    z = [point.z for point in points]

    return x, y, z