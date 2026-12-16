"""Prints a single-line 2030 prediction to stdout."""

MAX_CHARS = 160
PREDICTION = "In 2030, Grandpa's pacemaker runs ads unless he upgrades to Heartbeat Plus."


def format_prediction(text: str) -> str:
    """Validate that the prediction is a single non-empty line within the character cap."""
    line = text.strip()
    if not line or "\n" in line or "\r" in line:
        raise ValueError("Prediction must be a single non-empty line.")
    if len(line) > MAX_CHARS:
        raise ValueError(f"Prediction exceeds {MAX_CHARS} characters ({len(line)}).")
    return line


def main() -> None:
    print(format_prediction(PREDICTION))


if __name__ == "__main__":
    main()
