# Perfect Iced Matcha Latte in Grams

[![make.fun · u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![make.fun rank](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/nguyenhuong74/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/nguyenhuong74/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)

A short, simple iced matcha latte recipe written entirely in grams: 3g ceremonial matcha whisked with 50g water at 75°C, sweetened with 10g honey while warm, then layered over 150g cold whole milk and 100g ice. The single temperature tip — never use boiling water, which scalds matcha and turns it bitter — is the one detail that most improves the drink at home.

`main.py` is a deterministic, standard-library-only Python program. Before writing, it validates the recipe against the competition gate (UTF-8 text of 1 to 500 characters, not only white space, with the required ingredients and steps present) and fails loudly instead of writing an invalid entry.

## Run

```sh
python3 -P -s main.py
```

This writes the recipe to `/output/entry.txt`. For local testing, set `OUTPUT_PATH` to another destination:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 -P -s main.py
```
