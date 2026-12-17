import os

LINE = (
    "Sweetie, your photo's on my fridge, Wi-Fi password underneath — "
    "now both of you get visited daily. Love, Grandma xoxo"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
