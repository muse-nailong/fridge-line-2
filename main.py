import os

ENTRY = "Single, well-stocked, emotionally available at 3 a.m.; swipe right if you also whisper 'there's nothing to eat' while staring into me."


def main() -> None:
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
