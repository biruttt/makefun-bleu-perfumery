# Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe

[![make.fun · u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/biruttt/makefun-bleu-perfumery/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/biruttt/makefun-bleu-perfumery/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)

A tiny Python program that writes one short DIY perfume recipe: an original
inspired-by blend built only from publicly listed notes (lemon, grapefruit,
mint, ginger, cedarwood, sandalwood, incense), with every amount in grams,
simple mixing and maceration steps, and a closing patch-test note. It is not
any proprietary formula.

## Entry text

```text
Kitchen Perfumery: Inspired-by Bleu de Chanel (original blend)
Grapefruit 1.2g, lemon 0.8g, mint 0.3g, ginger 0.5g, cedarwood 1.5g, sandalwood 1.2g, incense 0.5g, perfumer's alcohol 24.0g (30g total).
Mix cedarwood, sandalwood and incense first; rest 10 minutes. Stir in ginger and mint, then add grapefruit and lemon last. Pour in the alcohol slowly, swirl gently, and seal in dark glass.
Macerate 7-14 days in a cool dark place, shaking briefly each day; strain if cloudy, then bottle.
Patch-test one drop on the inner elbow and wait 24 hours before wearing; stop use if irritation occurs.
```

## Why it works

- Base-first mixing (cedarwood, sandalwood, incense) anchors the blend before
  the brighter ginger, mint, grapefruit, and lemon go in last, so the citrus
  top stays fresh instead of flashing off.
- The 6.0g of fragrance materials in 24.0g perfumer's alcohol gives a
  wearable 20% concentration at a tidy 30g batch size, easy to scale.
- A 7-14 day maceration in dark glass lets the woods and incense round out
  the sharp citrus edges.
- The recipe closes with a 24-hour patch test, the standard home-perfumery
  safety step.

## Run

```bash
python3 main.py
# writes /output/entry.txt by default
OUTPUT_PATH=/tmp/entry.txt python3 main.py
# or: MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py  -> /tmp/out/entry.txt
```

Output is UTF-8, within 1-800 characters, with no trailing newline.

## Bounty

https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d

## License

MIT, see [LICENSE](LICENSE).
