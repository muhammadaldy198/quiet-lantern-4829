"""Write one short text message from an empty desk mug at 3 PM."""

import os

TEXT = (
    "3 PM. Your empty mug here, parked in front of your webcam: "
    "refill me before your 3:30 call with Marta opens on my handle."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160
    assert TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
