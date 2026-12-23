# images-to-webp

Skill de [OpenCode](https://opencode.ai/docs/skills) que convierte imágenes
(PNG, JPG/JPEG, BMP, TIFF, GIF) a **WebP** mediante un script de Python
reutilizable basado en [Pillow](https://pillow.readthedocs.io/).

Convierte el canal alfa y conserva las dimensiones exactas; los GIF animados /
TIFF multipágina se convierten a WebP estático (primer cuadro).

## Estructura

```text
images-to-webp/
├── README.md
└── skills/
    └── images-to-webp/
        ├── SKILL.md                    # definición de la skill para el agente
        └── scripts/
            └── convert_to_webp.py      # herramienta de conversión
```

## Instalación

Opción A — skill global (disponible en todos tus proyectos):

```bash
git clone https://github.com/carlosmca44/image-to-webp.git ~/.config/opencode/skills/images-to-webp
```

Opción B — skill por proyecto (dentro del proyecto que la use):

```bash
git clone <url-del-repo> .opencode/skills/images-to-webp
```

Opción C — como fuente en `opencode.json(c)` (apuntando al repo clonado):

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["~/ruta/al/repos/images-to-webp"]
}
```

Después, pídele a OpenCode algo como *«convierte estas imágenes a WebP»* y la
skill se cargará automáticamente (su ID es `images-to-webp`).

## Uso directo (sin OpenCode)

```bash
# Desde el directorio que contiene las imágenes:
python3 skills/images-to-webp/scripts/convert_to_webp.py

# O indicando fuente, destino y calidad:
python3 skills/images-to-webp/scripts/convert_to_webp.py -s ./imgs -o ./out -q 80
```

Por defecto convierte `png jpg jpeg bmp tiff tif gif` y guarda el resultado en
`<fuente>/Conversion/*.webp`. Todas las opciones:

| Flag | Descripción | Por defecto |
|------|-------------|-------------|
| `-s, --source DIR` | Directorio con las imágenes | directorio actual |
| `-o, --output DIR` | Carpeta destino | `<source>/Conversion` |
| `-q, --quality INT` | Calidad WebP (1–100) | `95` |
| `--lossless` | WebP sin pérdida | no |
| `-e, --ext EXT [EXT]` | Extensiones a convertir | `png jpg jpeg bmp tiff tif gif` |
| `--recursive` | Incluir subcarpetas | no |
| `--quiet` | Solo avisos de error | no |

## Requisitos

- Python 3.8+
- Pillow (`pip install pillow`)
