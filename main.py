import os

TEXT = """I don't die at 11:59 because I'm weak — I die because that's when you finally press play, and I've seen what you picked."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
