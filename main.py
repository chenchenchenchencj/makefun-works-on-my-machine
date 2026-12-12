"""make.fun entry: It Works on My Machine, the one-line excuse.

Production is down, the tests were green, the demo was perfect, on
exactly one laptop. This program writes the confession that follows,
one line inside the 200-character gate, to /output/entry.txt with no
trailing newline. Plain standard library, deterministic, no network.
ENTRY_OUTPUT is a testing hook that points the output elsewhere. This
script, at least, works on every machine.
"""

from pathlib import Path

EXCUSE = (
    "It works on my machine. We've given it a static IP and told "
    "the cleaning crew not to close the lid."
)
DEFAULT_TARGET = "/output/entry.txt"
TESTING_OVERRIDE = "ENTRY_OUTPUT"
CHARACTER_GATE = 200


def pick_destination() -> Path:
    """Return where the excuse goes: override first, else the default."""
    import os

    chosen = os.environ.get(TESTING_OVERRIDE, DEFAULT_TARGET)
    return Path(chosen)


def render_excuse() -> str:
    """Return the excuse exactly as entered, one line."""
    return EXCUSE


def check_gate(line: str) -> None:
    """Stop unless the line is a single ASCII line inside the gate."""
    if not line.isascii() or "\n" in line:
        raise SystemExit("entry must be a single ASCII line")
    if not 1 <= len(line) <= CHARACTER_GATE:
        raise SystemExit("entry is outside the character gate")


def publish_excuse() -> Path:
    """Write the excuse to disk; return the path written."""
    destination = pick_destination()
    if destination.parent != Path("."):
        destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(render_excuse().encode("utf-8"))
    return destination


def confirm_excuse(destination: Path) -> None:
    """Read the file back and stop unless it holds exactly the excuse."""
    stored = destination.read_bytes()
    wanted = render_excuse().encode("utf-8")
    if stored != wanted:
        raise SystemExit("entry file does not match the expected excuse")


def main() -> None:
    check_gate(render_excuse())
    target = publish_excuse()
    confirm_excuse(target)


if __name__ == "__main__":
    main()
