"""Entry point for the 2030 one-line prediction bounty."""

from pathlib import Path

LINE = "In 2030, my smart fridge locks the butter until I apologize to yesterday's salad."
MAX_CHARS = 140
FORBIDDEN_TOKENS = ("http://", "https://", "www.")


def validate_line(line: str) -> str:
    """Validate that the prediction is a clean single line within limits."""
    if not isinstance(line, str) or not line.strip():
        raise ValueError("Prediction line must be a non-empty string.")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("Prediction line must be a single line without tabs.")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("Prediction line must not contain control characters.")
    if len(line) > MAX_CHARS:
        raise ValueError(f"Prediction line exceeds {MAX_CHARS} characters.")
    lowered = line.lower()
    if any(token in lowered for token in FORBIDDEN_TOKENS):
        raise ValueError("Prediction line must not contain links or URLs.")
    return line


def main() -> None:
    """Print the validated prediction and optionally write /output/entry.txt."""
    text = validate_line(LINE)
    print(text)

    output_dir = Path("/output")
    if output_dir.is_dir():
        try:
            (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
        except OSError:
            pass


if __name__ == "__main__":
    main()
