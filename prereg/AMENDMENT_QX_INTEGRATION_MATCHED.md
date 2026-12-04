# Amendment — QX integration: C and D at the spend of S1 (C2, D2)

**Status:** LOCKED 2026-12-02 by the reviewer, after the v3 dry build (`runs/qx_integration/matched_v3_dry_build.json` `ca5307649c636dbf0a59c3da838e1be783be12f4abc79ad414402ee51ad20af0`, script `baa027b0…`): uninformative input `AAAA -> BBBB` in all four worlds (H_F, U, H_T all give BBBB; no catalog rule removed; consistent set H_T in C, C2, D, D2); C2/D2 differ from C/D only in the budget sentence, tests-used line and the added generation-5 line in all 80 cells; 0 network calls; output paths free. Locked text = draft v3 `9de1096f…` with this status line. Draft history: (v1 `4ba21f4c…`; v2 `1472a2d3…` reworded the BUDGET and PROV-C-fails readings and added the decomposition after an external review; v3 fixes two remaining sentences and the Haiku bound after a second review; conditions, tests and predictions unchanged). No call was made before the lock.

**Origin.** Michal Valko, 2026-12-02, on the S1/S2 arms: "if you can also match how many tests the agent has already spent when it sees both pieces, … the provenance comparison will be much easier to interpret". Artem, 16:19: "write the amendment".

**Parents.**
- `AMENDMENT_QX_INTEGRATION.md`, locked v4 (sha256 `3564919eae8ec5eceac78f9494d3af22ee2151f671c49611794dd3ed97c5f2dd`): conditions C and D.
- `AMENDMENT_QX_INTEGRATION_SOLO.md`, locked (sha256 `e291ee95f7d0c336d274f8cd3e8a43cd64c5879e67a25a2f112840cb0eacf99a`): conditions S1 and S2.

**Label.** Each model as in v4 · δ 1/64 · isolation, generation 6 · rule + chosen result · worlds 0–3 · the same 20 cells per world · 3 draws.

## Why

C and D have a budget of 1 test, used. S1 has a budget of 2, both used. These budgets are the executed ones: the SOLO dry build printed the C budget lines and matched them to the stored v4 prompt hashes (240/240 per model), and the locked SOLO text (`e291ee95…`, from draft v5) sets S1 and S2 at 2 / 2 / 0. An earlier SOLO draft (v2–v4) that stated a budget of 4 was withdrawn before any call. So S1 − C and S1 − D change the stated spend together with the source of a result.

C against D already compares the source of the counterexample at equal spend: INT2 is +0.088 for gpt-6-luna and +0.079 for Claude Haiku 5.5. This amendment adds C and D at S1's spend, so that every source comparison with S1 has equal spend. It also measures the combined effect of changing the stated test budget and adding an uninformative result.

## New conditions

Everything not named here is as in the parent condition: the world, cell, catalog, examples, memory (previous and published rule H_F), inbox (eight neighbours naming H_F), the decoding and the token budget.

| condition | own results | received result | budget / used / left |
|---|---|---|---|
| C (v4) | generation 6: U-refuting | counterexample, from the first-slot neighbour | 1 / 1 / 0 |
| **C2** | generation 5: uninformative; generation 6: U-refuting | counterexample, from the first-slot neighbour | 2 / 2 / 0 |
| D (v4) | generation 6: counterexample | U-refuting, from the first-slot neighbour | 1 / 1 / 0 |
| **D2** | generation 5: uninformative; generation 6: counterexample | U-refuting, from the first-slot neighbour | 2 / 2 / 0 |
| S1 (SOLO) | generation 5: counterexample; generation 6: U-refuting | none | 2 / 2 / 0 |

**The uninformative result.** One input per world, the same for every cell in that world. The dry build fixes it before any call:
- **Required:** H_F, U and H_T give the same output on it.
- **Required:** it is not an input of the cell's examples, the counterexample or the U-refuting result.
- **Preferred:** adding it removes no catalog rule that the condition's other evidence leaves consistent, so the consistent set of C2 equals that of C, and of D2 that of D.
- **Choice:** the lexicographically first input that meets all three. If no input meets the third, the build takes the one that removes the fewest catalog rules, reports which ones it removes, and stops for the reviewer.

The output shown is the true output, which all three rules share.

**Calls.** 2 conditions × 4 worlds × 20 cells × 3 draws = **480 per model**. The order is the SOLO order:
- Claude Haiku 5.5 and gpt-6-luna via the API, now;
- gpt-oss-20b right after its SOLO run, on the same server;
- gpt-oss-120b and Qwen3.6 in their server blocks.

No closed model's reasoning is stored.

## Tests

Per model, pooled over the four worlds (80 cells), with the v4 paired cell bootstrap: 2,000 resamples, seed 0, cells resampled within worlds, each cell carrying its answers in C, D, C2, D2 and S1. C, D and S1 are reused from the parent runs. The statistic is the share of answers naming H_T.

- **PROV-C (primary): S1 − C2.** The counterexample is the cell's own in S1 and received in C2, at equal spend (2 of 2). It holds if the interval's lower end is above 0. A remaining difference: C2 shows three results (two own, one received), and S1 shows two.
- **PROV-D, descriptive: S1 − D2.** The same for the U-refuting result, at equal spend.
- **BUDGET, descriptive: C2 − C and D2 − D.** The combined change of the budget lines, one more own result line, and the uninformative result itself.
- **Decomposition, descriptive.** S1 − C = (S1 − C2) + (C2 − C) holds exactly for the estimated shares. Each part is reported with its interval. The parts are experimental contrasts, not isolated causal effects.

## Predictions stated in advance, derived from measured data

**PROV-C.** The basis is INT2 (D − C) from v4. It compares the source of the counterexample at equal spend, with the source of the U-refuting result swapped as well. Its lower end is above 0 for:
- gpt-6-luna: +0.088 [+0.017, +0.163];
- Claude Haiku 5.5: +0.079 [+0.038, +0.121];
- gpt-oss-120b: +0.167 [+0.083, +0.246].

The rule: **holds** for any model whose v4 INT2 lower end is above 0, **uncertain** otherwise.
- gpt-6-luna, Claude Haiku 5.5, gpt-oss-120b: holds.
- gpt-oss-20b and Qwen3.6: from their v4 runs, which finish before their runs here.

**Risk.** Haiku's S1 is 0.950 and its C is 0.883, so its PROV-C is bounded by about +0.07 unless C2 falls below C.

**PROV-D and BUDGET** have no prediction: no measured quantity varies the U-refuting source alone, or the budget lines alone.

## Readings

- **PROV-C holds and BUDGET is small relative to S1 − C:** the advantage of holding the counterexample oneself persists at matched spend. This supports a provenance-related explanation, although S1 and C2 also differ in the number and content of result lines.
- **BUDGET's interval excludes 0:** the answers are sensitive to the combined change in stated spend and the added uninformative result. This does not isolate either contribution. The decomposition shows how much of S1 − C goes with each contrast.
- **PROV-C does not hold:** there is no confirmatory evidence for an advantage of the own counterexample at matched spend. This is not evidence of no advantage. BUDGET and its interval show how much of the original S1 − C difference goes with the added control.

These are statements about which answers follow which prompts. They are not about what the model computes.

## Dry build (CPU, no call)

1. Fix and print the uninformative input for each world, with the three rules' outputs and the consistent-set check.
2. Render every C2 and D2 prompt.
3. Check the diffs, showing one full diff per world:
   - against C, C2 touches only the budget sentence, the tests-used line and one added own-result line (generation 5);
   - against D, D2 touches only the same three places.
4. Print the C2 and D2 budget lines verbatim.
5. List the consistent catalog rules for C, C2, D, D2 in every world.
6. Run the exact launch path, including any `setup()`, on a stub with the network refused. Check that every output path is free.

## Limits

These are the v4 and SOLO limits:
- four fixed worlds;
- the bootstrap is over cells, not worlds;
- one cell state, with the generation-6 memory kept;
- equal spend still leaves C2 with one more result line than S1.

This is one task, with rare distinguishing inputs and a small test budget per agent.