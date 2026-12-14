import os

ENTRY = "I whisper to my assistant at night so my wife won't hear me asking how to apologize to her."


def main():
    # Guard the one-line, 140-character entry limit before writing anything.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 140
    out_path = os.environ.get("ENTRY_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
