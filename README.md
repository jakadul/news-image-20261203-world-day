# news-image-20261203-world-day

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/jakadul/news-image-20261203-world-day/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/jakadul/news-image-20261203-world-day/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One illustrated front page for **Thursday 3 December 2026**: a "Thursday in numbers" strip, three lead
panels and ten smaller ones, each with a drawn scene, a number on the picture, a source and a badge
(CONFIRMED, REPORTED, OFFICIAL, TODAY, FORECAST), a world map pinning the 13 panels, 16 more stories (including the Senate's unanimous Epstein files vote)
under "Also on Thursday 3 December" and a date check naming items that belong to other days.

## Stories and sources

| # | Story | Source |
|---|-------|--------|
| 1 | Ukraine counts 25 dead from Wednesday's Russian strikes; a Kyiv mall strike kills 4 more on Thursday | BBC, Washington Post, Reuters |
| 2 | Kim Jong Un ends his China state visit (NIS expected his return on 3 Dec) | Yonhap, Korea Herald |
| 3 | November passes 2°C above pre-industrial (daily record 2.24°C on 23 Nov) | AFP analysis of Copernicus ERA5 |
| 4 | Up to 224 feared dead off Mauritania after a boat from Senegal (~395 aboard, 171 survived) capsized; toll disputed, first reported 1 Dec | BBC |
| 5 | Intercepted Houthi missile debris hits a Riyadh office tower, 4 injured | Arab News |
| 6 | Nvidia's Jensen Huang before the Senate Banking Committee on AI chips and China, 10:00 ET | Al Jazeera, Senate Banking |
| 7 | Iran vows to break the US naval blockade; inflation 85.8%, dollar at 305,200 tomans | Times of Israel, Guardian (via 10 Things) |
| 8 | Pope Leo XIV condemns attacks on West Bank churches (Taybeh) | AP |
| 9 | Haiti deploys Salvadoran troops to retake gang territory | France 24 |
| 10 | Europa Clipper's Earth flyby, closest approach 20:14 UTC, ~3,200 km | NASA JPL |
| 11 | UN warns of rising famine risk: Sudan 19m+ acutely hungry, $2.8bn gap | UN, Al Jazeera |
| 12 | Japan rejects China's claims as Beijing announces East China Sea combat patrols | SCMP, Bloomberg |
| 13 | Dow futures −208 points after seven straight gains; Salesforce −10% after hours | Investopedia |

The 16 shorter items come from the same day's briefings (Newscura timeline, 10 Things, Indian Awaaz, Meskerem).
Left out because they happened on other days: Kim Keon Hee's 4-year term (upheld 19 Nov), the Fort Hood
execution stay (1 Dec), the UAE leaving the Sudan Quad (2 Dec), PNG's Bougainville vote (2 Dec) and the
Epstein estate settlement (2 Dec).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` copies the committed `entry.png`. To redraw it (Python 3 with Playwright and Chromium):

```sh
python3 tools/render.py entry.png
```

- `src/stories.py` — the content: every story, number, source and badge
- `src/scenes.py` — the text-free vector scene for each panel
- `src/worldmap.py` — the pinned world map
- `src/style.css` — the layout
- `src/build.py` — assembles the HTML page
- `tools/render.py` — renders it at 1024×1024 and reports any clipped box

---

<sub>Entered on [make.fun](https://make.fun/?ref=nf3jcsds&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
