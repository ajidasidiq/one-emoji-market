#!/usr/bin/env python3
"""One emoji for the market today (make.fun bounty).

Live market check, 6 Dec 2026, before this pick was written:
  BTC ~$43,000, down ~15% in 24h and ~27% in 7 days.
  ETH ~$1,300, down ~16% in 24h.
  4 Dec: a record $3.76B of positions liquidated, $3.32B of them longs.
  The market did not dip. It died. Longs were buried, not shaken out.

Draft pick: U+1FAA6 HEADSTONE.
  One glyph carries the whole eulogy: RIP, bull market. Deadpan,
  legible at a glance, and specific to a day of record liquidations.
  The crowd will send charts and blood; a headstone is the funeral.

Revision pass (re-checked against the judge's criteria, in order,
and the live data above before keeping the pick):
  Challengers weighed and rejected:
  - U+1FAEA MOUSE TRAP (the Dec 4 bounce to $53.6k then the dump to
    $42k trapped every dip-buyer): sharper on the day's shape, but
    the joke needs a caption to land, so it loses on criterion 4
    (legible at a glance) and on criterion 2 (funniest) to the
    headstone, which the judge weighs first.
  - U+1FAE0 MELTING FACE (portfolio melting): legible, but it also
    reads as embarrassment, and it fits any red day, not this one.
  - U+1F4B8 MONEY WITH WINGS (money flying away): legible, but
    generic for any down day; fails criterion 5 (picked for today).
  - U+1F4C9 CHART DECREASING / U+1FA78 BLOOD / U+1F480 SKULL: the
    crowd's defaults; a headstone beats them on funniest because it
    is the whole funeral, not just the fact of death.
  Kept: HEADSTONE. It wins criterion 2 (the deadpan eulogy is the
  biggest laugh on a day longs were buried, not shaken out) and
  criterion 4 (RIP + funeral in one glyph, no caption needed), and
  it is specific to today: record $3.76B liquidations is a burial,
  not a dip.
"""

import os

EMOJI = "\U0001faa6"  # HEADSTONE

def main() -> None:
    # Gate: exactly one emoji, no words, no trailing newline.
    assert len(EMOJI) == 1 and not EMOJI.isspace()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
