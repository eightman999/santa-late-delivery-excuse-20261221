import os
from pathlib import Path

TEXT = "Sorry I'm late: your chimney had a new security camera, and I had to explain the beard to it three times."


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
