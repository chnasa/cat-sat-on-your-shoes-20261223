"""The Funniest One-Line Excuse for Being Late Because Your Cat Sat on Your Shoes.

Writes one excuse line (132 characters) to /output/entry.txt, the file
the grader reads, falling back to ./output/entry.txt when /output is
not writable locally.
"""
import os

LINE = (
    "Sorry I'm late—my cat is asleep with a paw on each shoe, and when "
    "I reach for them she sighs like I'm late to her meeting, not mine."
)


def main() -> None:
    assert 1 <= len(LINE) <= 159, len(LINE)
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE)
            print(LINE)
            return
        except OSError:
            continue
    raise SystemExit("no writable output directory")


if __name__ == "__main__":
    main()
