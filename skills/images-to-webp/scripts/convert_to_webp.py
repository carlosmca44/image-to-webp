#!/usr/bin/env python3
"""
convert_to_webp.py — Convierte imágenes (PNG, JPG, BMP, TIFF, GIF...) a WebP.

Herramienta reutilizable: cada vez que se pida convertir imágenes a WebP,
basta con ejecutar este script (no hay que recrearlo).

Uso típico:
    cd <directorio_con_las_imagenes>
    python3 scripts/convert_to_webp.py

Eso convierte todas las imágenes soportadas del directorio actual y las
guarda en <directorio>/Conversion/*.webp (mismo nombre, extensión .webp).

Uso con argumentos:
    python3 convert_to_webp.py [opciones]

    -s, --source DIR      Directorio con las imágenes (por defecto: directorio actual)
    -o, --output DIR      Carpeta destino (por defecto: <source>/Conversion)
    -q, --quality INT     Calidad WebP 1-100 (por defecto: 95)
        --lossless        Usar WebP sin pérdida (más grande, fidelidad exacta)
    -e, --ext EXT [EXT]   Extensiones a convertir (por defecto: png jpg jpeg bmp tiff gif)
        --recursive       Incluir subcarpetas
        --quiet           Solo avisos de error

Notas:
    * Se conserva el canal alfa (transparencia) cuando existe.
    * Se conservan las dimensiones exactas.
    * GIF animados / TIFF multi-página: se convierte el primer plano/cuadro a
      WebP estático (WebP estándar).
    * Es idempotente: al re-ejecutar, sobreescribe los .webp existentes.

Dependencias: Python 3.8+ y Pillow  (`pip install pillow`).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    sys.stderr.write("Error: falta Pillow. Instálalo con:  pip install pillow\n")
    sys.exit(1)

# Extensiones que se convierten por defecto (en minúsculas, sin punto).
DEFAULT_EXTS = ["png", "jpg", "jpeg", "bmp", "tiff", "tif", "gif"]


def _prepare_for_webp(im: "Image.Image") -> "Image.Image":
    """Devuelve la imagen en un modo compatible con WebP, conservando el alfa."""
    if im.mode in ("RGB", "RGBA", "L", "LA"):
        return im
    if im.mode == "P":  # Paleta: conservar la transparencia de paleta, si la hay.
        return im.convert("RGBA")
    if im.mode in ("CMYK", "1", "I;16", "I;16L", "F", "YCbCr"):
        return im.convert("RGB")
    # Cualquier otro modo: a RGBA si menciona alfa, si no a RGB.
    return im.convert("RGBA" if "A" in im.mode else "RGB")


def iter_images(source: Path, exts: set, recursive: bool, skip_dir: Path | None = None):
    """Genera, en orden estable, los archivos cuya extensión está en `exts`.

    Coincidencia insensible a mayúsculas/minúsculas. Si `skip_dir` está dentro
    de `source` (p. ej. la carpeta de salida), se ignoran los archivos que
    estén bajo ella para no re-procesar lo que acabamos de generar.
    """
    it = source.rglob("*") if recursive else source.iterdir()
    for f in sorted(it):
        if not f.is_file():
            continue
        if skip_dir is not None:
            try:
                f.relative_to(skip_dir)  # está dentro de la carpeta de salida -> omitir
                continue
            except ValueError:
                pass
        if f.suffix.lower().lstrip(".") in exts:
            yield f


def convert_one(src: Path, out_path: Path, quality: int, lossless: bool) -> Path:
    """Convierte `src` a WebP y lo guarda en `out_path`. Devuelve la ruta destino."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as im:
        im = _prepare_for_webp(im)
        kwargs = {
            "quality": quality,
            "method": 6,           # mejor compresión (más lento, menos pesado)
            "exact": True,         # conserva las dimensiones exactas
            "smart_subsample": True,
        }
        if lossless:
            kwargs["lossless"] = True
        im.save(out_path, "WEBP", **kwargs)
    return out_path


def unique_name(stem: str, suffix: str, used: set) -> str:
    """Calcula un nombre .webp sin colisiones dentro de la misma ejecución."""
    base = stem + ".webp"
    if base not in used:
        return base
    ext = suffix.lower().lstrip(".")
    cand = f"{stem}_{ext}.webp" if ext else base
    if cand not in used:
        return cand
    i = 2
    while f"{stem}_{i}.webp" in used:
        i += 1
    return f"{stem}_{i}.webp"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Convierte imágenes (PNG, JPG, BMP, TIFF, GIF...) a WebP.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("-s", "--source", type=Path, default=Path.cwd(),
                        help="Directorio con las imágenes (por defecto: directorio actual)")
    parser.add_argument("-o", "--output", type=Path, default=None,
                        help="Carpeta destino (por defecto: <source>/Conversion)")
    parser.add_argument("-q", "--quality", type=int, default=95,
                        help="Calidad WebP 1-100 (por defecto: 95)")
    parser.add_argument("--lossless", action="store_true",
                        help="Usar WebP sin pérdida")
    parser.add_argument("-e", "--ext", nargs="+", default=DEFAULT_EXTS,
                        help="Extensiones a convertir "
                             "(por defecto: png jpg jpeg bmp tiff tif gif)")
    parser.add_argument("--recursive", action="store_true",
                        help="Incluir subcarpetas")
    parser.add_argument("--quiet", action="store_true", help="Solo avisos de error")
    args = parser.parse_args()

    source: Path = args.source.expanduser().resolve()
    output: Path = (args.output.expanduser().resolve()
                    if args.output else source / "Conversion")
    exts = {e.lower().lstrip(".") for e in args.ext}

    if not source.is_dir():
        print(f"Error: el directorio fuente no existe: {source}", file=sys.stderr)
        return 1
    if not (1 <= args.quality <= 100):
        print("Error: la calidad debe estar entre 1 y 100.", file=sys.stderr)
        return 1
    if not exts:
        print("Error: no se indicó ninguna extensión válida.", file=sys.stderr)
        return 1

    if not args.quiet:
        print(f"Fuente : {source}")
        print(f"Salida : {output}")
        print(f"Formatos: {', '.join(sorted(exts))}  "
              f"(calidad={args.quality}{', sin pérdida' if args.lossless else ''})")
        print("-" * 40)

    files = list(iter_images(source, exts, args.recursive, skip_dir=output))
    if not files:
        print(f"No se encontraron imágenes con extensiones: {', '.join(sorted(exts))}.")
        return 0

    used: set = set()
    ok = failed = 0
    for src in files:
        name = unique_name(src.stem, src.suffix, used)
        used.add(name)
        out = output / name
        try:
            convert_one(src, out, args.quality, args.lossless)
            ok += 1
            if not args.quiet:
                print(f"  ✓ {src.name}  ->  {out.name}")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"  ✗ {src.name}: {exc}", file=sys.stderr)

    print("-" * 40)
    print(f"Completado: {ok} convertido(s), {failed} fallo(s).")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
