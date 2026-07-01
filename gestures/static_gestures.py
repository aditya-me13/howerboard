"""
Handles finger state detection.
Returns which fingers are up.
"""


def _thumb_is_up(hand, handedness=None):
    if handedness == "Right":
        return hand[4][0] > hand[3][0]

    if handedness == "Left":
        return hand[4][0] < hand[3][0]

    return hand[4][1] < hand[3][1]

def get_finger_states(hand, handedness=None):
    """
    Input: 21 landmarks of one hand
    Output: list of 5 values (thumb → pinky)
    1 = finger up, 0 = down
    """

    fingers = []

    if _thumb_is_up(hand, handedness=handedness):
        fingers.append(1)
    else:
        fingers.append(0)

    # Other 4 fingers (compare tip vs pip in y-axis)
    tip_ids = [8, 12, 16, 20]
    pip_ids = [6, 10, 14, 18]

    for tip, pip in zip(tip_ids, pip_ids):
        if hand[tip][1] < hand[pip][1]:
            fingers.append(1)
        else:
            fingers.append(0)

    return fingers