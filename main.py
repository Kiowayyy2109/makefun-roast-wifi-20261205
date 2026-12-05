"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single roast line (at most 180 characters) about my own Wi-Fi
to /output/entry.txt.
"""

import os

LINE = (
    "My Wi-Fi has full bars and zero courage \u2014 it drops the call the "
    "second anything important starts, like a coward with excellent posture."
)


def main() -> None:
    # Gate: the scorer only accepts 1-180 characters, a single line,
    # and more than whitespace. Fail loudly here instead of shipping
    # an entry the judge will list with 0 and no rate.
    assert "\n" not in LINE, "roast must be a single line"
    assert 1 <= len(LINE) <= 180, f"roast is {len(LINE)} chars, cap is 180"
    assert LINE.strip(), "roast must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
