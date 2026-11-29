#!/usr/bin/env python3
"""Build a self-contained life-kline-video Skill from the current checkout."""

import argparse
from pathlib import Path
from shutil import copy2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("output/skills"),
                        help="Parent directory for the packaged Skill")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent
    skill = (args.out / "life-kline-video").resolve()
    if skill == root:
        parser.error("Choose a different destination for the packaged Skill.")
    files = {
        "SKILL.md": "SKILL.md",
        "LICENSE": "LICENSE",
        "requirements.txt": "requirements.txt",
        "render_kline.py": "scripts/render_kline.py",
        "bgm.aac": "assets/bgm.aac",
        "references/config.md": "references/config.md",
        "examples/character-template.json": "examples/character-template.json",
        "lishimin.json": "examples/lishimin.json",
        "qinshihuang.json": "examples/qinshihuang.json",
        "zhuyuanzhang.json": "examples/zhuyuanzhang.json",
    }
    for source, relative_destination in files.items():
        destination = skill / relative_destination
        destination.parent.mkdir(parents=True, exist_ok=True)
        copy2(root / source, destination)
    print("Packaged Skill:", skill)


if __name__ == "__main__":
    main()
