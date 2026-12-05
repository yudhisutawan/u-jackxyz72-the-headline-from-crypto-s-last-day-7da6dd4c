#!/usr/bin/env python3
"""The Headline From Crypto's Last Day (u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c).

Writes the tournament-winning headline to /output/entry.txt.

Stdlib only, no network, no reads outside this file, deterministic: the same
fixed string is written on every run. The text is exactly one line,
70 characters, plain ASCII.

Tournament: 10 local candidates + 8 Hermes candidates were judged head to
head against the competition's judge criteria (headline from crypto's last
day; funniest; sharpest; real newspaper headline voice and structure; one
line, no explanation). The winner below went 10-0, beating Hermes' best
(H3, the last miner boiling one egg) in the round robin and every challenger
after it, because it reframes the most famous transaction in crypto history:
the man mocked for 16 years as the biggest fool in finance is, on the last
day, the only person who ever got anything real out of crypto.
"""

import os

HEADLINE = "MAN WHO BOUGHT PIZZA WITH 10,000 BITCOIN DECLARED CRYPTO'S ONLY WINNER"


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8, one line, 1-200 chars, not
    # only whitespace. Fail loudly here rather than shipping a bad entry.
    assert 1 <= len(HEADLINE) <= 200, "headline outside 1-200 chars"
    assert HEADLINE.strip() == HEADLINE and "\n" not in HEADLINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(HEADLINE)


if __name__ == "__main__":
    main()
