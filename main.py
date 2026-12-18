import os
from pathlib import Path

TEXT = "Sorry, I set three alarms, then dreamed I attended, took notes, and got promoted for punctuality."


def main():
    text = TEXT.strip()
    assert 1 <= len(text) <= 150
    assert len(text.split()) <= 20
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
