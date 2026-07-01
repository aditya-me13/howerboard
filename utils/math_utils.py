import math

"""
Basic math helpers used across gestures.
Keeps code clean instead of repeating formulas everywhere.
"""

def distance(p1, p2):
    """
    Euclidean distance between 2 points.
    p1, p2 = (x, y)
    """
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)


def midpoint(p1, p2):
    """
    Midpoint between two points.
    Useful for pinch center etc.
    """
    return ((p1[0] + p2[0]) // 2, (p1[1] + p2[1]) // 2)


def lerp_point(previous, current, alpha):
    """
    Linear interpolation between two points.
    """
    return (
        int(previous[0] * alpha + current[0] * (1 - alpha)),
        int(previous[1] * alpha + current[1] * (1 - alpha)),
    )


def clamp(value, minimum, maximum):
    return max(minimum, min(maximum, value))

def is_pinch(p1, p2, threshold=30):
    """
    Detects pinch between two points.
    """
    return distance(p1, p2) < threshold