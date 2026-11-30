import os

ENTRY = "Sorry — I hallucinated a later deadline, made a flawless plan for it, and met it perfectly."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
