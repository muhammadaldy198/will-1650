"""Write the fridge's will dating line to the grader output file."""

import os

LINE = (
    "Date him: his will leaves you one egg "
    "and seven sauces; he apologizes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    assert LINE.endswith("apologizes.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
