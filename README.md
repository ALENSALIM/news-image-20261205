# The World in One Picture — Saturday 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/ALENSALIM/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/ALENSALIM/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

## Description

A single 1024×1024 PNG newspaper front page for Saturday 5 December 2026,
drawn entirely in code with Python PIL — no photographs, no network, no
copyrighted images. Newsprint-cream paper, black ink, one red accent for
kickers and rules, deep blue used only inside the lead illustration.

The lead story is Bitcoin sinking below $50,000 on Friday 4 December, down
about 7% to $49,752 — its lowest since early 2024 — after the US National
Security Agency and eight big tech companies warned that AI advances could
threaten the cryptography protecting digital assets. The page also covers
the hostage-taking at Barrick Mining's Reko Diq copper-gold project in
Balochistan, the US Supreme Court clearing the way for the firing-squad
execution of Nidal Hasan at Fort Hood, the blast that killed five at
Russia's Federal Nuclear Centre in Sarov, the F-16 down near the Strait of
Hormuz and its pilot's rescue, a third day of strikes on Kyiv, and an
IN BRIEF strip with seven more stories from around the world.

Every headline is measured against its column width and shrunk until it
fits; every paragraph is word-wrapped to its column and cut only at whole
lines that fit the allotted box — nothing is ever clipped.

## Run it

```sh
python3 draw.py    # renders entry.png (1024x1024, PIL only)
python3 main.py    # copies entry.png to $OUTPUT_DIR (default /output),
                   # verifies it byte-for-byte with SHA-256 and the 1 MiB limit
```

## Layout

- **Masthead** — "The World in One Picture" in large serif bold, dateline
  "SATURDAY 5 DECEMBER 2026", thick black rule plus thin red rule.
- **Lead story** — red kicker "MARKETS — CRYPTO IN FREEFALL", headline
  "Bitcoin sinks below $50,000", deck line, and a drawn illustration: a
  steep falling price chart breaking through a dashed $50,000 line, a
  tumbling gold coin and a cracked shield, with the lead text beside it.
- **Two-column row** — "Hostages at Reko Diq" and "Firing squad at
  Fort Hood".
- **Three-column row** — "Blast kills five at Sarov nuclear centre",
  "F-16 down near Hormuz — pilot rescued" and "Kyiv hit for a third day".
- **IN BRIEF strip** — India, Gambia, Papua, Bolton, Iran, chess and AI.
- **Footer** — "Drawn entirely in code · All times GMT unless noted".

## Licence

MIT — see [LICENSE](LICENSE).

---

Built for the [make.fun](https://make.fun/r/hdce547j) bounty
`news-image-20261205`.
