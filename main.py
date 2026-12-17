"""Write one dependency excuse to the configured output path."""

import os

LINE = "I swear it's the last one: a tiny helper that imports 412 packages just to prove I have a dependency problem."


def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
