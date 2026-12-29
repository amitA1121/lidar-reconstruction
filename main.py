from points_loader import load_points
from visualize import show_points

def main():
    points = load_points("sample.csv")
    show_points(points)


if __name__ == "__main__":
    main()