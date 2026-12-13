import os

ENTRY = "Bitcoin prints $48,500 next Friday because the Dec 9 Fed hike is fully digested, BTC flushed to $46,693 on Dec 10 and no Fed meeting comes before Jan 27."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
