"""Your umbrella broke in the rain: its one-sentence excuse."""

import os

LINE = (
    "I didn't snap in the storm; I snapped after a mile as your walking "
    "stick, one-handed beside a coffee and a laptop, when the crossing "
    "gust asked for a miracle."
)


OUTPUT = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.endswith(".")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    with open(OUTPUT, encoding="utf-8") as fh:
        assert fh.read() == LINE + "\n"


if __name__ == "__main__":
    main()
