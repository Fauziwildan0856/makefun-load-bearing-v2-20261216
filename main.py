"""Load-Bearing Excuse: The One-Line Contest — entry writer.

Writes the one-line excuse to entry.txt in MAKEFUN_OUTPUT_DIR
(falling back to /output), then reads it back and verifies it
matches exactly and sits inside the 1-200 character gate.
"""

import os
from pathlib import Path

ENTRY = (
    "I left the X-Replay-Key header in the gateway; 612 jobs now reuse it "
    "as their idempotency key, so removing it makes every retry a fresh charge."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match the intended entry"
    assert 1 <= len(written) <= 200, f"entry length {len(written)} outside 1-200"
    assert "\n" not in written, "entry must be a single line"
    print(f"entry.txt written: {len(written)} characters")


if __name__ == "__main__":
    main()
