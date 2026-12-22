"""Entry program: writes the entry text to /output/entry.txt."""
import os

ENTRY = "Cold, single, and full of other people's secrets: seeks a partner who labels leftovers - current tenant owns three mustards and a March science experiment."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
