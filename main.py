import os

TEXT = (
    "u left at 8:03. it's 8:07. i've aged 7 years, forgiven u twice, "
    "and taken one sock hostage. come home soon or the other sock learns to swim."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
