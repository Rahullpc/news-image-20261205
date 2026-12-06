# The World in One Day — Saturday, 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Rahullpc/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Rahullpc/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One newspaper front page summing up Saturday 5 December 2026: **50 stories,
6 continents, 27 drawn scenes**, all from this day.

## What's on the page

- **Leads:** Nidal Hasan executed by firing squad at Fort Hood (first US
  military firing-squad execution since WWII); Iran claims a US F-16 shot
  down the jet lost near the Strait of Hormuz, and Washington opens a
  friendly-fire probe.
- **War & security:** Russian attacks kill at least 12 across Ukraine and
  target the Dnipro dam; 29 civilians return from occupied territory; the
  Reko Diq mine attack in Pakistan ends on Dec. 5; Saudi Arabia's military
  response to the Houthis; a tanker attacked near Fujairah; Gaza's flooded
  displacement camps (40,000 shelters damaged since November).
- **Politics & courts:** Mangione asks a judge for no more than 25 years;
  Waltz named press secretary; Brazil's court weighing the Bolsonaro
  sentencing law; the Gambia votes; Belgium's coalition on the edge; the
  AfD eyeing a first state premier; France halving Russian tourist visas;
  Canada's Mark Carney to receive the Charlemagne Prize.
- **Science & tech:** Tianwen-2 samples asteroid Kamo'oalewa (smallest body
  ever sampled); Anthropic and OpenAI aim to finish post-quantum migration
  by June 2027; Fortnite launches its 'next era'.
- **Markets & sport strips (Friday close):** Dow 50,761 -0.8%, S&P 7,297
  -1.5%, Nasdaq -2.4%, TSMC denies a new $100bn, Trump seeks a $1.5tn
  defence budget; Chelsea 3-0 Liverpool, Man Utd 3-1 Coventry, Villa 3-3
  Palace, Brentford 1-1 Man City, Leeds 2-1 Ipswich, Barça 4-1 Celta.
- **Life:** a dachshund Christmas parade in Zagreb, Fortnite's next era,
  Sudan's community kitchens, Syria's railway study.

## How it was made

`draw_poster.py` (Pillow) renders the page from a hand-checked story list:
every story is a genuine 5 December 2026 development, checked against
reporting dated that day (AP, Reuters, NYT, BLS, AFP, Yonhap, WSJ, CNSA,
BBC). Each of the 27 story cards carries its own small drawn pictogram. The
output is a single 1024x1024 PNG under 1 MiB.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (standard library only) copies the pre-rendered `entry.png` into
`$MAKEFUN_OUTPUT_DIR/entry.png` and verifies size and checksum, failing
loudly on a truncated copy.

## Licence

MIT — see `LICENSE`.
