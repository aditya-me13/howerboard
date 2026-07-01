"""
Save helpers for canvas output and stroke export.
"""

import json

import cv2

from config import OUTPUT_DIR, SAVE_BASENAME
from utils.helper import ensure_directory, timestamp_string


def save_canvas(canvas, strokes, output_dir=OUTPUT_DIR):
    destination_dir = ensure_directory(output_dir)
    stamp = timestamp_string()
    image_path = destination_dir / f"{SAVE_BASENAME}_{stamp}.png"
    stroke_path = destination_dir / f"{SAVE_BASENAME}_{stamp}.json"

    cv2.imwrite(str(image_path), canvas.canvas)
    with open(stroke_path, "w", encoding="utf-8") as file_handle:
        json.dump(strokes, file_handle)

    return image_path, stroke_path
