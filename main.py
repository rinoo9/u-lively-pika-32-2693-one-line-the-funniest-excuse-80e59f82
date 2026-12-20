"""Write the one-line sick-day excuse entry."""

import os

LINE = (
    "Sorry, I can't come in \u2014 my fever hit 102, I tried to answer "
    "emails, and I just approved my own resignation letter and cc'd Dana."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
