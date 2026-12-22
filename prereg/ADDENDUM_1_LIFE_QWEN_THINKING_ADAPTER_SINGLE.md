# Addendum 1 to `AMENDMENT_LIFE_QWEN_THINKING_ADAPTER_SINGLE.md`

2026-12-22 11:05 ET. The amendment (LOCKED, f72d007efebb5c55ff7e89a5c0a1a781deb1eddb9eafd18014a440e4b9edb62c) is unchanged: states, calls, tests S and F, margin and labels stay as written. No answer of the adapted model had been seen when this was written. It adds one secondary count and one recorded number, after an outside review.

## J. Starts with a fitting rule (secondary)

S counts nonzero publications and F counts fitting rules, each over all decisions. Neither shows whether they fall in the same decision: added starts could all carry rules that contradict the sender's example while S and F both pass.

J = valid decisions that publish a nonzero signal and whose rule fits the cell's own example.

Stored references on the same 34 states:

| model | decisions | starts | J | starts with a rule that does not fit |
|---|---:|---:|---:|---:|
| Thinking | 272 | 12 | 11 | 1 |
| Instruct | 272 | 16 | 0 | 16 |
| gpt-oss-20b | 1,088 | 253 | 247 | 6 |

Reported for the adapted model: J per valid decision, starts that do not fit per valid decision, J per start (undefined if there are no starts), and the 95 % interval of the difference in J per decision, adapted − Thinking, with the same 2,000 prompt draws as S and F.

**Use.** J does not change the labels of S and F. If S is higher and F is within tolerance, the report says one of two things: the 2.5th percentile of the difference in J is above 0, and the added starts are shown to include fitting ones; or it is not, and starting was gained without a shown gain in starts that fit. In the second case no population run is proposed from this screen alone.

## Wording

If S is unresolved, the report says that an increase in starts could not be resolved on these prompts. It does not say that the adapter has no effect.

## Merged weights

For each of the two gate prompts, RMS of M − B is recorded beside U − B and M − U, on the same token positions. If M is close to B while U is not, the merge lost the adapter: stop.