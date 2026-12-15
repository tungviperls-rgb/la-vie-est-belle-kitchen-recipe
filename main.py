#!/usr/bin/env python3
"""Write the inspired-by La Vie Est Belle kitchen perfume recipe entry."""

import os
import stat
from pathlib import Path

ENTRY = (
    "La Vie Est Belle-inspired kitchen perfume (original, from public notes; makes 20.00g)\n"
    "Weigh on a 0.01g scale (fragrance oils/accords): Top: blackcurrant 0.30g, pear 0.40g. "
    "Heart: iris 0.50g, jasmine 0.40g, orange blossom 0.30g. "
    "Base: praline 0.90g, vanilla 0.60g, patchouli 0.30g, tonka bean 0.30g. "
    "Plus perfumer's alcohol 16.00g. Total 20.00g (4.00g scent + 16.00g alcohol).\n"
    "1) In a clean glass bottle, add base first, then heart, then top; swirl 30 seconds. "
    "2) Pour in alcohol, cap, shake gently 1 minute. "
    "3) Rest dark/cool 14 days, shaking once daily for 7 days, then leave still 2 days. "
    "4) Spray a paper strip; if too sweet/sharp, rest 7 more days.\n"
    "Patch test: dab a drop inside your elbow, wait 24 hours, and do not wear it if skin reddens or itches."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)


if __name__ == "__main__":
    main()
