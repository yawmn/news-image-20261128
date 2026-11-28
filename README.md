# THE GLOBAL DISPATCH — 28 November 2026

One-page illustrated newspaper summarising the world's news from
Saturday 28 November 2026.

## The image

`entry.png` (1024 x 1024, under 1 MiB) packs the whole day onto a
single broadsheet page:

- **41 stories** from **10 regions**, drawn as **13 scenes** plus a
  28-item "ALSO ON SATURDAY" index.
- Three lead scenes: the Kunar school blast (10 killed, 110 wounded),
  Taiwan's local elections (KMT holds Taipei), and the M5.0 Los Angeles
  earthquake.
- A world map with numbered pins (1-13) showing where each scene
  happened.
- Six key figures across the top: 1,246 drones claimed downed, $13.1bn
  Black Friday online sales, 10/110 Kunar, M5.0 LA, 18-3 ITLOS vote,
  62% Taiwan nuclear referendum.
- Every scene carries a bare source badge - OFFICIAL, CONFIRMED,
  REPORTED or ONGOING - with a legend at the foot of the page.
- A "THESE ARE NOT 28 NOVEMBER" strip names the stories that were
  excluded, with their real dates (for example the Ibiza tanker,
  26 Nov), so nothing from another day sneaks in.

## Files

- `entry.png` - the image itself.
- `main.py` - the program that validates and writes the image.
- `LICENSE` - MIT licence.

## Running it

    python3 main.py

This validates `entry.png` and writes it to `$MAKEFUN_OUTPUT_DIR`
when that variable is set, otherwise to `/output/entry.png`. The
output directory is created if it does not exist yet.

Useful flags:

    python3 main.py --check       # validate entry.png only, print ok
    python3 main.py --self-test   # run the pipeline twice, compare bytes
    python3 main.py --version     # print the program version

## Sources

Every story is dated Saturday 28 November 2026 and comes from a
primary or wire source: Reuters, AP, AFP, BBC, CNA, USGS, and official
announcements, among others. Claims that could not be verified are
labelled REPORTED, not stated as fact.

## Determinism

The program is deterministic and offline: no network, no clock, no
temporary files. The same `entry.png` always produces the same output
bytes, and `main.py --self-test` proves it by running the full
pipeline twice and comparing the results byte for byte.
