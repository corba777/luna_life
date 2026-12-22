# Addendum 2 to `AMENDMENT_LIFE_QWEN_THINKING_ADAPTER_SINGLE.md`

2026-12-22 11:25 ET. Corrects the margin of test F. The amendment (LOCKED, f72d007efebb5c55ff7e89a5c0a1a781deb1eddb9eafd18014a440e4b9edb62c) and Addendum 1 (ef0f5643751d62266930af4cee29c504bcb4252997f22b75b7f3bf8e8d0920c9) are otherwise unchanged. The adapter had not been merged and no call of the adapted model had been made.

## What was wrong

δ is defined from the 35 ways of splitting Thinking's eight stored calls per state into two halves of four, the same call indices in every state. The printed value 0.0682 (range 0.038 to 0.160) was computed with the calls in the order in which they were written to the file, which is the order of completion, not the call index. The scoring gate caught this: with the calls ordered by index the agent's code gives 0.0606 (range 0.0379 to 0.118).

The reviewer's own code, with the calls sorted by index, gives 0.0608 with NumPy's generator at seed 0 (range 0.0379 to 0.1181) and 0.0625 with Python's (0.0379 to 0.1176).

## Correction

- **δ = the unrounded median from the gate's code**: calls ordered by index 0–7, index 0 always in the first half, 2,000 draws of the 33 prompts, seed 0. It must round to 0.0606. It replaces 0.0682 everywhere in test F.
- The corrected margin is smaller, so F is harder to pass than as printed.
- Everything else in the reference table does not depend on the order of calls and has been reproduced.

## How firm δ is

It comes from 34 states, of which 8 have mixed answers, so it depends on which calls fall together. Over 300 random orders of the calls within states its median is 0.068, with 95 % of values between 0.054 and 0.081. The report also says whether the label of F would change at 0.054 or at 0.081; the label itself uses the corrected δ only.