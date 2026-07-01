"""
Eraser helpers for canvas and stroke data.
"""


def erase_strokes(stroke_manager, point, radius):
	return stroke_manager.erase_at(point, radius)
