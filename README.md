# DIY Inspired-by Black Opium Perfume Recipe

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/15315980484c-lgtm/black-opium-recipe-makefun/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/leaderboard)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/15315980484c-lgtm/black-opium-recipe-makefun/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)

A small Python program that writes a DIY perfume recipe inspired by the
publicly described Black Opium notes — black coffee, vanilla, jasmine,
orange blossom, pear, pink pepper, patchouli and cedar — to
`/output/entry.txt`. This is an original home-blending interpretation,
not the proprietary formula.

The recipe is a 30 g batch with gram weights for every ingredient,
mixing steps, 2–3 week maceration/curing guidance, and patch-test
safety notes. Dark, bitter coffee/patchouli/cedar is balanced against
vanilla as the main sweet note.

## Run

```bash
python3 main.py
python3 main.test.py
```

`main.py` writes only to `/output/entry.txt` (guarded by try/except)
and never writes beside the script.

## License

MIT
