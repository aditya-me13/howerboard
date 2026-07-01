"""
Reduces jitter in finger movement.
Makes drawing look smooth instead of shaky.
"""

class Smoother:
    def __init__(self, alpha=0.7):
        """
        alpha closer to 1 → smoother but slower
        alpha closer to 0 → more responsive but shaky
        """
        self.alpha = alpha
        self.prev = None

    def smooth(self, point):
        """
        Applies smoothing on (x, y)
        """
        if self.prev is None:
            self.prev = point
            return point

        x = int(self.alpha * self.prev[0] + (1 - self.alpha) * point[0])
        y = int(self.alpha * self.prev[1] + (1 - self.alpha) * point[1])

        self.prev = (x, y)
        return (x, y)

    def smooth_if_ready(self, point):
        if point is None:
            self.reset()
            return None
        return self.smooth(point)

    def reset(self):
        """
        Reset when gesture stops.
        """
        self.prev = None