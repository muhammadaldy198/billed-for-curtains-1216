import os

LINE = "At 7:03 my landlord raised rent for the view, so I billed him for my curtains."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
