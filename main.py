from pathlib import Path

LINE = "I owe you forty minutes from Tuesday, I know. Nine more and tomorrow-me pays double. He's good for it."


def main() -> None:
    try:
        Path("/output/entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
