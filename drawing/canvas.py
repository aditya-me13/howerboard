import numpy as np
import cv2

class Canvas:
    """
    Stores and renders the drawing layer.
    Separate from camera frame so we can erase/modify cleanly.
    """

    def __init__(self, width=1280, height=720):
        """
        Creates a blank canvas.
        Black background by default.
        """
        self.width = width
        self.height = height
        self.canvas = np.zeros((height, width, 3), dtype=np.uint8)

        self.prev_point = None  # for continuous drawing

    def draw_strokes(self, strokes, color=(255, 255, 255), thickness=5):
        """
        Draw all strokes from StrokeManager.
        Only used for initial render or after clear.
        """
        self.canvas[:] = 0  # clear before redraw

        for stroke in strokes:
            for i in range(1, len(stroke)):
                cv2.line(self.canvas, stroke[i-1], stroke[i], color, thickness)

    def draw_stroke(self, stroke, color=(255, 255, 255), thickness=5):
        for i in range(1, len(stroke)):
            cv2.line(self.canvas, stroke[i - 1], stroke[i], color, thickness)
    
    def add_stroke_point(self, stroke, point_idx, color=(255, 255, 255), thickness=5):
        """
        Incrementally add points to canvas instead of redrawing all strokes.
        Much more efficient for real-time drawing.
        """
        if point_idx > 0:
            prev_point = stroke[point_idx - 1]
            curr_point = stroke[point_idx]
            cv2.line(self.canvas, prev_point, curr_point, color, thickness)

    def draw(self, point, color=(255, 255, 255), thickness=5):
        """
        Draws line from previous point to current point.
        Gives smooth continuous strokes.
        """
        if self.prev_point is None:
            self.prev_point = point
            return

        cv2.line(self.canvas, self.prev_point, point, color, thickness)
        self.prev_point = point

    def erase(self, point, radius=40):
        """
        Erases by drawing a black circle.
        """
        cv2.circle(self.canvas, point, radius, (0, 0, 0), -1)

    def reset_stroke(self):
        """
        Call this when user stops drawing.
        Prevents unwanted straight lines.
        """
        self.prev_point = None

    def clear(self):
        """
        Clears entire canvas.
        """
        self.canvas[:] = 0
        self.prev_point = None

    def overlay(self, frame):
        """
        Combines canvas with camera frame.
        Uses alpha blending for better visual quality.
        """
        # Create mask where anything drawn (non-black) is foreground
        gray = cv2.cvtColor(self.canvas, cv2.COLOR_BGR2GRAY)
        _, mask = cv2.threshold(gray, 20, 255, cv2.THRESH_BINARY)

        # Invert mask for background
        mask_inv = cv2.bitwise_not(mask)

        # Extract frame background (where canvas is not drawn)
        frame_bg = cv2.bitwise_and(frame, frame, mask=mask_inv)
        
        # Extract canvas foreground (where canvas is drawn)
        canvas_fg = cv2.bitwise_and(self.canvas, self.canvas, mask=mask)

        # Combine for final output
        return cv2.add(frame_bg, canvas_fg)