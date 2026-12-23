---
name: images-to-webp
description: Convert images (PNG, JPG/JPEG, BMP, TIFF, GIF) to WebP using scripts/convert_to_webp.py, preserving transparency and exact dimensions. Use when the user asks to convert, compress, or change images to WebP. Convierte imágenes a WebP con Pillow, conservando el canal alfa y las dimensiones exactas.
---

# Images to WebP

Reusable tool: **do not recreate the converter** — run the script included in
this skill (`scripts/convert_to_webp.py`). Paths inside this skill are relative
to the directory containing this `SKILL.md`.

## Workflow

1. Confirm the source directory holding the images (default: the current one)
   and, if the user specifies, the destination (default:
   `<source>/Conversion`).
2. Make sure Pillow is available:

   ```bash
   python3 -c "import PIL" 2>/dev/null || pip install pillow
   ```

3. Run the script (adjust the path to this skill's real directory):

   ```bash
   python3 scripts/convert_to_webp.py
   ```

   Every supported image is converted to `<source>/Conversion/<name>.webp`.
4. Report to the user the summary printed by the script (converted / failed)
   and the output folder.

## Script options

| Flag | Description | Default |
|------|-------------|---------|
| `-s, --source DIR` | Directory with the images | current directory |
| `-o, --output DIR` | Destination folder | `<source>/Conversion` |
| `-q, --quality INT` | WebP quality (1–100) | `95` |
| `--lossless` | Lossless WebP (more faithful, larger) | no |
| `-e, --ext EXT [EXT]` | Extensions to convert | `png jpg jpeg bmp tiff tif gif` |
| `--recursive` | Include subfolders | no |
| `--quiet` | Only error warnings | no |

Examples:

```bash
# Specific source and output folders, quality 80:
python3 scripts/convert_to_webp.py -s ./imgs -o ./out -q 80

# JPG and PNG only, lossless, including subfolders:
python3 scripts/convert_to_webp.py -e jpg jpeg png --lossless --recursive
```

## Notes

- The alpha channel (transparency) and the exact dimensions are preserved.
- Animated GIFs / multipage TIFFs: the **first frame** is converted to static
  WebP (standard WebP).
- Base-name collisions (e.g. `foto.png` and `foto.jpg`) are resolved:
  `foto.webp`, `foto_jpg.webp`, `foto_2.webp`…
- **Idempotent**: overwrites existing `.webp` files and automatically skips the
  output folder so generated files are not re-processed.
- The script exits with code 1 if any image fails to convert.
