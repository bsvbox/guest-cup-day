import os
from pathlib import Path


HOLIDAY = (
    "Guest Cup Day: Set an extra cup for the good news still finding "
    "your address, toast its journey, and leave the chair hopefully empty."
)


MAX_CHARACTERS = 140


def main() -> None:
    if not 1 <= len(HOLIDAY) <= MAX_CHARACTERS:
        raise ValueError("holiday must contain 1 to 140 characters")
    if not HOLIDAY.strip() or "\n" in HOLIDAY:
        raise ValueError("holiday must be one non-empty line")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output = output_dir / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(HOLIDAY, encoding="utf-8")


if __name__ == "__main__":
    main()
