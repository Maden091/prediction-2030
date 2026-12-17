"""Prediction 2030 entry: one-line prediction with stdout and optional output dir."""

import os
import sys

PREDICTION = (
    "In 2030, banks decline your mortgage because your 2024 Spotify Wrapped "
    "looked emotionally unstable."
)


def normalize_prediction(text: str) -> str:
    """Validate and normalize the prediction to a clean single line <= 160 chars."""
    cleaned = text.strip()
    if not cleaned or "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Prediction must be a non-empty single line.")
    if len(cleaned) > 160:
        raise ValueError("Prediction exceeds 160 characters.")
    lowered = cleaned.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("Prediction must not contain URLs.")
    return cleaned


def main() -> int:
    """Print the prediction and write entry.txt when output dir exists."""
    prediction = normalize_prediction(PREDICTION)
    print(prediction)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(output_dir):
        entry_path = os.path.join(output_dir, "entry.txt")
        try:
            with open(entry_path, "w", encoding="utf-8") as handle:
                handle.write(prediction + "\n")
        except OSError:
            pass

    return 0


if __name__ == "__main__":
    sys.exit(main())
