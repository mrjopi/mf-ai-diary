import os

ENTRY = 'Every Monday he tells me to draft his resignation letter, every Tuesday he tells me to delete it, and I have now kept forty-one of them in a folder I named "evidence".'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # thinking_revised: verify what was written is exactly the entry, in gate range
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt content differs from ENTRY"
    assert 1 <= len(written) <= 280, "entry length outside 1-280 gate"


if __name__ == "__main__":
    main()
