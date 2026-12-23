# image-to-webp

Agent skill that converts images (**PNG, JPG/JPEG, BMP, TIFF, GIF**) to **WebP**
using a reusable Python script based on [Pillow](https://pillow.readthedocs.io/).

Preserves the alpha channel and exact dimensions; animated GIFs / multipage TIFFs
are converted to static WebP (first frame).

Skill name: `images-to-webp`. Works with any compatible agent — OpenCode,
Claude Code, Codex, Cursor, Windsurf and
[70+ more](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) —
through the [skills CLI](https://github.com/vercel-labs/skills) /
[skills.sh](https://skills.sh).

## Install

Requires Node.js >= 22.20.

```bash
# Into the current project (interactive)
npx skills add carlosmca44/image-to-webp

# User-wide (available in all projects)
npx skills add carlosmca44/image-to-webp -g

# Target one agent and one skill, without prompts
npx skills add carlosmca44/image-to-webp --skill images-to-webp -a claude-code -y
```

Preview the skills in this repo without installing:

```bash
npx skills add carlosmca44/image-to-webp --list
```

## Use

Once installed, ask your agent naturally:

> «convierte estas imágenes a WebP» · «convert these images to WebP»

The agent discovers and loads the `images-to-webp` skill, then runs the script.

### Direct use (without an agent)

```bash
# From a cloned copy of this repo:
python3 skills/images-to-webp/scripts/convert_to_webp.py            # current dir -> Conversion/
python3 skills/images-to-webp/scripts/convert_to_webp.py -s ./imgs -o ./out -q 80

# After installing with the skills CLI (shared copy):
python3 .agents/skills/images-to-webp/scripts/convert_to_webp.py -s ./imgs
```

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

## Repo layout

```text
image-to-webp/
├── README.md
└── skills/
    └── images-to-webp/
        ├── SKILL.md                    # skill definition for the agent
        └── scripts/
            └── convert_to_webp.py      # conversion tool
```

## Requirements

- Python 3.8+ and Pillow (`pip install pillow`) to run the script.
- Node.js >= 22.20 for `npx skills`.
