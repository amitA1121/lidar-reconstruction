from Types.pointType import Point
from Types.pointsStatistics import PointsStatistics

def calcPointsStatistics(pointsList: list[Point]) -> PointsStatistics:
    if not pointsList:
        return {
            "totalPoints" : 0,
            "averageIntensity": 0,
            "maxIntensity": 0,
            "minIntensity": 0
        }

    totalPointsIntensities = [point.intensity for point in pointsList]
    totalPoints = len(pointsList)

    return {
        "totalPoints": totalPoints,
        "averageIntensity": sum(totalPointsIntensities) / totalPoints,
        "maxIntensity": max(totalPointsIntensities),
        "minIntensity": min(totalPointsIntensities)
    }
        