from config import DRAW_COLOR, ERASE_COLOR, IDLE_COLOR, SELECT_COLOR
from gestures.static_gestures import get_finger_states
from utils.constants import GESTURE_DRAW, GESTURE_ERASE, GESTURE_IDLE, GESTURE_SELECT

class GestureEngine:
    """
    Stateless gesture detection.
    What you show = what system does.
    """

    def get_mode(self, hand):
        landmarks = hand["landmarks"] if isinstance(hand, dict) else hand
        handedness = hand.get("handedness") if isinstance(hand, dict) else None
        fingers = get_finger_states(landmarks, handedness=handedness)

        thumb, index, middle, ring, pinky = fingers

        # ✍️ Draw → only index up
        if index == 1 and middle == 0 and ring == 0 and pinky == 0:
            return GESTURE_DRAW

        # ✌️ Select → index + middle
        elif index == 1 and middle == 1 and ring == 0:
            return GESTURE_SELECT

        # ✊ Erase → all down
        elif index == 0 and middle == 0 and ring == 0 and pinky == 0:
            return GESTURE_ERASE

        # ✋ Idle → open hand
        elif index == 1 and middle == 1 and ring == 1 and pinky == 1:
            return GESTURE_IDLE

        return GESTURE_IDLE

    def get_cursor_color(self, mode):
        if mode == GESTURE_DRAW:
            return DRAW_COLOR
        if mode == GESTURE_ERASE:
            return ERASE_COLOR
        if mode == GESTURE_SELECT:
            return SELECT_COLOR
        return IDLE_COLOR