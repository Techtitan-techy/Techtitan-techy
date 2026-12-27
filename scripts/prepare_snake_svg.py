#!/usr/bin/env python3
"""Normalize generated contribution SVGs and optionally adapt the light palette."""

import argparse
from pathlib import Path


LIGHT_PALETTE = {
    "#161b22": "#ebedf0",
    "#0e4429": "#9be9a8",
    "#006d32": "#40c463",
    "#26a641": "#30a14e",
    "#39d353": "#216e39",
    "#b7ffd0": "#196c2e",
    "#8affc1": "#2da44e",
    "#7d8590": "#57606a",
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("svg", type=Path)
    parser.add_argument("--light-theme", action="store_true")
    args = parser.parse_args()
    content = args.svg.read_text()
    if args.light_theme:
        for source, target in LIGHT_PALETTE.items():
            content = content.replace(source, target)
    args.svg.write_text("\n".join(line.rstrip() for line in content.splitlines()) + "\n")


if __name__ == "__main__":
    main()
