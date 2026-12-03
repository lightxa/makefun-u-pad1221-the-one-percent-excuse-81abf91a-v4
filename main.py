"""One-percent excuse: a butler accepts his fate at one percent.

This entry writes a single fixed line to entry.txt. The line itself
never changes at runtime: it is a constant, assembled once and checked
against the competition gate before anything is written to disk.
Only the Python standard library is used and nothing touches the
network, so every run produces exactly the same file.
"""

import os
from pathlib import Path


# The entry line, kept as two documented fragments so each half can be
# reviewed on its own; they join to the exact line the gate expects.
ENTRY_OPENING = "Very good, sir. I shall now die at one percent,"
ENTRY_CLOSING = " as is traditional in this household."
ENTRY_TEXT = ENTRY_OPENING + ENTRY_CLOSING

# Gate from the competition: entry.txt must hold 1 to 200 characters.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200

# Fallback output folder when MAKEFUN_OUTPUT_DIR is not provided.
DEFAULT_OUTPUT_DIR = "/output"


def _resolve_output_dir() -> Path:
    """Return the output folder, honouring MAKEFUN_OUTPUT_DIR first."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path(DEFAULT_OUTPUT_DIR)


def _household_line() -> str:
    """Return the fixed entry line exactly as it must appear."""
    return ENTRY_TEXT


def _check_gate(line: str) -> str:
    """Self-check the line against the 1 to 200 character gate.

    Raises ValueError if the line is empty, too long, or contains a
    line break, so a bad line can never reach entry.txt.
    """
    length = len(line)
    if length < GATE_MIN_CHARS or length > GATE_MAX_CHARS:
        raise ValueError(
            f"entry length {length} is outside the gate "
            f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS} characters"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must not contain a line break")
    if line != line.strip():
        raise ValueError("entry line must not start or end with whitespace")
    if not all(32 <= ord(ch) < 127 for ch in line):
        raise ValueError("entry line must contain printable ASCII only")
    return line


def _write_entry(output_dir: Path, line: str) -> Path:
    """Write the checked line to entry.txt, with no trailing newline."""
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    return target


def main() -> None:
    """Resolve the folder, check the line, then write entry.txt."""
    line = _check_gate(_household_line())
    target = _write_entry(_resolve_output_dir(), line)
    print(f"wrote {len(line)} characters to {target}")


if __name__ == "__main__":
    main()
