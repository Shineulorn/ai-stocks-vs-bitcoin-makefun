"""One macro call, no hedging allowed."""

from pathlib import Path

# Scarcity is, in the end, the whole argument.
MARKET_LINE = (
    "Bitcoin wins the year: the Fed can print money and governments "
    "can print excuses, but nobody can print a 21st million coin."
)
CAP = 180


def call_it() -> None:
    assert 1 <= len(MARKET_LINE) <= CAP, len(MARKET_LINE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(MARKET_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    call_it()
