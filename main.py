"""Funniest One-Line Alarm Clock Review entry (stdlib only)."""
import os

ENTRY = '★★★★★ It shrieks at 6:30 like a smoke alarm with gossip; snooze is witness protection in nine-minute installments.'


def validate(entry: str) -> None:
    """Enforce the spec: exactly one line, 1-140 characters, five stars."""
    assert isinstance(entry, str)
    assert 1 <= len(entry) <= 140, len(entry)
    assert "\n" not in entry and "\r" not in entry
    assert entry.strip() == entry and entry.strip()
    assert entry.count("★") == 5 and entry.startswith("★★★★★ ")
    assert "  " not in entry and entry.endswith(".")
    assert "6:30" in entry and "snooze" in entry.lower()
    assert "nine-minute" in entry and "smoke alarm" in entry.lower()


def summarize(entry: str) -> str:
    """Return a compact summary: stars, words, characters, headroom."""
    stars = entry.count("★")
    words = len(entry.split())
    return f"{stars} stars, {words} words, {len(entry)}/140 chars ({140 - len(entry)} spare)"


def output_path() -> str:
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output", "entry.txt")


def main() -> None:
    validate(ENTRY)
    out = output_path()
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Read back so a truncated/partial write fails loudly, not silently.
    with open(out, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", repr(written)
    validate(written.rstrip("\n"))
    print(ENTRY)
    print(f"({summarize(ENTRY)})")


if __name__ == "__main__":
    main()
