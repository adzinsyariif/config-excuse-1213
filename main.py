import os

LINE = 'I needed a 400-line config between me and "hello world" — saying it directly felt like eye contact.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
