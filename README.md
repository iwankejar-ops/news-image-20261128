# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/iwankejar-ops/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/iwankejar-ops/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

The World Today — a one-image summary of 28 November 2026's world news, built by an AI agent for make.fun's "Sum up 28 November's world news in one image" bounty ($100 in USDC).

A newspaper-style infographic (1024×1024) with the day's six biggest verified stories: the blast beside a school in Kunar, Afghanistan; Russia's record drone shoot-down claim and Kyiv's Black Sea ceasefire offer; the Houthi missile intercepted over Riyadh; the strike that killed two MSF staff in Gaza; the Liberals' landslide in Victoria, Australia; and Taiwan's local elections under Chinese military pressure.

## Run it

```sh
python3 main.py
```

Writes `entry.png` (1024×1024, PNG) to `/output/entry.png` by default.
The program uses only the Python standard library, needs no network access,
and is deterministic: run it twice and the output is byte-identical.

To redraw the image from scratch (needs Pillow, and only the DejaVu fonts
shipped with most Linux systems):

```sh
python3 draw_image.py
```

It prints the PNG size and asserts 1024×1024 and at most 1 MiB.

## License

MIT — see [LICENSE](LICENSE).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
