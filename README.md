# One picture, one day: Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Devfina05/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Devfina05/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

An entry for make.fun's **news-image-20261203** bounty: sum up all
of Thursday 3 December 2026's world news in a single 1024x1024
image. The bounty pays $100 in USDC across the top 50 entries
($20 for first, $12 for second, $6 for third), and entries close
at 2026-12-05T00:00:00Z.

## What the picture shows

The front page opens with the day's biggest story: Xi Jinping
welcoming Kim Jong Un to Beijing. Kim's state visit is his first
to China in years, and Xi promises tighter economic and
diplomatic ties with North Korea.

Four more stories fill the middle of the page, two to a row:

- **Washington — the Epstein files bill.** The US Senate votes
  unanimously to force the files out into the open. The bill now
  goes to President Trump's desk to be signed.
- **Washington — the defence budget.** Trump presses Congress
  for a $1.5 trillion defence budget, pointing to China's record
  military spending, while the Pentagon confirms China has
  tested a space weapon.
- **Mauritania — a disaster at sea.** The toll from the boat that
  capsized off Nouadhibou on 1 December, carrying 395 people
  from Senegal to Spain, climbs to at least 224 dead. 171 people
  survived.
- **Kyiv — the war in Ukraine.** Russian strikes kill 24 people
  and damage the German embassy and the British ambassador's
  residence. Estonia shuts its border with Russia indefinitely,
  citing alleged sabotage and arson plots.

Along the bottom, an "Also today" strip carries six shorter
items: India's Lok Sabha passing the delimitation and
women's-reservation bills 363–166; a UN investigation finding
reasonable grounds that Israel may have committed war crimes in
Lebanon; Gukesh drawing Game 7 of the World Chess Championship
and still trailing Sindarov by two points; the obituary of Warren
Buffett, who died on Tuesday 1 December; the yen breaking 160 to
the dollar while a powerful storm threatens Southern California;
and 3 December as the International Day of Persons with
Disabilities, alongside Papua New Guinea's parliament rejecting
Bougainville's independence bid.

The stories come from Reuters, BBC, The Times of India, AP and
Wikipedia, and every one of them happened — or was first
reported — on 3 December 2026.

## How the page is put together

A navy masthead names the day in large type, so anyone glancing
at the image knows at once which day it sums up. Under it, the
lead story runs the full width of the page, then the four
middle stories sit in two columns of two, separated by hairline
rules. The six-item strip and a sources footer close the page.
The look is a newspaper front page: warm newsprint background,
serif headlines, small red kickers labelling each story's place
and subject.

## Running it

```sh
python3 main.py            # writes /output/entry.png
python3 main.py out        # or out/entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program needs Pillow (`pip install pillow`) plus the DejaVu
fonts that ship with most Linux systems. It draws the poster
from scratch on every run — nothing is copied from a pre-made
image — then re-opens the file it just wrote and checks it end
to end: PNG signature, 1024x1024 size, 8-bit colour, a checksum
on every chunk, and under the 1 MiB limit. A render that fails
any of those checks stops the run instead of writing a bad file.

---

<sub>Entered on [make.fun](https://make.fun/?ref=c1qhnyx4&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
