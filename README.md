# Duskline News Front 20261206

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Sesshomaru-9/duskline-news-front-20261206/rank.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Sesshomaru-9/duskline-news-front-20261206/reward.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A newspaper front page summing up the world news of Sunday 6 December
2026 in one image, for make.fun's
`u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1` bounty.
Every story names its source and the date 6 December 2026.

Lead story: Pakistan ends the Reko Diq mine siege in Balochistan —
militants stormed the copper-gold mine on Friday night, taking about 30
workers hostage; eight people were killed, including three foreign
workers, and more than 950 staff were rescued. Also: a U.S. F-16 goes
down near the Strait of Hormuz and its pilot is rescued by a drone boat,
Trump names U.N. Ambassador Mike Waltz as press secretary from 1 January
2027, Gambia votes with results due on Sunday night, Modi closes the
police chiefs' conference in Tirupati, Gukesh must win Game 10 of the
World Chess Championship, and Trump says Putin is likely to skip the
Florida G20.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png (1024x1024 PNG)
```

`main.py` (Python 3, standard library only) copies `entry.png` to the
output directory, checking its size and sha256 on the way. The image
itself is drawn by `draw.py` (build-time only, uses Pillow) from the
day's reported news.

## License

MIT — see LICENSE.
