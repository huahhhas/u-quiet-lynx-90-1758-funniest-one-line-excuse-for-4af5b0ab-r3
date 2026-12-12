"""Funniest One-Line Excuse for Being Late - make.fun bounty entry (R3)."""
import os

ENTRY = "Sorry I'm late: shoes on, keys in hand, then the couch made eye contact and I sat down to hear it out."


def validate(text):
    """Gate check: entry must be a single ASCII line of 1-200 characters."""
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    text.encode("ascii")  # raises if any non-ASCII character sneaks in
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="ascii") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
