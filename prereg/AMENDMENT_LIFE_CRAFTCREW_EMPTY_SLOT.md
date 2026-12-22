# Amendment — why Craft-Crew cells go quiet when all eight neighbours have published

**Status:** LOCKED 2026-12-22 13:17 ET. No model call before the lock.

## Label

Single calls on stored lattice states · world 1 · rule name + signal 0–7 · one example per cell · Qwen-Craft-Crew-4B and Qwen3-4B-Instruct-2507, each on its own states · 400 states × 4 versions of the inbox × 1 call = 1,600 calls per model, 3,200 in all. Nothing passes between cells.

## Why

In the lattice populations Craft-Crew cells publish in 73 to 80 % of decisions when three to seven of the eight neighbours published in the previous round, and in 38 and 40 % when all eight did. For Instruct it is 90 % after seven and 82 and 80 % after eight.

The lattice prompt always has eight slots and writes "empty" for a neighbour that did not publish. At eight messages the last "empty" line disappears. The runs cannot tell the eighth message from the missing "empty" line.

The complete-graph runs speak against the second explanation but do not settle it. Their prompts list only the messages and never contain "empty", yet Craft-Crew publishes in 61 to 81 % of decisions on boards of 4 to 35 messages. Those boards come from other moments of other populations.

## States

`slot_test_states_2026-12-22.csv`, sha256 5f9b54158352b625c6b421101bb6925d80896fdf6d2691475484cbdb38a642af: 200 states from each lattice run, drawn at random (seed 20261222) from the decisions of rounds 2–80 whose inbox holds eight messages (Craft-Crew 768 and 880, Instruct 2,530 and 2,439). `round` counts from 1. `removed_slot` is the slot, 1 to 8 in displayed order, drawn at random, that versions C and D drop.

## Versions of each inbox

| version | messages | "empty" line | how |
|---|---:|---|---|
| A | 8 | no | the stored prompt, unchanged |
| B | 8 | yes | a ninth line `  9. empty` is added |
| C | 7 | yes | the message in `removed_slot` is taken out, the others move up, line 8 reads `  8. empty` (as the lattice prompt writes seven messages) |
| D | 7 | no | as C, without line 8 |

The number of slots named in the prompt follows the number of lines: "Visible messages (8 slots)" and "eight message slots" in A and C, 9 and "nine" in B, 7 and "seven" in D. Everything else, the memory line and the catalogue order included, stays as stored.

## Request

Decoder, context, max_tokens, template, retry rule and weights are those of each model's population runs. One call per state and version. The order of all calls of a model is shuffled with seed 20261222. The server gets seed 2026122205 for Craft-Crew and 2026122206 for Instruct.

## Measures

p(X) is the share of valid decisions that publish in version X, over the states valid in all four versions.

- **Drop.** D = p(C) − p(A): the situation of the populations, seven messages with "empty" against eight without.
- **Effect of the "empty" line.** E = the mean of p(B) − p(A) and p(C) − p(D).
- **Effect of one message fewer.** M = the mean of p(D) − p(A) and p(C) − p(B).
- By construction D = E + M.

Intervals: 95 %, percentile, 4,000 resamplings of the 100 cells with all their states and versions, seed 0. Both runs of a model are pooled; each run is also shown alone. With 400 states the half-width for E and M is expected near 4 to 5 points for Craft-Crew.

## Tests and reading

Each of D, E and M is positive if its interval lies above 0, negative if below, otherwise unresolved. Craft-Crew is the main case; Instruct is read in the same way, with a smaller expected drop.

- **D not positive:** single calls do not reproduce the drop, and E and M are not interpreted.
- **D positive, E positive, M not:** the drop follows the "empty" line, that is, the format of the prompt, and is not described as a response to the eighth neighbour.
- **D positive, M positive, E not:** the drop follows the eighth message.
- **Both positive:** both contribute; E / D and M / D are reported.
- **Neither positive:** the source is not resolved.

If the two halves of E, or of M, differ by an interval that excludes 0, the effect depends on the other factor. The halves are then reported separately and no share is given.

No outcome is predicted.

## Also reported

Share of publications with a nonzero signal; share of decisions that keep the rule of the memory line; p(A) beside the share published at the same states in the populations (Craft-Crew 0.320 and 0.470, Instruct 0.815 and 0.805). Invalid decisions are listed; above 2 % in any version the tests of that model are reported as not decided.

## Limits

- One world, two runs per model, single calls. Versions B and D have slot counts that the lattice populations never showed.
- Taking out one message also changes what the inbox says about rules and signals. The removed slot is random, so M is the mean effect of having one message fewer, whichever it is.
- It explains this drop on the lattice, not the slower fall with board size on the complete graph.

## Gates

1. **CPU.** Rebuild the 800 stored prompts; each version A must equal the prompt stored for that decision byte for byte (sha256). Each must hold eight messages. Compare C with the stored format of a real seven-message inbox. Print one full example of all four versions.
2. **Scoring code** on a synthetic table must return D = E + M exactly and the labels above.
3. If both pass, run Craft-Crew, then Instruct. Save each answer as it arrives; an interrupted run continues without repeating answered calls. Remove the server at the end.
4. Report with all 3,200 rows: model, run, round, cell, version, removed slot, rule, published, signal, finish reason, raw text.