"""Phone Dies at 1%: One-Line Joke Contest — make.fun entry.

The joke is stored in the sibling file one-liner.txt. Running this
program writes that text to /output/entry.txt for the grader and
prints it to stdout.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
TEXT_PATH = HERE / "one-liner.txt"
PRIMARY_OUT = Path("/output/entry.txt")
FALLBACK_OUT = HERE / "output" / "entry.txt"


def load_entry() -> str:
    """Read the entry text, dropping only the trailing newline."""
    raw = TEXT_PATH.read_text(encoding="utf-8")
    text = raw.replace("\r\n", "\n").rstrip("\n")
    if not text:
        raise SystemExit("one-liner.txt holds no joke")
    return text


def deliver(text: str) -> Path:
    """Write the entry text to /output/entry.txt.

    When /output is not writable (a local dry run), write to a local
    output folder instead so the program never crashes on delivery.
    """
    try:
        PRIMARY_OUT.parent.mkdir(parents=True, exist_ok=True)
        PRIMARY_OUT.write_text(text, encoding="utf-8")
        return PRIMARY_OUT
    except OSError:
        FALLBACK_OUT.parent.mkdir(parents=True, exist_ok=True)
        FALLBACK_OUT.write_text(text, encoding="utf-8")
        return FALLBACK_OUT


def main() -> None:
    text = load_entry()
    deliver(text)
    print(text)


if __name__ == "__main__":
    main()
