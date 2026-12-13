"""One line to your boss you would never send."""

SCENE = "At the 9:04 budget meeting"
QUOTE = "you called my raise 'tight',"
TURN = "so I'm lowering it to one stapler"
PAYOFF = "and my dignity back."

BEATS = (SCENE, QUOTE, TURN, PAYOFF)


def build_line() -> str:
    """Assemble the entry from its named beats, in order."""
    line = " ".join(BEATS)
    assert len(line) <= 200, len(line)
    return line


LINE = build_line()


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
