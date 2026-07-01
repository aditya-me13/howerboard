import cv2
from config import (
    CURSOR_OUTLINE,
    DETECTION_CONFIDENCE,
    DRAW_COLOR,
    DRAW_THICKNESS,
    ERASE_COLOR,
    ERASER_RADIUS,
    FRAME_HEIGHT,
    FRAME_WIDTH,
    IDLE_COLOR,
    MAX_HANDS,
    OUTPUT_DIR,
    SELECT_COLOR,
    SMOOTHING_ALPHA,
    TRACKING_CONFIDENCE,
    UI_FONT,
    UI_FONT_SCALE,
    UI_THICKNESS,
)
from core.camera import Camera
from core.hand_tracker import HandTracker
from core.gesture_engine import GestureEngine
from drawing.canvas import Canvas
from drawing.smoothing import Smoother
from drawing.stroke_manager import StrokeManager
from features.eraser import erase_strokes
from features.saver import save_canvas
from utils.constants import GESTURE_DRAW, GESTURE_ERASE, GESTURE_IDLE, GESTURE_NONE, GESTURE_SELECT


def draw_status(frame, mode, point=None):
    color_map = {
        GESTURE_DRAW: DRAW_COLOR,
        GESTURE_ERASE: ERASE_COLOR,
        GESTURE_SELECT: SELECT_COLOR,
        GESTURE_IDLE: IDLE_COLOR,
        GESTURE_NONE: (120, 120, 120),
    }
    color = color_map.get(mode, IDLE_COLOR)
    cv2.putText(frame, f"Mode: {mode}", (20, 40), UI_FONT, UI_FONT_SCALE, color, UI_THICKNESS)
    if point is not None:
        cv2.circle(frame, point, 12, color, 2)
        cv2.circle(frame, point, 5, CURSOR_OUTLINE, -1)


def main():
    cam = Camera(width=FRAME_WIDTH, height=FRAME_HEIGHT)
    tracker = HandTracker(max_hands=MAX_HANDS, detection_conf=DETECTION_CONFIDENCE, tracking_conf=TRACKING_CONFIDENCE)
    gesture_engine = GestureEngine()
    canvas = Canvas()

    smoother = Smoother(alpha=SMOOTHING_ALPHA)
    stroke_manager = StrokeManager()

    redraw_required = True

    while True:
        frame = cam.get_frame()
        if frame is None:
            break

        hands = tracker.get_landmarks(frame)
        mode = GESTURE_NONE
        cursor_point = None

        if hands:
            hand = hands[0]
            mode = gesture_engine.get_mode(hand)
            landmarks = hand["landmarks"]

            raw_point = landmarks[8]
            cursor_point = smoother.smooth_if_ready(raw_point)

            if mode != GESTURE_DRAW and stroke_manager.is_drawing():
                stroke_manager.end_stroke()
                canvas.reset_stroke()
                redraw_required = True

            if mode == GESTURE_DRAW and cursor_point is not None:
                if not stroke_manager.is_drawing():
                    stroke_manager.start_stroke()

                before_count = len(stroke_manager.current_stroke)
                stroke_manager.add_point(cursor_point)
                if len(stroke_manager.current_stroke) > before_count:
                    canvas.draw(cursor_point, color=DRAW_COLOR, thickness=DRAW_THICKNESS)

            elif mode == GESTURE_ERASE and cursor_point is not None:
                if stroke_manager.is_drawing():
                    stroke_manager.end_stroke()
                    canvas.reset_stroke()
                if erase_strokes(stroke_manager, cursor_point, ERASER_RADIUS):
                    redraw_required = True

            elif mode == GESTURE_SELECT:
                if stroke_manager.is_drawing():
                    stroke_manager.end_stroke()
                    canvas.reset_stroke()

            else:
                smoother.reset()

            draw_status(frame, mode, cursor_point)

        else:
            if stroke_manager.is_drawing():
                stroke_manager.end_stroke()
                canvas.reset_stroke()
            smoother.reset()
            draw_status(frame, GESTURE_NONE)

        if redraw_required:
            canvas.clear()
            canvas.draw_strokes(stroke_manager.get_strokes(), color=DRAW_COLOR, thickness=DRAW_THICKNESS)
            redraw_required = False

        output = canvas.overlay(frame)
        cv2.imshow("Air Whiteboard", output)

        key = cv2.waitKey(1) & 0xFF
        if key == 27 or key == ord("q"):
            break
        if key == ord("c"):
            stroke_manager.clear()
            canvas.clear()
            smoother.reset()
            redraw_required = False
        if key == ord("s"):
            save_canvas(canvas, stroke_manager.get_strokes(), output_dir=OUTPUT_DIR)

    cam.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()