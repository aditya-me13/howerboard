"""
Small utility helpers for file and path handling.
"""

from datetime import datetime
from pathlib import Path


def ensure_directory(path):
	directory = Path(path)
	directory.mkdir(parents=True, exist_ok=True)
	return directory


def timestamp_string():
	return datetime.now().strftime("%Y%m%d_%H%M%S")
