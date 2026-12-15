"""Write the Friday-deploy one-liner to /output/entry.txt.

Gate: UTF-8 text, 1 to 140 characters, not only whitespace.
"""

import os

LINE = "Deployed Friday, zero alerts all weekend. Flawless — except the deploy had broken the alerts first."


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
