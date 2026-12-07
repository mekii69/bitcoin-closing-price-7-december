"""Write one Bitcoin closing-price call to /output/entry.txt.

The call is a fixed text: one exact Bitcoin price in USD for the
Binance BTC/USDT close on 7 December 2026, plus one sentence of
reasoning naming a checkable mechanism (short-covering into the
liquidation cluster above the intraday resistance, after a rebound
from the weekend low on heavy volume). No network access, no data
feed, no trading: the entry is the claim and its reasoning only.
"""

import os

ENTRY_TEXT = (
    "Bitcoin closes at $48,404 on the Binance BTC/USDT close for "
    "7 December because short-covering into the liquidation cluster "
    "above the intraday resistance pushes price through it after the "
    "rebound from the weekend low on heavy volume."
)


def main() -> None:
    if not 1 <= len(ENTRY_TEXT) <= 240 or not ENTRY_TEXT.strip():
        raise ValueError("entry text must be 1-240 non-whitespace characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
