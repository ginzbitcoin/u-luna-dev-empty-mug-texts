from pathlib import Path

TEXT = "it's your empty mug, 3pm. you've checked me twice, i'm still not magic. refill me before we both start answering emails honestly."


def main() -> None:
    if not 1 <= len(TEXT) <= 160 or "\n" in TEXT:
        raise ValueError("entry must be one line of 1 to 160 characters")
    for output in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(TEXT, encoding="utf-8")
        except OSError:
            continue
    print(TEXT)


if __name__ == "__main__":
    main()
