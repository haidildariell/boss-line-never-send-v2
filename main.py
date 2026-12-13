"""Emit one unsendable line for the boss."""

from pathlib import Path

OPENING = 'Thanks for the "meets expectations" review;'
PLACEMENT = "I hung it by the second-floor fire extinguisher"
REFRAME = "both for emergencies, neither inspected since 2021."


PARTS = (OPENING, PLACEMENT, "—", REFRAME)


def compose() -> str:
    text = " ".join(PARTS)
    if not 1 <= len(text) <= 200:
        raise ValueError(len(text))
    return text


def save(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")


def main() -> None:
    entry = compose()
    save(Path("/output/entry.txt"), entry)
    try:
        save(Path(__file__).with_name("entry.txt"), entry)
    except OSError:
        pass
    print(entry)


if __name__ == "__main__":
    main()
