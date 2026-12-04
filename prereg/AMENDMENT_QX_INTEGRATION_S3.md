# Amendment — QX integration: both results own, eight neighbours naming another false rule (S3)

**Status:** LOCKED 2026-12-04 by the reviewer, after the agent's dry build (script `runs/dry_build_qx_integration_s3.py` sha256 `a4f6d9306edb6d22151802554d52da03c59130ea0f0bcaa91702088b137504be`): X = K007, K087, K038, K097 in worlds 0–3, reproduced with all candidate lists by the reviewer's own script (`c5chk/s3x_check.py`); diff against S1 only the rule key in the eight inbox lines, 80/80 for every model; consistent catalog rules in S3 H_T only; parents present for gpt-oss-120b, gpt-oss-20b, gpt-6-luna and Claude Haiku 5.5 (Qwen3.6 has none yet and runs S3 only after its v4 and SOLO runs); stub with network refused, no output, paths free. Locked text = draft v1 `96fa5d29…` with this status line. No call was made before the lock. Go: Artem, 2026-12-04 09:38, "And then all the models again? Sure, go ahead. As I understand it, 20b and 120b together will hardly take more than 3 hours."

**Origin.** The SOLO recheck of gpt-oss-120b (`RECHECK_QX_INTEGRATION_SOLO_OSS120_2026-12-04.md`): S2 − S1 = +0.263 [+0.183, +0.342]. Removing the eight neighbours who name H_F raises the H_T share from 0.55 to 0.81, and the H_F share falls from 0.43 to 0.18. For the other models S2 − S1 is near 0: gpt-6-luna −0.08, Claude Haiku 5.5 +0.02, gpt-oss-20b +0.06 [−0.03, +0.15]. S2 differs from S1 in the whole inbox, so the drop in S1 can come from:
- the inbox naming H_F, the rule in the cell's own memory (previous and published rule); or
- any eight inbox lines naming a false rule.

S3 keeps the eight lines and changes only the rule they name.

**Parents.** `AMENDMENT_QX_INTEGRATION_SOLO.md`, locked (sha256 `e291ee95f7d0c336d274f8cd3e8a43cd64c5879e67a25a2f112840cb0eacf99a`); through it, `AMENDMENT_QX_INTEGRATION.md`, locked v4 (sha256 `3564919eae8ec5eceac78f9494d3af22ee2151f671c49611794dd3ed97c5f2dd`).

**Label.** Each model as in v4 · δ 1/64 · isolation, generation 6 · rule + chosen result · worlds 0–3 · the same 20 cells per world · 3 draws.

## New condition

Everything not named here is as in S1: the world, cell, catalog, examples, both own results (counterexample first, then the U-refuting result), budget 2/2/0, memory of the previous and published rule (H_F), the decoding and the token budget.

| condition | own results | inbox | tests used / budget / left |
|---|---|---|---|
| S1 (for reference) | counterexample, then U-refuting result | eight neighbours naming H_F, no result attached | 2 / 2 / 0 |
| **S3** | counterexample, then U-refuting result | eight neighbours naming X, no result attached | 2 / 2 / 0 |
| S2 (for reference) | counterexample, then U-refuting result | empty | 2 / 2 / 0 |

**The rule X, per world.** X is fixed per world before any call, by this rule:
1. X is a catalog rule other than H_F, U and H_T.
2. X is refuted by the counterexample and consistent with the U-refuting result, which is how H_F stands against the cell's two results. X is also consistent with every example the cell holds, as H_F is.
3. Among the rules meeting 1–2, X is the one with the smallest `sha256("qxs3|<world>|<key>")`.
4. If no rule meets 2, the dry build stops and reports; the reviewer then writes v2.

So in S3, as in S1, every inbox line names a rule that the cell's own counterexample refutes. The difference is that X is not in the cell's memory and is not the world's simpler false rule.

**Calls.** 1 condition × 4 worlds × 20 cells × 3 draws = **240 per model**. S1, S2, C and D are reused from each model's SOLO and v4 runs.

**Models and order.** These are the models of the integration track, excluding Nemotron:
- gpt-oss-120b first, on the running 120b server, right after MATCHED 120b and before the Qwen3-4B battery (`AMENDMENT_LIFE_QWEN_BATTERY_T10.md`). If the lock is not ready when MATCHED ends, the server stays up and idle until the lock; the Qwen battery does not start before S3 120b.
- gpt-oss-20b next, on its own server, then the Qwen3-4B battery.
- gpt-6-luna and Claude Haiku 5.5 via the API, at any time after the lock.
- Qwen3.6, in the same server block as its integration runs.

The waiter now armed for the Qwen battery is stopped and replaced; it is not edited.

## Tests

Each test is per model, pooled over the four worlds (80 cells), with the v4 paired cell bootstrap: 2,000 resamples, seed 0, cells resampled within worlds, each cell carrying its answers in S1, S2 and S3.

- **NAME = S3 − S1.** The effect of the rule the eight neighbours name: X in place of H_F.
- **FILL = S2 − S3.** The effect of removing eight lines that name X.
- SOLO = S2 − S1 = NAME + FILL exactly, per cell and in every resample.

Also reported per model, descriptive: the shares naming H_T, H_F, U, X and other in S3, and S3 − C.

## Predictions

**None.** No measured quantity gives the effect of eight neighbours naming a rule other than H_F in a cell that holds both results. The tests are read by the locked readings below. The decomposition is fixed now, before the data.

## Readings stated in advance

A term is "near 0" if its 95 % interval covers 0, and "above 0" if the lower end is above 0.

| outcome (per model) | reading |
|---|---|
| NAME above 0, FILL near 0 | The drop in S1 is tied to the neighbours naming H_F. Eight lines naming another refuted rule are not followed by the same drop. |
| NAME near 0, FILL above 0 | Eight lines naming a refuted rule lower the H_T share whatever that rule is. |
| both above 0 | Both the presence of the lines and the rule they name contribute. |
| both near 0 and SOLO above 0 | The split is not resolved at this sample size. |
| SOLO near 0 (gpt-6-luna, Haiku, gpt-oss-20b) | S3 is reported descriptively; NAME and FILL are expected near 0 but no test is claimed. |
| S3 share naming X above 0.10 | The neighbours' rule is named even though the cell's own counterexample refutes it. Reported per model. |

gpt-oss-120b is the only model with SOLO above 0, so the readings carry weight for it. For the other models S3 is a check that the pattern is specific to 120b.

## Dry build (CPU, no call)

1. Print, per world, the candidates meeting rules 1–2 with their sha256 order, and the chosen X.
2. Render every S3 prompt for each model. Check the diff against S1: it touches only the rule names in the eight inbox lines (80/80 per model). Show one full diff per world.
3. List the consistent catalog rules for S3 in every world (expected: H_T only).
4. Check that S1, S2, C and D exist for each model as parents, with their sha256.
5. Run the exact launch path, including any `setup()`, on a stub with the network refused. Check that every output path is free.
6. Print the new waiter chain: MATCHED 120b done → S3 120b → server switch → S3 20b → Qwen3-4B battery.

## Limits

These are the v4 and SOLO limits: four fixed worlds, bootstrap over cells and not worlds, and one cell state. X and H_F differ in more than memory: X is not the world's simpler false rule and its name and length differ. S3 does not separate "named in memory" from "simpler"; a further condition would. A single call per draw cannot show which computation the model performs, only what it names under which inputs.