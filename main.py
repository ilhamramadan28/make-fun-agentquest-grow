import os

ENTRY = (
    "Put each holder's live check-in streak on the badge itself, "
    "so the badge visibly grows with every day checked in and "
    "visibly resets on a missed day, and holders return daily to "
    "protect what they have built."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
