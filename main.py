"""Write the worst-advice one-line entry."""

import os

TEXT = (
    "'Wing it — best-man speeches are better from the heart.' "
    "I winged 11 minutes, thanked his ex, and invented their childhood dog."
)


def main():
    assert 1 <= len(TEXT) <= 140
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
