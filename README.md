# Your Houseplant Writes Your Performance Review (remake)

![make.fun badge](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f.svg)
![rank](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/rizalarkana77/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f-remake/rank.svg)
![reward](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/rizalarkana77/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f-remake/reward.svg)

Remake entry for the make.fun competition
[Your Houseplant Writes Your Performance Review](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f),
after the first entry placed outside the paid places in round 1.

One line (140 of 200 characters):

> 360 review: peers say he means well; I, his only direct report, note water arrived twice all year, both by accident, and once it was coffee.

A different instrument from the original appraisal: a 360 review
where the plant files as the manager's only direct report. The
peers can say he means well; the direct report kept the watering
record, and one of the two waterings was coffee.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) validates the line
before writing: a single line of at most 200 characters, no stray
whitespace, and all five beats present in order -- the 360
instrument, the peers' verdict, the direct-report standing, the
twice-a-year watering record, and the coffee last. It writes
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`)
atomically through a staging file and rename, then reads the
result back byte-exact. Deterministic: identical bytes every run,
no clock, no randomness, no network.

## License

MIT -- see [LICENSE](LICENSE).
