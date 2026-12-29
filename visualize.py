import plotly.graph_objects as go

from Types.Point import Point
from utils.create_trace import create_trace
from utils.generate_coordinates import gen_xyz

GROUND_HEIGHT = 0.3

def show_points(points: list[Point]) -> None:

    
    ground = gen_xyz([point for point in points if point.z <= GROUND_HEIGHT])
    above_ground = gen_xyz([point for point in points if point.z > GROUND_HEIGHT])

    fig = go.Figure()

    fig.add_trace(create_trace(ground, "ground", "brown", 2))
    fig.add_trace(create_trace(above_ground, "above_ground", "green", 2))

    fig.show()