---
name: images-to-webp
description: Convert images (PNG, JPG/JPEG, BMP, TIFF, GIF) to WebP using scripts/convert_to_webp.py, preserving transparency and exact dimensions. Use when the user asks to convert, compress, or change images to WebP. Convierte imágenes a WebP con Pillow, conservando el canal alfa y las dimensiones exactas.
---

# Conversión de imágenes a WebP

Herramienta reutilizable: **no recrees el conversor**, ejecuta el script incluido
en esta skill (`scripts/convert_to_webp.py`). Las rutas de esta skill son
relativas al directorio que contiene este `SKILL.md`.

## Flujo de trabajo

1. Confirma el directorio fuente con las imágenes (por defecto: el actual) y,
   si el usuario lo indica, el destino (por defecto: `<fuente>/Conversion`).
2. Comprueba que Pillow está disponible:

   ```bash
   python3 -c "import PIL" 2>/dev/null || pip install pillow
   ```

3. Ejecuta el script (ajusta las rutas al directorio real de esta skill):

   ```bash
   python3 scripts/convert_to_webp.py
   ```

   Cada imagen soportada se convierte a `<fuente>/Conversion/<nombre>.webp`.
4. Informa al usuario del resumen impreso por el script (convertidas / fallos)
   y de la carpeta de salida.

## Opciones del script

| Flag | Descripción | Por defecto |
|------|-------------|-------------|
| `-s, --source DIR` | Directorio con las imágenes | directorio actual |
| `-o, --output DIR` | Carpeta destino | `<source>/Conversion` |
| `-q, --quality INT` | Calidad WebP (1–100) | `95` |
| `--lossless` | WebP sin pérdida (más fiel, más pesado) | no |
| `-e, --ext EXT [EXT]` | Extensiones a convertir | `png jpg jpeg bmp tiff tif gif` |
| `--recursive` | Incluir subcarpetas | no |
| `--quiet` | Solo avisos de error | no |

Ejemplos:

```bash
# Carpeta y salida concretas, calidad 80:
python3 scripts/convert_to_webp.py -s ./imgs -o ./out -q 80

# Solo JPG y PNG, sin pérdida y con subcarpetas:
python3 scripts/convert_to_webp.py -e jpg jpeg png --lossless --recursive
```

## Notas

- Se conservan el canal alfa (transparencia) y las dimensiones exactas.
- GIF animados / TIFF multipágina: se convierte el **primer plano/cuadro** a
  WebP estático (WebP estándar).
- Colisiones de nombre base (p. ej. `foto.png` y `foto.jpg`) se resuelven:
  `foto.webp`, `foto_jpg.webp`, `foto_2.webp`…
- Es **idempotente**: sobreescribe los `.webp` existentes y omite automáticamente
  la carpeta de salida para no re-procesar lo generado.
- El script falla (código de salida 1) si alguna imagen no se pudo convertir.
