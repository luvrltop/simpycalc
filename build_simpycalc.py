"""Package SimpyCalc into a Windows app with PyInstaller: dist/SimpyCalc/SimpyCalc.exe"""

from pathlib import Path

import PyInstaller.__main__

PROJECT_DIR = Path(__file__).resolve().parent


def package_app():
    """Run PyInstaller. Full paths, so it works from any folder."""
    PyInstaller.__main__.run([
        "--clean",
        "--noupx",
        "--noconfirm",
        "--onefile",
        "--windowed",
        f"--icon={PROJECT_DIR / 'assets' / 'simpycalc_icon.ico'}",
        f"--add-data={PROJECT_DIR / 'assets'}:assets",
        "--name=SimPyCalc",
        f"--distpath={PROJECT_DIR / 'dist'}",
        f"--workpath={PROJECT_DIR / 'build'}",
        f"--specpath={PROJECT_DIR}",
        "--hidden-import=ttkbootstrap",
        "--hidden-import=ttkbootstrap.constants",
        str(PROJECT_DIR / "simpycalc.py"),
    ])


if __name__ == "__main__":
    print("Starting PyInstaller...", flush=True)
    package_app()
    print(f"Done: {PROJECT_DIR / 'dist' / 'SimPyCalc' / 'SimPyCalc.exe'}", flush=True)
