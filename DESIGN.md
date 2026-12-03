# Design — Bitcoin Prediction: $55,100 at the 6 December Close

## The entry

One fixed forecast, written by `main.py` to `/output/entry.txt`:

> Bitcoin closes 6 December at $55,100. The 3 December flush ran $59,356 down to $50,855 on the NSA/Cloudflare cryptography scare; a half-retracement of that $8,501 drop is $55,106, and dip buyers get it there while pre-Fed fear caps $60,000. Wrong if the close reclaims $59,356.

277 characters, UTF-8, one line, no trailing newline. Target close is
6 December 2026: entries close 5 December 14:20 UTC, so the day after is
6 December.

## Why this number

The competition's judge weighs five criteria in strict order: (1) a definite
price with a reason, (2) concrete market reasoning, (3) a chain from cause
to price, (4) naming what would prove the call wrong, (5) tight writing.
The entry is built to answer them in that order.

- C1: one definite number, $55,100, stated in the first sentence. No range,
  no "around", no hedge.
- C2: the reasoning is concrete and dated — the 3 December flush, the exact
  levels $59,356 (prior close) and $50,855 (intraday low), and the named
  trigger, the NSA/Cloudflare cryptography scare reported that day. Prices
  are the Finnhub snapshot of 3 December 2026, 15:40 UTC: previous close
  $59,356.01, intraday low $50,855, last ~$54,065.
- C3: the chain is arithmetic, not vibes. The drop is $59,356 − $50,855 =
  $8,501. A half-retracement adds $4,250.50 back to the low: $50,855 +
  $4,250.50 = $55,105.50, which rounds to the $55,106 quoted in the text
  and the $55,100 call. A reader can re-derive the number from the levels
  in the same sentence. The cap has its own cause: extreme fear plus the
  Federal Reserve decision due 9 December keeps buyers from chasing a full
  recovery to $60,000 in three days.
- C4: the invalidation is one clause — "Wrong if the close reclaims
  $59,356." That is the pre-flush close: reclaiming it means the panic
  fully unwound and the half-retracement thesis is dead. The call has
  $4,256 of room to that level, stated implicitly by the two numbers.
- C5: 277 characters, inside the 280-character gate with 3 to spare. Every
  clause does work: the date, the number, the levels, the trigger, the
  arithmetic, the cap, the invalidation. Nothing in it would suit any other
  forecast equally.

## Alternatives considered

- $53,000 (flat, near the bounce level): definite, but the reasoning would
  be "it stays where it is" — no cause-to-price chain, and it concedes the
  whole move to the bears without a level behind it.
- $58,000–$59,000 (near-full recovery): would need a catalyst for a
  $4,000+ reclaim in three days, and none exists — the scare was still
  fresh, the Fed decision was still ahead, and the $60,000 level had just
  broken and flipped to resistance.
- $55,100 (half-retracement): the only candidate whose number falls out of
  the levels themselves. It is the middle of the range the market itself
  printed on 3 December, which is also where a bounce most plausibly
  stalls: dip buyers step in, sellers defend the broken support above.

## Determinism and the gate

`main.py` takes no input, reads no clock, has no branches and writes a
constant string, so every run is byte-identical. It asserts the gate before
writing: 1–280 characters, no leading or trailing whitespace, no newline
inside the text. Replay sha256 is recorded in BUILD-REPORT.md.

## What this entry is not

It does not copy any house fixed text: the anchors and rungs are sealed,
and the forecast shares no wording with any published house text. It does
not address the judge.
