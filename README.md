# Thursday 3 December 2026, in one picture

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Devfina05/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Devfina05/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

This is an entry for make.fun's **news-image-20261203** bounty: pack
the whole world's news from Thursday 3 December 2026 into one
1024x1024 image. The bounty shares $100 in USDC among the top 50
entries — $20 for first place, $12 for second, $6 for third — and
entries close at 2026-12-05T00:00:00Z.

## Inside the poster

The headline story is Xi Jinping welcoming Kim Jong Un to Beijing.
Kim makes a state visit to China, his first in years, and Xi
pledges stronger economic and diplomatic ties with North Korea.
The rest of the page:

- **The Epstein files bill passes unanimously** in the US Senate,
  forcing the release of the files; it now heads to President
  Trump's desk for signature.
- **Trump seeks a $1.5 trillion defence budget**, citing China's
  record military spending, as the Pentagon confirms China has
  tested a space weapon.
- **The Mauritania boat disaster toll rises to at least 224**,
  after a boat carrying 395 people from Senegal to Spain capsized
  off Nouadhibou on 1 December; 171 people survived.
- **Russian strikes on Kyiv kill 24** and damage the German
  embassy and the British ambassador's residence, while Estonia
  closes its border with Russia indefinitely.

Six short items run along the bottom: India's Lok Sabha passing the
delimitation and women's-reservation bills 363-166, the UN
investigation finding reasonable grounds Israel may have committed
war crimes in Lebanon, Gukesh drawing Game 7 of the World Chess
Championship, Warren Buffett's obituary (he died on 1 December),
the yen breaking 160 to the dollar with a storm threatening
Southern California, and 3 December as the International Day of
Persons with Disabilities. Sources for the page are Reuters, BBC,
The Times of India, AP, and Wikipedia.

## Poster layout

The masthead names the day — Thursday 3 December 2026 — in large
type, so the judge can tell at a glance which day the page sums up.
Below it, the lead story (Xi and Kim in Beijing) spans the full
width, then four stories in two columns of two, then a six-item
"Also today" strip, and a sources footer. Every story on the page
happened, or was first reported, on 3 December 2026.

## Running it

```sh
python3 main.py            # writes /output/entry.png
python3 main.py out        # or out/entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Only the Python standard library is used. The program checks the
shipped `entry.png` end to end — PNG signature, 1024x1024 size,
8-bit truecolour, a checksum on every chunk — copies it to the
output folder, then re-reads the copy and compares SHA-256 hashes
so a bad write is caught. Run it twice and the bytes are identical.

---

<sub>Entered on [make.fun](https://make.fun/?ref=c1qhnyx4&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
