#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by Bleu de Chanel blend.

Writes a single short recipe text (UTF-8, no trailing newline) to the
output path chosen by the make.fun grader environment.
"""

import os
from pathlib import Path

# Notes structure (public list only): top grapefruit/lemon/mint,
# heart ginger, base cedarwood/sandalwood/incense.

RECIPE = (
    "Kitchen Perfumery: Inspired-by Bleu de Chanel (original blend)\n"
    "Grapefruit 1.2g, lemon 0.8g, mint 0.3g, ginger 0.5g, cedarwood 1.5g, "
    "sandalwood 1.2g, incense 0.5g, perfumer's alcohol 24.0g (30g total).\n"
    "Mix cedarwood, sandalwood and incense first; rest 10 minutes. Stir in "
    "ginger and mint, then add grapefruit and lemon last. Pour in the alcohol "
    "slowly, swirl gently, and seal in dark glass.\n"
    "Macerate 7-14 days in a cool dark place, shaking briefly each day; "
    "strain if cloudy, then bottle.\n"
    "Patch-test one drop on the inner elbow and wait 24 hours before wearing; "
    "stop use if irritation occurs."
)


def output_path() -> Path:
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return Path(explicit)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
