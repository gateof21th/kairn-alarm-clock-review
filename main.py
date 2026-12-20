"""Funniest One-Line Alarm Clock Review entry (stdlib only)."""
import os

ENTRY = '★★★★★ It shrieks at 6:30 like a smoke alarm with gossip; snooze is witness protection in nine-minute installments.'


def main() -> None:
    assert isinstance(ENTRY, str)
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    assert "6:30" in ENTRY and "snooze" in ENTRY.lower()
    out = "/output/entry.txt" if os.path.isdir("/output") and os.access("/output", os.W_OK) else os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
