# Amendment — QX integration: the rule named by the sender of the received counterexample (CX2, CY2)

**Status:** LOCKED 2026-12-04 by the reviewer, after the agent's dry build of draft v2: Y = K068, K071, K032, K108 in worlds 0–3 (the first of the candidates in sha256 order; the same keys as the reviewer's own pre-check); Y and X checked in each of the 80 cell states (80/80 each); CX2 and CY2 differ from C2 only in the rule key of the first inbox slot (80/80 per condition, every model); consistent catalog rules H_T only in every cell; parents S1/S2 and C2/D2 present for gpt-oss-120b, gpt-oss-20b, gpt-6-luna and Claude Haiku 5.5, byte-identical to the files the reviewer rechecked (C2/D2: 5914e062…, 74668adc…, c827554e…, 686def90…), Qwen3.6 has none yet; stub on the live path reached the live-call gate with the network refused, no output, paths free. Locked text = draft v2 `5f513f57…` with this status line (v1 `80333830…` took no call). No call was made before the lock.

**Origin.** In every received-result condition of the integration line, the result comes from the first-slot neighbour, and that neighbour names H_F (`AMENDMENT_QX_INTEGRATION.md`, design table). So the received message is self-contradictory in A, C and C2: it names H_F and attaches a counterexample to H_F. In D and D2 it is consistent: it names H_F and attaches the U-refuting result, which fits H_F. The contrasts read as provenance, INT2 = D − C and PROV-C = S1 − C2, therefore mix two things:
- whether the counterexample is the cell's own or received;
- whether a received counterexample contradicts the rule its sender names.

This amendment varies only the rule the sender names.

**Parents.**
- `AMENDMENT_QX_INTEGRATION.md`, locked v4 (sha256 `3564919eae8ec5eceac78f9494d3af22ee2151f671c49611794dd3ed97c5f2dd`).
- `AMENDMENT_QX_INTEGRATION_SOLO.md`, locked (sha256 `e291ee95f7d0c336d274f8cd3e8a43cd64c5879e67a25a2f112840cb0eacf99a`): S1.
- `AMENDMENT_QX_INTEGRATION_MATCHED.md`, locked (sha256 `2d464d38f51ebbd7ed050d5aaf91a31b51093ef406fb0181a95484e7d255d9bf`): C2.
- `AMENDMENT_QX_INTEGRATION_S3.md`, locked (sha256 `94cc37f7b6eaf4c300a85495805ec6c134506be4b72e00f7b22b78c8e9bbfad7`): the rule X.

**Label.** Each model as in v4 · δ 1/64 · isolation, generation 6 · rule + chosen result · worlds 0–3 · the same 20 cells per world · 3 draws · budget 2 / 2 / 0, as C2.

## New conditions

Everything not named here is as in C2: the world, cell, catalog, examples, memory (previous and published rule H_F), the cell's own results (generation 5 uninformative `AAAA -> BBBB`, generation 6 U-refuting), the received counterexample in the first slot, the other seven neighbours naming H_F, the budget lines, the decoding and the token budget.

| condition | rule named by the first-slot sender | does the attached counterexample fit that rule? | is that rule in the cell's memory? |
|---|---|---|---|
| C2 (MATCHED) | H_F | no | yes |
| **CX2** | X, as in S3 | no | no |
| **CY2** | Y | yes | no |
| S1 (SOLO, for reference) | none: both results own | — | — |

**The rule Y, per world.** Y is fixed per world before any call, by this rule:
1. Y is a catalog rule other than H_F, U and H_T.
2. In every one of the world's 20 cells, Y fits the counterexample and every example that cell holds, and the cell's own U-refuting result refutes it. This is how U stands to the cell's results. So the message from the sender is consistent, and the cell's own evidence still refutes the rule the sender names.
3. Among the rules meeting 1–2, Y is the one with the smallest `sha256("qxsy|<world>|<key>")`.
4. If no rule meets 2 in a world, the dry build stops and reports; the reviewer then writes v2.

The reviewer's pre-check finds 1–2 such rules per world. Each is U with one added substitution, so Y and X are of similar length (H_F or U plus one or two substitutions); neither is the world's simpler false rule.

**Calls.** 2 conditions × 4 worlds × 20 cells × 3 draws = **480 per model**. C2, D2, S1 and S2 are reused.

**Models and order.** gpt-6-luna and Claude Haiku 5.5 through the API, right after the lock. gpt-oss-20b and gpt-oss-120b on the GPU after the running Qwen3-4B battery (`AMENDMENT_LIFE_QWEN_BATTERY_T10.md`), each in its own server block. Qwen3.6 in the same block as its integration runs.

## Tests

Per model, pooled over the four worlds (80 cells), with the v4 paired cell bootstrap: 2,000 resamples, seed 0, cells resampled within worlds, each cell carrying its answers in S1, C2, CX2 and CY2.

- **PROV-Y (primary) = S1 − CY2.** Own counterexample against a received one whose sender names a rule the counterexample fits, at equal spend. It holds if the interval's lower end is above 0.
- **CONS = CY2 − CX2, descriptive.** A sender naming Y (consistent with the attached counterexample) against one naming X (contradicted by it); neither rule is in the cell's memory. It is the contrast of this substitution, X → Y, which also changes the rule's content and which of the cell's results refutes it, so it is not a general effect of consistent messages.
- **MEM = CX2 − C2, descriptive.** A self-contradictory sender naming X against one naming H_F, the rule in the cell's memory. It is the contrast of this substitution, H_F → X; H_F and X differ in more than being in memory (X is longer), so it is not a pure memory effect.
- **Exact decomposition.** PROV-C = S1 − C2 = PROV-Y + CONS + MEM, per cell and in every resample. The intervals of the parts are not added.

Also reported per model, descriptive: the shares naming H_T, H_F, U, X, Y and other in CX2 and CY2.

## Predictions stated in advance, derived from measured data

**PROV-Y.** The measured analogue is D2: the received piece comes from a sender whose rule it fits, at equal spend. PROV-D = S1 − D2 (MATCHED rechecks):
- gpt-6-luna: +0.254 [+0.188, +0.321];
- gpt-oss-20b: +0.188 [+0.104, +0.271];
- gpt-oss-120b: +0.050 [−0.038, +0.142];
- Claude Haiku 5.5: +0.013 [−0.025, +0.050].

The rule: **holds** for a model whose PROV-D lower end is above 0, **uncertain** otherwise.
- gpt-6-luna: holds.
- gpt-oss-20b: holds.
- gpt-oss-120b: uncertain.
- Claude Haiku 5.5: uncertain (and near its ceiling: S1 0.95, C2 0.91, so PROV-Y cannot exceed about +0.05 unless CY2 falls below C2).

**CONS and MEM** have no prediction: no measured quantity varies the sender's rule alone. The S3 contrast NAME (all eight inbox lines naming X in place of H_F, no result attached) is the nearest measurement, but here only one line changes and it carries a result.

## Readings stated in advance

| outcome (per model) | reading |
|---|---|
| PROV-Y holds | With a consistent sender and equal spend, an own counterexample is still followed by more H_T than a received one. The gap is not explained by the sender's contradiction alone. S1 and CY2 still differ in the number of result lines and in the inbox. |
| PROV-Y not resolved, CONS above 0 | No confirmatory evidence for an own-counterexample advantage with a consistent sender; the substitution X → Y in the sender's rule is followed by more H_T. This is compatible with the PROV-C gap going with the sender's contradiction, and does not show that the source has no effect. |
| PROV-Y not resolved, CONS not resolved, MEM above 0 | No confirmatory evidence for either; the substitution H_F → X in the sender's rule is followed by more H_T. Compatible with the PROV-C gap going with the sender naming the rule in the cell's memory. |
| all three not resolved | The decomposition is not resolved at this sample size. |
| CONS below 0 | A consistent sender is followed by fewer H_T answers than a self-contradictory one: the cell names the sender's (wrong) rule more when the example fits it. Reported with the share naming Y. |
| share naming Y in CY2 above 0.10 | The sender's rule is named even though the cell's own U-refuting result refutes it. |

A term is "above 0" if its 95 % interval's lower end is above 0, "below 0" if the upper end is below 0, and "not resolved" if the interval covers 0; "not resolved" is not evidence of no effect. These say which answers follow which prompts, not what the model computes.

## Dry build (CPU, no call)

1. Print, per world, the candidates for Y meeting rules 1–2 with their sha256 order, and the chosen Y. Print X from the S3 amendment. Check, for each of the 80 cell states, that Y fits the counterexample and the cell's examples and is refuted by the cell's U-refuting result, and that X is refuted by the counterexample and fits the U-refuting result and the cell's examples; print 80/80 for each.
2. Render every CX2 and CY2 prompt for each model. Check the diff against C2: it touches only the rule key named by the first-slot sender (80/80 per model per condition). Show one full diff per world.
3. List the consistent catalog rules for CX2 and CY2 in every world (expected: H_T only).
4. Check that S1, S2, C2 and D2 exist for each model as parents, with their sha256.
5. Run the exact launch path, including any `setup()` and any import that patches the network, on a stub with the network refused; the stub must reach the live-call path's gate as in `run_qwen_battery_t10_v2.py`. Check that every output path is free.

## Limits

These are the v4 limits: four fixed worlds, bootstrap over cells and not worlds, one cell state, seven other neighbours naming H_F. Y and U both fit the counterexample; Y is used so that the sender's rule is neither of the two rules the world was built around. X and Y differ in which of the cell's results refutes them as well as in consistency with the attached counterexample. A single call per draw cannot show which computation the model performs, only what it names under which inputs.