"""
Stores strokes instead of drawing blindly.
Each stroke = list of points
"""

from config import MIN_POINT_DISTANCE
from utils.math_utils import distance

class StrokeManager:
    def __init__(self):
        self.strokes = []
        self.current_stroke = []

    def start_stroke(self):
        """
        Start a new stroke.
        """
        self.current_stroke = []

    def add_point(self, point):
        """
        Add point to current stroke.
        """
        if not self.current_stroke or distance(self.current_stroke[-1], point) >= MIN_POINT_DISTANCE:
            self.current_stroke.append(point)

    def end_stroke(self):
        """
        Save stroke if valid.
        """
        if len(self.current_stroke) > 2:
            self.strokes.append(self.current_stroke)
        self.current_stroke = []

    def get_strokes(self):
        return self.strokes

    def is_drawing(self):
        return len(self.current_stroke) > 0

    def erase_at(self, point, radius):
        """
        Remove points near the cursor by splitting strokes into smaller segments.
        """
        new_strokes = []
        changed = False

        for stroke in self.strokes:
            segment = []
            for stroke_point in stroke:
                if distance(stroke_point, point) <= radius:
                    changed = True
                    if len(segment) > 1:
                        new_strokes.append(segment)
                    segment = []
                else:
                    segment.append(stroke_point)

            if len(segment) > 1:
                new_strokes.append(segment)

        if changed:
            self.strokes = new_strokes

        return changed

    def clear(self):
        self.strokes = []
        self.current_stroke = []