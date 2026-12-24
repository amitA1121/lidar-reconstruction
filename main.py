from measurements import calcMeasurements
from points_statistics import calcPointsStatistics
from read_file import load_points

def main():

    points = load_points(r"C:\Users\תקשוב מיטב\Downloads\sample.csv")
    print(len(points))
    print(points[0])

    print(calcPointsStatistics(points))
    print(calcMeasurements(points))

if __name__ == "__main__":
    main()