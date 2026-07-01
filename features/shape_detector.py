"""
Geometry-based stroke shape detection for future auto-correction.
"""

from utils.math_utils import distance, midpoint


def detect_shape(points):
	if len(points) < 5:
		return "unknown"

	start_point = points[0]
	end_point = points[-1]
	straight_line_distance = distance(start_point, end_point)

	path_length = 0.0
	for index in range(1, len(points)):
		path_length += distance(points[index - 1], points[index])

	if path_length == 0:
		return "unknown"

	line_score = straight_line_distance / path_length
	if line_score > 0.9:
		return "line"

	center = midpoint(start_point, end_point)
	distances_from_center = [distance(point, center) for point in points]
	average_distance = sum(distances_from_center) / len(distances_from_center)
	deviation = sum(abs(value - average_distance) for value in distances_from_center) / len(distances_from_center)

	if average_distance > 0 and deviation / average_distance < 0.22:
		return "circle"

	return "freeform"
