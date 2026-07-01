import cv2
import mediapipe as mp

class HandTracker:
    """
    Wraps MediaPipe Hands.
    Converts raw detection into easy-to-use landmark coordinates.
    """

    def __init__(self, max_hands=1, detection_conf=0.7, tracking_conf=0.7):
        """
        max_hands: how many hands to track (keep 1 for now)
        detection_conf: higher = stricter detection
        tracking_conf: higher = more stable tracking
        """
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            max_num_hands=max_hands,
            min_detection_confidence=detection_conf,
            min_tracking_confidence=tracking_conf
        )
        self.mp_draw = mp.solutions.drawing_utils

    def get_landmarks(self, frame, draw=True):
        """
        Detects hands and returns landmark positions.

        Returns:
        [
            [(x1, y1), (x2, y2), ..., (x21, y21)],  # one hand
            ...
        ]

        draw=True → draws skeleton on frame (useful for debugging)
        """
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = self.hands.process(rgb)

        all_hands = []

        if result.multi_hand_landmarks:
            handedness_labels = []
            if result.multi_handedness:
                for classification in result.multi_handedness:
                    handedness_labels.append(classification.classification[0].label)

            for index, hand_landmarks in enumerate(result.multi_hand_landmarks):
                h, w, _ = frame.shape
                landmarks = []

                # Convert normalized coords → pixel coords
                for lm in hand_landmarks.landmark:
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    landmarks.append((cx, cy))

                handedness = handedness_labels[index] if index < len(handedness_labels) else None
                all_hands.append({"landmarks": landmarks, "handedness": handedness})

                if draw:
                    self.mp_draw.draw_landmarks(
                        frame,
                        hand_landmarks,
                        self.mp_hands.HAND_CONNECTIONS
                    )

        return all_hands