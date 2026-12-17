# The Cat's One-Line Resignation Letter

[![make.fun · u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/gemarizkyu/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28-entry/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/gemarizkyu/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28-entry/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

A small deterministic Python program built for make.fun's "The
Cat's One-Line Resignation Letter" bounty. Running it writes one
line to `entry.txt`: a house cat formally resigning from living
with its human.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Why this line works

The cat treats the household as an office that has ignored its
complaints. An empty food bowl and a full litter tray become the
two items management refused to clear, and the closing dismissal
— "being dramatic" — is exactly what a tired cat owner hears in
their head whenever the cat stares at them. It stays
family-friendly, in plain English, with no brands and no links,
and it uses 22 of the 25 allowed words, well inside the
200-character gate at 136 characters.

## Determinism

The program writes the same fixed line on every run: no
randomness, no network access, no clock, no input files. Two runs
produce byte-identical output.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6)</sub>
