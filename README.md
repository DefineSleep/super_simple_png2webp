# PNG to WebP Converter

A simple Python script that batch-converts PNG images to WebP format using [Pillow](https://pillow.readthedocs.io/).

## Requirements

- Python 3.8 or newer
- Pillow (installed via `requirements.txt`)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/<your-repo>.git
   cd <your-repo>
   ```

2. (Optional but recommended) Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate        # macOS / Linux
   venv\Scripts\activate           # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Drop your `.png` files into the `files_to_convert/` folder.
2. Run the script:
   ```bash
   python3 main.py
   ```
3. Converted `.webp` files will appear in the `output/` folder.

## Configuration

Open `main.py` and adjust the constant at the top:

- `QUALITY` — integer from 1 to 100 (default `85`). Higher means better quality and larger file size.

For lossless output, change the save call in `main.py` to:
```python
img.save(out, "WEBP", lossless=True)
```
