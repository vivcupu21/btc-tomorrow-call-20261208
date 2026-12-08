#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call (one coherent thesis, two sentences) to
$MAKEFUN_OUTPUT_DIR/entry.txt.

The call is frozen in this file: the program performs no network access
and reads no market data at run time. It was grounded on 8 Dec 2026
(~07:15 WIB) in BTC trading near $47,500 after snapping back from the
$40,833 crash low of 5 Dec to a $48,767 high on 7 Dec, with the Fed's
December meeting (8-9 Dec) deciding on 9 Dec at 2:00 PM ET, a 25bp hike
widely expected.

Stdlib only. Runs under `python3 -P -s` with a read-only filesystem
apart from $MAKEFUN_OUTPUT_DIR.
"""

import os
import sys

CALL = (
    "Tomorrow BTC fades its snap-back from the $40,833 crash low and closes "
    "near $45,000, as the Fed's expected 25bp hike on Dec 9 drains the bounce "
    "that already stalled at $48,767. "
    "The call is dead on a daily close above $48,767."
)

# The house gate rejects anything outside 1-400 UTF-8 chars, and the
# judge only scores a call that names a direction, one catalyst and an
# exact invalidation. Refuse to write a call that fails any of those
# instead of shipping a silent invalid entry.
REQUIRED_TOKENS = ("$45,000", "$48,767", "Dec 9", "Fed")


def check_call(call: str) -> None:
    if not 1 <= len(call.encode("utf-8")) <= 400:
        raise SystemExit("call must be 1-400 UTF-8 characters, got %d"
                         % len(call.encode("utf-8")))
    sentences = [s for s in call.split(".") if s.strip()]
    if len(sentences) != 2:
        raise SystemExit("call must be exactly 2 sentences, got %d"
                         % len(sentences))
    for token in REQUIRED_TOKENS:
        if token not in call:
            raise SystemExit("call is missing required token: %s" % token)


def main() -> int:
    check_call(CALL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Atomic write: a reader never sees a half-written call, and the
    # bytes on disk are exactly CALL (no trailing newline added).
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(CALL)
    os.replace(tmp_path, path)
    print(CALL)
    return 0


if __name__ == "__main__":
    sys.exit(main())
