import cv2

class Camera:
    """
    Handles webcam input.
    Keeps things simple: open camera, read frames, release when done.
    """

    def __init__(self, width=1280, height=720):
        """
        Initialize webcam with given resolution.
        If camera doesn't open, check device index (0/1).
        """
        self.cap = cv2.VideoCapture(0)
        self.cap.set(3, width)
        self.cap.set(4, height)

    def get_frame(self):
        """
        Reads a frame from webcam.
        Returns flipped frame (mirror view for natural interaction).
        Returns None if camera fails.
        """
        success, frame = self.cap.read()
        if not success:
            return None

        frame = cv2.flip(frame, 1)
        return frame

    def release(self):
        """
        Releases the webcam resource.
        Always call this before exiting.
        """
        self.cap.release()