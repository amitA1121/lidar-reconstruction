from measurements import calcMeasurements
from points_statistics import calcPointsStatistics
from read_file import load_points
from visualize import show_points

def main():

    points = load_points(r"C:\Users\תקשוב מיטב\Downloads\sample.csv")
    show_points(points)


if __name__ == "__main__":
    main()