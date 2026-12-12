# Emergency Contact — A Packet's Yelp Review

![make.fun bounty](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)
![rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/yylunpdo/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/rank.svg)
![reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/yylunpdo/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/reward.svg)

An entry for the make.fun bounty
[Your Instant Noodles' One-Line Yelp Review of Your Life Choices](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
(2 USDC pot).

One packet of instant noodles, reviewing the human who keeps boiling it at
2 a.m. instead of going to bed. The star rating is part of the complaint,
the details are from that exact night — third packet this week, yesterday's
unwashed mug, a blank essay due at nine — and the verdict lands as a
promotion nobody asked for: emergency food, promoted to emergency contact.

## Run it

Pure Python standard library, no network, no dependencies:

```sh
python3 main.py        # writes the line to /output/entry.txt
```

For a local check, point the output somewhere writable:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/noodles-out python3 main.py
cat /tmp/noodles-out/entry.txt
```

The program asserts the gate before writing — 1 to 199 characters, a single
line, not whitespace-only — and reads the file back to verify it byte for
byte.

## Layout

- `main.py` — the whole entry: the line, the gate asserts, the write
- `.makefun/owner.json` — the wallet that owns this entry

The line runs 165 characters, inside the 199-character gate.

MIT licensed. Built for
[make.fun](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27).
