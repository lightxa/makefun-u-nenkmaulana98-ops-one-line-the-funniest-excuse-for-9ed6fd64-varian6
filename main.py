"""One-line excuse entry: a shoe stages a tiny hostage negotiation."""

LINE = (
    "Sorry I'm late: my left shoe hid under the bed and refused "
    "to release my foot until I apologized for yesterday's puddle."
)


import os


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
