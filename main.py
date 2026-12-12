#!/usr/bin/env python3
"""One-line Yelp review, spoken by the packet itself.

Writes exactly one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
for local testing). Pure standard library, deterministic, no network.
"""

import os
from pathlib import Path

LINE = (
    "★☆☆☆☆ Third packet this week, steeped at 2:07 a.m. in yesterday's "
    "unwashed mug beside a blank essay due at nine: you've promoted "
    "emergency food to emergency contact."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"gate: {len(LINE)} characters"
    assert LINE.strip(), "gate: whitespace only"
    assert "\n" not in LINE, "gate: more than one line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")

    readback = target.read_text(encoding="utf-8")
    assert readback == LINE, "readback mismatch"
    print(f"wrote {target} ({len(LINE)} characters, {len(LINE.encode('utf-8'))} bytes, 1 line)")


if __name__ == "__main__":
    main()
