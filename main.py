import os

LINE = "Database Met Everyone (cache expired; introductions were violent)"
OUTPUT = "/output/entry.txt"


def main():
    alert, sep, _reason = LINE.partition(" (")
    assert sep and len(alert.split()) == 3 and len(LINE) <= 140
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
