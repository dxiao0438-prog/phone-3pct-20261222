"""Phone at 3%: one-line comedy entry.

Writes the single line to /output/entry.txt when that directory
exists, otherwise falls back to ./entry.txt in the working directory.
"""

from pathlib import Path

LINE = (
    "3% left, so quickly: clear my search history, and tell the "
    "charger she meant nothing; I was only using her for power."
)


def main() -> None:
    assert "\n" not in LINE and 1 <= len(LINE) <= 140, len(LINE)
    out_dir = Path("/output")
    target = out_dir / "entry.txt" if out_dir.is_dir() else Path("./entry.txt")
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
