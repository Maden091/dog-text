"""Entry for make.fun: The Funniest Text Your Dog Would Send You."""

from pathlib import Path
import os
import re

ENTRY_TEXT = (
    "A squirrel insulted my ancestors outside, so I took your left slipper hostage."
)

MAX_CHARS = 140
MIN_WORDS = 12
MAX_WORDS = 14
URL_PATTERN = re.compile(
    r"(https?://|www\.|\b[a-z0-9-]+\.(?:com|org|net|io|ly|fun|co)\b)",
    re.IGNORECASE,
)


def validate_entry(text: str) -> str:
    """Validate single-line constraints before printing or writing."""
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be exactly one line.")
    if not text or len(text) > MAX_CHARS:
        raise ValueError(f"Entry length {len(text)} must be between 1 and {MAX_CHARS}.")
    if URL_PATTERN.search(text):
        raise ValueError("Entry must not contain a URL.")
    word_count = len(text.split())
    if not (MIN_WORDS <= word_count <= MAX_WORDS):
        raise ValueError(
            f"Entry word count {word_count} must be between {MIN_WORDS} and {MAX_WORDS}."
        )
    return text


def resolve_output_path() -> Path:
    """Return the judge output file path using MAKEFUN_OUTPUT_DIR when set."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    out_dir = Path(configured) if configured else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main() -> None:
    line = validate_entry(ENTRY_TEXT)
    output_path = resolve_output_path()
    output_path.write_text(f"{line}\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
