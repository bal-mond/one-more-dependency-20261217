import os

ENTRY = "Just one more — it's only 14 kB, plus 312 transitive friends who refuse to travel alone, and writing isEven myself felt undignified."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
