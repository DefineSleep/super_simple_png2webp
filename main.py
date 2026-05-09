from pathlib import Path
from PIL import Image

INPUT_DIR = Path(__file__).parent / "files_to_convert"
OUTPUT_DIR = Path(__file__).parent / "output"
QUALITY = 85

def main():
    OUTPUT_DIR.mkdir(exist_ok=True)
    pngs = sorted(INPUT_DIR.glob("*.png"))
    if not pngs:
        print(f"No PNG files found in {INPUT_DIR}")
        return

    for png in pngs:
        out = OUTPUT_DIR / f"{png.stem}.webp"
        with Image.open(png) as img:
            img.save(out, "WEBP", quality=QUALITY)
        print(f"{png.name} -> {out.name}")

    print(f"\nConverted {len(pngs)} file(s).")

if __name__ == "__main__":
    main()
