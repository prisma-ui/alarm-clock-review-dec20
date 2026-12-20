import os

LINE = "Five stars — I now wake up at 6:58 out of pure fear, "
LINE += "two minutes before it can hurt me — so technically it works early."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
