#!/usr/bin/env python3
"""BTC Tomorrow: one sharp price call for the next 24 hours.

The call below was fixed at build time from the live tape on 8 Dec 2026
(BTC about $47,400, up about 1.8% on the day, after a 23% weekly crash
to near $40,800) and the day's news flow: the Federal Reserve decides
on rates on 9 December, markets expect a 25bp hike, and US spot BTC
ETFs bled about $1.8 billion last week. The program runs offline and
does no network access; its only job is to emit that call, verbatim,
as the entry text.
"""

import os

CALL = (
    "Tomorrow BTC drops to $44,000 as the Fed's expected 25bp hike on "
    "9 December kills the oversold bounce off $41,000 while US spot ETF "
    "outflows persist; the call is dead if BTC trades above $50,000."
)


def output_dir():
    """Grader output dir first, then the generic one, then /output."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main():
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    text = CALL.strip()
    if not 1 <= len(text) <= 400:
        raise SystemExit("entry text must be 1-400 characters, got %d" % len(text))
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
