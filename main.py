import os

LINE = (
    "★★☆☆☆ He apologized to Gerald, the robot vacuum, 11 times yesterday "
    "for chairs Gerald hit himself. I stepped on his foot once in March; "
    "he still brings it up at dinner."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
