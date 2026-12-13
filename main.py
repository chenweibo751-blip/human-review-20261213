#!/usr/bin/env python3
"""Write one single-sentence product review of being human, star-rated.

Concrete everyday costs (sleep, food, passwords, coffee) escalate to the
refund punchline; 20 words, closing with two of five stars.
"""
import os
from pathlib import Path

ENTRY = ("Great thumbs, terrible battery: I need sleep, food, passwords and a "
         "personality before coffee, and nobody offered a refund. \u2605\u2605\u2606\u2606\u2606")

def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    grader = Path("/output")
    if grader.is_dir() and os.access(grader, os.W_OK):
        return grader
    return Path(__file__).resolve().parent / "output"

def main():
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 180, len(text)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    dest = output_dir()
    dest.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(dest, 0o755)
    except OSError:
        pass
    target = dest / "entry.txt"
    target.write_text(text, encoding="utf-8")
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(text)} chars)")

if __name__ == "__main__":
    main()
