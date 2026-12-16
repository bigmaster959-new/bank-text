"""A tiny 2 a.m. bank-text one-liner, assembled beat by beat.

The joke lands in three beats: the alert itself, the sad little
balance it leaves behind, and a vending machine that has quietly
decided to stop associating with the account holder.
"""

from pathlib import Path

# Beat one: the timestamp does the scene-setting. Nothing good is
# ever bought at 2:07 in the morning, and the bank knows it.
ALERT_TIME = "2:07 a.m."
PURCHASE_PRICE = "$47.86"
PURCHASE_ITEM = "an inflatable flamingo"

# Beat two: pi dollars and fourteen cents. Precise, tiny, final.
REMAINING_BALANCE = "$3.14"

# Beat three: the disclaimer that judges anyway, then the machine
# delivering the verdict no human friend would say out loud.
DISCLAIMER = "I'm not judging"
VERDICT = "the vending machine just declined to know you"


def alert_sentence():
    """Open with the charge, stated as flatly as a bank would."""
    return f"{ALERT_TIME} alert: {PURCHASE_PRICE} for {PURCHASE_ITEM}."


def balance_sentence():
    """Follow with what is left, which is the real punchline setup."""
    return f"Balance: {REMAINING_BALANCE}."


def verdict_sentence():
    """Close on the machine's social rejection of its own customer."""
    return f"{DISCLAIMER}, but {VERDICT}."


def assemble_entry():
    """Join the three beats with single spaces into one line."""
    beats = [alert_sentence(), balance_sentence(), verdict_sentence()]
    # Each beat is a complete little sentence; if a future edit drops
    # a full stop, fail loudly here instead of shipping a run-on.
    for beat in beats:
        if not beat.endswith("."):
            raise ValueError(f"beat lost its full stop: {beat!r}")
    return " ".join(beats)


def check_entry(text):
    """Refuse anything that is not a single line inside the limit."""
    if not 1 <= len(text) <= 179:
        raise ValueError(f"entry is {len(text)} chars, limit is 1-179")
    if "\n" in text:
        raise ValueError("entry must stay on one line")
    # A bank text never pads its bad news, so neither do we: no
    # leading or trailing space, and no doubled gaps between beats.
    if text != text.strip() or "  " in text:
        raise ValueError("entry spacing must be clean single spaces")
    return text


def main():
    entry = check_entry(assemble_entry())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry, encoding="utf-8")
    return 0


raise SystemExit(main())
