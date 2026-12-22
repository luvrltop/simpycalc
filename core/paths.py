import os
import sys
_PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def resource_path(relative_path):
    """Path to a file in the assets folder, both when run from source and inside the PyInstaller build."""
    base_path = getattr(sys, "_MEIPASS", _PROJECT_DIR)   # PyInstaller unpacks the app to sys._MEIPASS
    return os.path.join(base_path, "assets", relative_path)