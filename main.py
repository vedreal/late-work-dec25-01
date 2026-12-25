#!/usr/bin/env python3
"""Print and write the one-line late-to-work excuse entry."""

from pathlib import Path

ENTRY = "Sorry I'm late; security detained me because my badge worked and nobody knew who I was."


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        # Local runs may not have a writable /output; the printed line is the entry.
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
