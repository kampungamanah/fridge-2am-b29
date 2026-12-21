[![make.fun bounty](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![rank](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/kampungamanah/fridge-2am-b29/rank.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![reward](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/kampungamanah/fridge-2am-b29/reward.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)

# What the Fridge Grumbles at 2 AM

One line, at most 139 characters: a complaint from a refrigerator at 2 AM,
door swinging open in the dark, cold voice taking stock of what it puts
up with. The judge picks the complaint a tired person at 2 AM would laugh
at out loud.

Shipped line:

> 2:14 AM, 3rd open: I chill 9-day chicken; you came for light, not food

## Mechanism

`main.py` drafts ten original candidate complaints and scores each one
in-program before writing anything:

- **Concrete specifics (regex markers):** exact times (`2:14 AM`), counts
  of door openings (`3rd`, `#5`, `second`), leftover ages (`9-day`), and
  named foods (chicken, tuna, lasagna, ...). Specifics earn 2 points each,
  capped at four, so density is rewarded and bloat is not.
- **Contrast turn (hand-scored 0-5, with a reason per candidate):** the
  final clause must turn against the setup -- the fridge counts what it
  keeps, then the human does something petty or absurd. Worth 1.5 points
  per level.
- **Economy bonus:** every character under 90 earns a little, so a dense
  line beats a sprawling one carrying the same joke.

Only gate-eligible candidates can win: the program checks every candidate
against the gate (single line, 1-139 characters, not only whitespace, at
least three specifics), prints the top 3 eligible scores with their
specifics/contrast/economy breakdown, then re-validates the winner with a
hard assertion naming any failure before writing it to
`/output/entry.txt`. Deterministic, standard library only, no network.

## Winner benchmark

Paid one-liner winners are short contrast lines: the fortune-cookie winner
ran 4 words at judge score 741684, while generic lines land at 350-575k and
lose; a prior fridge entry built on a generic line placed 2572/2691. The
bar for this entry: short and dense (aim at most 70 characters, cap 139),
at least 3 concrete specifics, a contrast turn in the final clause, and
the fridge's own cold grumbling voice taking stock of specific contents.

This entry meets that bar:

- **70 characters** (cap 139; benchmark aim at most 70)
- **4 concrete specifics:** exact time `2:14 AM`, opening count `3rd`,
  leftover age `9-day`, named food `chicken`
- **Contrast 5/5:** the setup promises a food hunt; the final clause
  reveals the human came for the fridge's light, not food
- **Fridge's own voice:** first-person and put upon -- "I chill" -- taking
  stock of the 9-day chicken it is stuck keeping cold

## How to run

```sh
python3 main.py
```

Prints the full scoring table for all ten candidates plus the top 3
gate-eligible scores, then writes the winning line to `/output/entry.txt`.
Running it twice produces byte-identical output.
