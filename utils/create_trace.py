from Types.Point import Point
import plotly.graph_objects as go

def create_trace(coords : tuple[list[float]], points_name: str, points_color: str, point_size: int) -> go.Scatter3d:
    
    xs, ys, zs = coords

    return go.Scatter3d(
        x=xs,
        y=ys,
        z=zs,
        mode='markers',
        name=points_name,
        marker=dict(
            size=point_size,
            color=points_color
        )
    )
