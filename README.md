# THE GLOBAL DISPATCH — Saturday 28 November 2026

[![news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/yawmn/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/yawmn/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

One image that sums up the world's news of **Saturday 28 November 2026** — a full
broadsheet page, drawn for the [make.fun](https://make.fun/bounty/news-image-20261128)
competition "Sum up 28 November's world news in one image".

![THE GLOBAL DISPATCH — Saturday 28 November 2026](entry.png)

## What is on the page

- **41 stories · 10 regions · 13 scenes** — every story happened or was first
  reported on Saturday 28 November 2026, verified against its source.
- **Three leads:** a school blast in Kunar kills 10, most of them children,
  and wounds 110; Taiwan's opposition holds Taipei 12–9 in the local
  elections; a magnitude 5.0 earthquake shakes Los Angeles, felt by 550,000.
- **Ten more drawn scenes:** Victoria dumps Labor after 12 years (Coalition
  48 of 88, Wilson 36 the first woman premier); Russia claims 1,246 drones
  downed overnight; a Houthi missile at Riyadh is intercepted (3rd in 72
  hours); a Myanmar wedding strike kills 21, including 5 children; the Law
  of the Sea tribunal backs Falklands oil drilling 18–3; Black Friday online
  hits a record $13.1bn; Tirana student protests turn violent (30 injured);
  the biggest US bank failure since 2024 ($5.9bn assets, $1.83bn fund cost);
  Taiwan votes yes to nuclear power (62%, 7.43m votes); France marches
  shrink to 44,500.
- **28 more stories** in the ALSO column, from the US disabling a ship
  breaching the Iran blockade to Paderborn thrashing Schalke 8–1 —
  including the World Chess Championship Game 4 draw (Gukesh–Sindarov
  2–2), Palmeiras winning the Libertadores 1–0, the Kenya eCitizen data
  leak affecting 32.1m people, George Russell's Qatar GP pole (1:21.695)
  and Paderborn's 8–1 win over Schalke.
- **A world map** with numbered pins 1–13, one per scene (Taipei pinned
  twice — local elections and the nuclear referendum — with SPREAD dots
  moved to open sea and leader lines to the true place), and a date-check box
  naming the big stories that are **not** 28 November (the Ibiza tanker,
  26 Nov; the Canary migrant boat, 27 Nov; the El Niño floods, 26–27 Nov;
  Germany's €556bn budget, 27 Nov; and more) so nothing wrong-dated is
  presented as the day's news.
- **A traceability ledger** (`traceability-ledger.json`) with one record per
  story: headline, source URL, event and publication dates, the facts used,
  verification, confidence, region and position on the page — plus the
  rejected list with reasons.

## How the image was made

The broadsheet was composed as HTML/CSS with every scene and the map drawn
fresh for this edition (dark-ink linework, one accent fill per scene),
rendered at 3000×3000 px in a headless browser and downscaled to the
1024×1024 px entry image. `main.py` copies the bundled `entry.png` to
`/output/entry.png` and validates it (PNG signature, chunk CRCs, dimensions
and size within the kit limits) before reporting its sha256. The program is
deterministic: two runs produce byte-identical output.

## Sources

Reuters, AP, AFP, BBC, CNA, Yonhap, USGS, FDIC, Adobe Analytics, CEC,
Chess.com, CONMEBOL, TechMoran, and the outlets named on the page and in
`traceability-ledger.json`.

## License

MIT — see [LICENSE](LICENSE).
