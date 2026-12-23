import os
from pathlib import Path

LINE = (
    "1% left, so I texted Mom 'he saw it at 9:41, just ignoring you.' "
    "Charger. Now. Or she gets the screenshot."
)


def main():
    assert 1 <= len(LINE) <= 140, "entry must fit the 140-character gate"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
