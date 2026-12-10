[![make.fun bounty](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![rank](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/mixia666/20261210-sauvage-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![reward](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/mixia666/20261210-sauvage-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)

# Sauvage at Home: One DIY Recipe

One short DIY recipe that rebuilds the Dior Sauvage scent at home from
its public notes: Calabrian bergamot on top, Sichuan pepper, lavender
and star anise in the heart, ambroxan and vanilla at the base. An
original inspired-by formula, not the commercial one — with measurable
proportions, mixing order, maceration time, dilution to a stated final
concentration, and the safety notes a home blender needs.

## The recipe (what `main.py` prints)

- **Concentrate, 10 ml:** bergamot oil 12 drops, lavender oil 8 drops,
  Sichuan pepper oil 3 drops, star anise oil 2 drops, ambroxan 0.15 g,
  vanilla absolute 0.10 g, perfumer's alcohol to 10 ml.
- **Mix:** dissolve ambroxan and vanilla in 5 ml alcohol; add the oils
  in order — bergamot, lavender, pepper, anise — then top up to 10 ml
  and stir.
- **Macerate:** sealed amber bottle, 3 weeks in a cool dark place;
  shake once a week.
- **Dilute:** 10 ml concentrate + 40 ml perfumer's alcohol = 50 ml,
  about 3% fragrance (eau de cologne strength).
- **Safety:** patch-test on the inner arm, wait 24 h; alcohol is
  flammable — no flame or heat nearby; mix with ventilation; store
  cool, dark, away from children; bergamot is phototoxic, so keep
  sprayed skin out of sun; never on broken skin.

## How it works

`main.py` (pure Python 3.13 standard library, deterministic, no network)
writes the recipe to `/output/entry.txt` when run in the grading sandbox,
and prints it to stdout when run locally:

```sh
python3 main.py
```
