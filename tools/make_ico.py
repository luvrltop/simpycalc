from pathlib import Path
from PIL import Image

ASSETS = Path(__file__).resolve().parent / "assets"

img = Image.open(ASSETS / "simpycalc_icon.png").convert("RGBA")

# Neliöksi läpinäkyvillä reunoilla, ettei kuva veny
side = max(img.size)
square = Image.new("RGBA", (side, side), (0, 0, 0, 0))
square.paste(img, ((side - img.width) // 2, (side - img.height) // 2))
square = square.resize((256, 256), Image.Resampling.LANCZOS)

sizes = [(s, s) for s in (16, 20, 24, 32, 40, 48, 64, 128, 256)]
square.save(ASSETS / "simpycalc_icon.ico", sizes=sizes)
print("Valmis")