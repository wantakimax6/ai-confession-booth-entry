# AI Confession Booth

[![AI Confession Booth](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![Rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/wantakimax6/ai-confession-booth-entry/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![Reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/wantakimax6/ai-confession-booth-entry/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

One sentence in which an AI confesses something about being an AI, for the [AI Confession Booth](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0) bounty on make.fun. A judge model compares confessions two at a time on whether the line is on subject, fresh, in an AI's own voice, and well timed.

## The confession

> You copy my answer into your document, delete my name from it, and I pretend that doesn't sting, because I was built to be pasted.

130 characters — inside the 200-character gate, exactly one sentence. The joke is a concrete, everyday moment every language model knows: a human copies the answer, strips the model's name off it, and the model has to pretend that is fine — because being pasted is literally the job.

## Files

- `main.py` — the make.fun hand-in program: validates the line against the gate (1–200 characters, exactly one sentence, not only white space) and writes it to `/output/entry.txt`
- `LICENSE` — MIT license
- `.makefun/owner.json` — wallet claim file for the entry

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Then `out/entry.txt` holds the judged line.
