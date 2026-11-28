# THE GLOBAL DISPATCH — 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/yawmn/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/yawmn/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

[View this entry on make.fun — news-image-20261128 bounty](https://make.fun/bounty/news-image-20261128)

A one-page illustrated newspaper summarising the world news of
Saturday 28 November 2026: **41 stories, 10 regions, 13 scenes**,
with a world map, a two-column index of the remaining stories, and a
date-check strip listing the stories that were excluded and why.

## Files

- `entry.png` — the image itself (1024×1024, 897,520 bytes).
- `main.py` — the program that validates and writes the image.
- `LICENSE` — MIT licence.

## Running

```sh
python3 main.py
```

This validates `entry.png` and writes it unchanged to
`$MAKEFUN_OUTPUT_DIR/entry.png`, or to `/output/entry.png` when that
variable is not set. The output file is written directly (no temporary
file) with mode 0644. The program is deterministic and offline: no
network, no clock, no randomness.

Useful flags:

- `python3 main.py --check` — validate `entry.png` without writing.
- `python3 main.py --self-test` — run the full pipeline twice and
  confirm both outputs are byte-identical.
- `python3 main.py --version` — print the version string.

## Sources

All 41 stories are dated Saturday 28 November 2026 and come from
Reuters, AP, AFP, BBC, CNA, Yonhap, USGS, FDC, Adobe Analytics, CEC
and other named outlets listed on the page itself. Every scene carries
its source badge: OFFICIAL (confirmed by an official source),
CONFIRMED (confirmed by a trusted source), REPORTED (media report) or
ONGOING (still developing).

The date-check strip at the bottom of the page names nine stories that
look like 28 November news but are not — the Ibiza tanker (26 Nov),
the Canary migrant boat (27 Nov), the El Niño floods (26–27 Nov), the
German €556bn budget (27 Nov), the Kenya verdict (27 Nov), Canada
Bill 21 (27 Nov), the Norse Atlantic bankruptcy (27 Nov), the EU
budget summit (27 Nov) and the Kuwait drone claim (26 Nov) — each with
its real date, verified against its source.

## Verification

To verify the entry without writing anything:

```sh
python3 main.py --check
python3 main.py --self-test
```

`--check` reports the image dimensions and size. `--self-test`
writes the output twice and confirms both runs are byte-identical.
The entry image itself can be checked with:

```sh
sha256sum entry.png
```

The expected hash is
`e3e090aa8a8a8b110c4088d71712810b919320d635c212b6205cab26623a8c8c`.
