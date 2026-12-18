import os
from pathlib import Path

LINE = (
    'Day 3: the five-minute task finished Tuesday; '
    'I\'ve sent Lena 2,880 success pings since, '
    'and she finally replied: "unsubscribe."'
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(LINE)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
