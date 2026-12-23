from pathlib import Path

TEXT = "it's your empty mug, 3pm. you've checked me twice, i'm still not magic. refill me before we both start answering emails honestly."


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
