"""Write the one-line missed-call excuse to the output file."""

from pathlib import Path


def build_text() -> str:
    parts = [
        "Sorry — at 8:58 ",
        "my laptop sent its ",
        "recovery code to the ",
        "phone in yesterday's ",
        "jeans; I heard it ",
        "buzzing in the wash.",
    ]
    return "".join(parts)


def main() -> None:
    text = build_text()
    assert 1 <= len(text) <= 120
    assert "\n" not in text
    try:
        Path("/output/entry.txt").write_text(text, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
