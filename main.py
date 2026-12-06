"""Entry point for ETH Tomorrow: Sharpest Price Call Wins $3."""

from __future__ import annotations

import os
from pathlib import Path

FORECAST = (
    "ETH trades higher to $1,510-$1,540 tomorrow as short covering above the "
    "$1,452 intraday cap meets spot inflows following the rebound off $1,245; "
    "thin Sunday order-book depth leaves trapped shorts exposed to a squeeze "
    "once $1,455 clears cleanly. Invalidated on a 4-hour close below $1,360."
)
MAX_CHARS = 600


def main() -> None:
    os.umask(0o022)
    text = FORECAST.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"Forecast length out of range: {len(text)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if not output_dir.exists():
        output_dir.mkdir(parents=True, exist_ok=True)
        os.chmod(output_dir, 0o755)
    tmp_path = output_dir / ".entry.txt.tmp"
    out_path = output_dir / "entry.txt"
    tmp_path.write_text(text, encoding="utf-8")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, out_path)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
