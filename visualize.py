import plotly.graph_objects as go
from Types.pointType import Point

def gen_xyz(points: list[Point]) -> tuple[list[float], list[float], list[float]]:
    xs = [point.x for point in points]
    ys = [point.y for point in points]
    zs = [point.z for point in points]

    return xs, ys, zs

def show_points(points: list[Point]) -> None:

    ground = [point for point in points if point.z <= 0.3]
    above = [point for point in points if point.z > 0.3]

    groundX, groundY, groundZ = gen_xyz(ground)
    aboveX, aboveY, aboveZ = gen_xyz(above)
    
    fig = go.Figure()

    fig.add_trace(
        go.Scatter3d(
            x=groundX,
            y=groundY,
            z=groundZ,
            mode="markers",
            name="ground",
            marker=dict(
                size=5,
                color="saddlebrown",
            )
        )
    )
    fig.add_trace(
        go.Scatter3d(
            x=aboveX,
            y=aboveY,
            z=aboveZ,
            mode="markers",
            name="above",
            marker=dict(
                size=2,
                color="green",
            )
        )
    )




    fig.update_layout(
        title="points cloud - Lidar",
        scene=dict(
            xaxis=dict(title="X (מ')"),
            yaxis=dict(title="Y (מ')"),
            zaxis=dict(title="Z, גובה (מ')"),
        )
    )

    fig.show()