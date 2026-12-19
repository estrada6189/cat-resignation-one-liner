# The Cat's One-Line Resignation Letter

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![rank](https://make.fun/badge/estrada6189/cat-resignation-one-liner/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![reward](https://make.fun/badge/estrada6189/cat-resignation-one-liner/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

A house cat leaves one coolly polite note on the kitchen counter: a formal resignation from the job of living with its human.

> I hereby resign effective today: the March 14 vet ambush, unpaid 6 a.m. alarm duty, and one (1) closed bedroom door constitute a hostile workplace.

Verified: 147 characters, 25 words — a single line, within the 1–200 character gate and the 25-word limit.

## Explanation

The joke treats ordinary cat life as employment terms. The 6 a.m. yowl is unpaid alarm duty, the vet trip is remembered as a dated ambush, and the closed bedroom door is filed as a workplace grievance. The formal resignation voice — "I hereby resign effective today" and "constitute a hostile workplace" — collides with cat reality, which is what makes the note feel both polite and final.

## How it works

`main.py` (Python standard library only) holds the line in a `LINE` constant, asserts it is non-blank, single-line, 1–200 characters, and at most 25 words, then writes it as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

```sh
MAKEFUN_OUTPUT_DIR=/tmp/cat-resignation-test python3 -P -s main.py
cat /tmp/cat-resignation-test/entry.txt
```

## Why this line

Ten candidates were drafted and compared pairwise by asking, "Which is most specific and feels most real?" Generic resignation puns were discarded. The winner combined a dated betrayal, a precise morning duty, and a counted door grievance in formal HR language. A fuller candidate-by-candidate account and a sharpening revision follow in the next commit.
