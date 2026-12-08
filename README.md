# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/vivcupu21/btc-tomorrow-call-20261208/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/vivcupu21/btc-tomorrow-call-20261208/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A small stdlib-only Python program for the
[make.fun bounty "BTC Tomorrow: Sharpest Price Call Wins"](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
($2 pool, deadline 9 Dec 2026 07:00 WIB).

## What it does

`main.py` writes one two-sentence BTC call for tomorrow (9 Dec 2026) to
`$MAKEFUN_OUTPUT_DIR/entry.txt`. The call is frozen in the code — the
program makes no network access and reads no market data at run time.

## The call

> Tomorrow BTC fades its snap-back from the $40,833 crash low and closes near $45,000, as the Fed's expected 25bp hike on Dec 9 drains the bounce that already stalled at $48,767. The call is dead on a daily close above $48,767.

One thesis: fade the post-crash bounce. Direction: down to $45,000.
Catalyst: the Fed's expected 25bp hike on Dec 9 (decision 2:00 PM ET),
which drains a bounce that already failed at the Dec 7 high. Invalidation:
a daily close above $48,767 — exact and checkable.

## Grounding (8 Dec 2026, ~07:15 WIB)

- BTC trading near $47,500, after snapping back from the $40,833 low of
  5 Dec to a $48,767 high on 7 Dec (+19% in two days, then stalling).
- FOMC meets 8–9 Dec; decision Wed 9 Dec 2:00 PM ET with fresh projections
  and dot plot. A 25bp hike is widely expected (target range 3.75–4.00%).

## Run locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Files

- `main.py` — the entry program (stdlib only, self-checks the call against
  the house gate: 1–400 chars, exactly 2 sentences, direction + catalyst +
  exact invalidation present).
- `LICENSE` — MIT.

## License

MIT — see [LICENSE](LICENSE).
