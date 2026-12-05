#!/usr/bin/env python3
"""One emoji for the market today (make.fun bounty).

Live market check, 6 Dec 2026, before this pick was written:
  BTC ~$43,375, down ~13% on the day and ~26% in 7 days, ~65% below
  the $126,080 all-time high of 6 Oct 2025. Market cap under $1T.
  24h liquidations ~$3.62B, 497,530 traders liquidated, mostly longs.
  4 Dec alone: a record ~$3.76B liquidated. US spot BTC ETFs saw
  $715.6M net outflows on 3 Dec. The wound is enormous; the market
  keeps trying to patch it with dip-buys and bounce hopium.

FIX (6 Dec 2026): the first pick, U+1FAA6 HEADSTONE, was byte-identical
  to an earlier entry from another account (syndicadite666), so it
  shared their rate and could take no prize. New pick, per the judge's
  brief, criteria in order:

  U+1FA79 ADHESIVE BANDAGE.
  One glyph carries the whole joke: slap a tiny bandage on a market
  that just lost $3.62B in a day and 65% from its high. The bandage
  is the deadpan punchline — the damage is catastrophic and the
  remedy on offer is a sticker. It is legible at a glance (a wound
  being patched), it is the funniest read (the absurd inadequacy of
  the fix, not just the fact of the fall), it is sharp (it lands on
  something true about today: record liquidations, ETF outflows, and
  dip-buyers still trying to patch a hemorrhage), and it is picked
  for today, not any red day: only a day with a $3.6B wound makes
  the bandage funny.

  Why it is unlikely to duplicate another entry: it is a lateral,
  domestic object, not a crowd default. The crowd reaches for charts,
  blood, skulls, fire, coffins and headstones; nobody's first instinct
  for a crash is the first-aid kit. It is also outside the funeral
  family of the duplicated pick, so it cannot collide with it.

  Challengers weighed and rejected this revision:
  - U+1FAAB LOW BATTERY (bull run out of charge): clever and legible,
    but a wry observation rather than a laugh, so it loses on
    criterion 2 (funniest) to the bandage.
  - U+1FA82 PARACHUTE (everyone bailing out): funny, but it also
    reads as "soft landing" hope, so the joke is ambiguous at a
    glance and loses on criterion 4.
  - U+1F9EF FIRE EXTINGUISHER (too late, the house already burned):
    funny, but it sits in the fire family with the crowd default
    U+1F525, so it risks reading as a generic fire pick and loses
    on criterion 5 (picked for today).
  - U+26B0 COFFIN / U+26B1 FUNERAL URN: same funeral joke as the
    duplicated headstone, same collision risk, rejected outright.
  - U+1F198 SOS BUTTON: legible distress call, but a fairly obvious
    pick for a crash day, and it reads as letters as much as a
    glyph, so it loses on criterion 4 to the bandage.
  Kept: ADHESIVE BANDAGE. It wins criterion 2 (the tiny fix for a
  giant wound is the biggest laugh) and criterion 4 (bandage on a
  wound, no caption needed), and it is specific to today: only a
  record-liquidation day makes a bandage the joke.
"""

import os

EMOJI = "\U0001fa79"  # ADHESIVE BANDAGE

def main() -> None:
    # Gate: exactly one emoji, no words, no trailing newline.
    assert len(EMOJI) == 1 and not EMOJI.isspace()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
