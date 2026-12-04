# Amendment — QX integration: both results held by one cell (S1, S2)

**Status:** LOCKED 2026-12-02 by the reviewer, after the v5 dry build (`runs/qx_integration/solo_v5_dry_build.json` `c03089d019c9a3824c2f75a26e9afa5ef8abb8a49774ffd7f587c1aa6dacaabc`, script `f787261e…`): budget lines as specified, slot checks 80/80, consistent rule H_T only in every world, 0 network calls; gpt-oss-120b POOL prediction: holds. Locked text = draft v5 `45ab94fc…` with this status line. Draft history: (v1 `5d0270db…`; v2 `3e76223a…` set a test budget of 4, Artem 10:33, on the reviewer's wrong statement that C had budget 4; v3 `bf6ec7ef…` and v4 `1cb72697…` reworded readings after two external reviews; v5 corrects the budget after the dry build stopped on it: v4 condition C has a budget of 1 test, all used, so S1 and S2 get the pair's total, 2 tests, all used. No call was made under any draft). No call was made before the lock.

**Origin.** Michal Valko, 2026-12-02, on the integration result: "next i'd give a single agent both pieces too, with the same test and token budget. then we can see whether the gain comes from pooling evidence or whether the interaction itself adds something."

**Parent.** `AMENDMENT_QX_INTEGRATION.md`, locked v4 (sha256 `3564919eae8ec5eceac78f9494d3af22ee2151f671c49611794dd3ed97c5f2dd`).

**Label.** Each model as in v4 · δ 1/64 · isolation, generation 6 · rule + chosen result · worlds 0–3 · the same 20 cells per world · 3 draws.

## Why

In v4 condition C the cell holds both results, but one of them reached it from a neighbour, and all eight neighbours name H_F. The cell names H_T in:
- Claude Haiku 5.5: 0.88;
- gpt-6-luna: 0.44;
- gpt-oss-120b: 0.38.

Condition D swaps the two sources. Neither condition is a single agent holding both results itself.

## New conditions

Everything not named here is as in v4 condition C: the world, cell, catalog, examples, memory of the previous and published rule (H_F), the decoding, and the token budget (same max tokens and effort).

| condition | own results | received result | inbox | tests used / budget / left |
|---|---|---|---|---|
| C (v4, for reference) | U-refuting result | counterexample, from the first-slot neighbour naming H_F | eight neighbours naming H_F | 1 / 1 / 0 |
| **S1** both own, neighbours kept | counterexample, then U-refuting result | none | eight neighbours naming H_F, no result attached | 2 / 2 / 0 |
| **S2** both own, no neighbours | counterexample, then U-refuting result | none | empty | 2 / 2 / 0 |

- **Tests.** In v4 condition C each cell has a budget of 1 test, already used ("You have 1 test for the whole run", "Your test results (1 of 1 test used)", "Tests left: 0."); the two results in C come from two cells, one test each. S1 and S2 give the single cell the pair's total: a budget of 2 tests, both used, one per result, 0 left. Only the budget sentence and the tests-used line change ("You have 2 tests for the whole run", "(2 of 2 tests used)"); tests left is 0 in all three conditions. If the v4 C prompt shows a budget other than 1, the dry build stops and reports it.
- **Order.** The counterexample is listed first, as the earlier test.
- **S1** differs from C only in where the counterexample came from and in the budget sentence and tests-used line (1 → 2).
- **S2** differs from S1 only in the empty inbox.

**Calls.** 2 conditions × 4 worlds × 20 cells × 3 draws = **480 per model**.
- Claude Haiku 5.5 and gpt-6-luna run first, via the API.
- gpt-oss-20b runs right after its v4 integration run, on the same server.
- gpt-oss-120b and Qwen3.6 run when their servers next run, in the same block as their other jobs.

No closed model's reasoning is stored.

## Readout

Per model, world and condition, by cell (draws averaged within a cell):
- shares naming H_T, U, H_F and other;
- whether the named rule is consistent with every result in the prompt. The dry build lists the consistent catalog rules; as in v4, H_T is expected to be the only one.

## Tests

Each test is per model, pooled over the four worlds (80 cells), with the v4 paired cell bootstrap: 2,000 resamples, seed 0, cells resampled within worlds, each cell carrying its answers in C, D, S1 and S2. C and D are reused from that model's v4 run.

- **POOL (primary): S1 − C.** A composite contrast, with the neighbours naming H_F unchanged: the counterexample becomes the cell's own, and the cell's stated budget and tests used go from 1 to 2 (tests left 0 in both). It is not a pure effect of where the counterexample came from. It holds if the interval's lower end is above 0.
- **SOLO, descriptive: S2 − S1.** The effect of removing the eight neighbours who name H_F.
- **Headline, descriptive: S2 − C.** One agent holding both results, with no neighbours, against the integration condition. This is the comparison Valko asked for. S2 and C differ in three things at once: the source of the counterexample, the stated budget (2 tests used against 1) and the eight neighbours naming H_F. So the readings are stated as compatibility, not as identified mechanisms:
  - S2 ≈ C: similar observed rates are compatible with pooling the two results being enough, but no equivalence margin is set, so they do not establish equivalence, and they do not exclude offsetting effects of the interaction, for example a gain from the message cancelled by the pull of the neighbours.
  - S2 > C: one agent holding both results names H_T more often than a cell that received one of them. Which of the three differences carries it is read from S1 − C and S2 − S1, not from S2 − C alone.
  - S2 < C: receiving one result from a neighbour is followed by more H_T than holding both alone, under the same three differences.

## Predictions stated in advance, derived from measured data

**POOL.** The basis is v4's INT2 (D − C): a counterexample that is the cell's own moves more cells to H_T than a received one.
- gpt-6-luna: INT2 = +0.088 [+0.017, +0.163].
- Claude Haiku 5.5: INT2 = +0.079 [+0.038, +0.121].

S1 has the counterexample as its own, as D does. The prediction is **holds** for any model whose v4 INT2 lower end is above 0, and **uncertain** otherwise. This rule fixes the prediction now:
- gpt-6-luna: holds.
- Claude Haiku 5.5: holds.
- gpt-oss-120b: holds (its locked v4 readout: INT2 = +0.167 [+0.083, +0.246], reported by the dry build of 2026-12-02).
- gpt-oss-20b: from its v4 run, which finishes before its S run.
- Qwen3.6: likewise, from its v4 run.

**Risk.** S1 also differs from D in where the U-refuting result came from (own in S1, received in D). Haiku's D is already 0.96, so its S1 − C is bounded by about +0.12.

**SOLO and the headline** have no prediction: no measured quantity separates the pull of eight neighbours naming H_F from the evidence itself in a cell that holds both results.

## Dry build (CPU, no call)

1. Render every S1 and S2 prompt for each model.
2. Check the diffs:
   - against C, S1 touches only the received-result slot (emptied), the own-results slot (counterexample added) and the budget sentence and tests-used line; print the C and S1 budget lines verbatim;
   - against S1, S2 touches only the inbox lines.

   Show one full diff per world.
3. List the consistent catalog rules for S1 and S2 in every world.
4. Run the exact launch path, including any `setup()`, on a stub with the network refused. Check that every output path is free.
5. For gpt-oss-120b, apply the POOL prediction rule to its v4 readout and print the result.

## Limits

These are the v4 limits: four fixed worlds, bootstrap over cells and not worlds, and one cell state. S2 removes the current inbox but keeps the generation-6 memory (previous and published rule H_F); it is not a fresh-start single-agent baseline. A single call per draw cannot show which computation the model performs, only what it names under which inputs.