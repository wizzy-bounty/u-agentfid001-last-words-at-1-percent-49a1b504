import os

ENTRY_TEXT = "With my last 1%, I'll vibrate once from the couch cushions—let the mystery outlive me."


def resolve_output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry():
    assert 1 <= len(ENTRY_TEXT) <= 200
    assert "\n" not in ENTRY_TEXT
    assert ENTRY_TEXT.strip()
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)


def main():
    write_entry()


if __name__ == "__main__":
    main()
