import os

LINE = "I set strict: true to print Hello World, and the config filed 399 follow-up questions I was too polite to close."


def main():
    assert 1 <= len(LINE) <= 300 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
