# Amendment — Qwen3-4B-Thinking response battery at temperature 1.0 (full battery)

**Status:** draft v2 (2026-12-04). v1 `e69e338a…` was filled with the dry build's numbers. The dry build ran on CPU with no call: 2,960 of 2,960 prompts matched, the request bodies differ only in `temperature`, the stub was refused by the network, and no output was written. Written by the reviewer for Artem.
- It is locked after the agent's dry build and the reviewer's review.
- No call is made before the lock and Artem's go.
- It runs locally on the GPU, on the Qwen3-4B server, after the gpt-oss-120b QX jobs.

**Origin.**
- The paper (Sections 2, 6.1, 8) calls Qwen3-4B-Thinking "stubborn". That label is provisional until the battery is repeated at temperature 1.0.
- `PLAN_DISTILL_LIFE_2026-11-30.md` (draft) needs the student's full battery as its step 0.

**Relation to `AMENDMENT_QWEN_TEMPERATURE.md` (v2, never run).**
- That amendment tests three narrow things at T 0.6 against 1.0: the signal prior (QT1), signal copying (QT2) and adoption on 400 prompts (QT3). It is not a full battery: it has no abandonment and not the full (k, m) grid.
- This amendment measures the whole battery, so the class can be decided by the locked rule.
- It runs regardless of the QT outcomes. QT1–QT2 are not changed and may run in the same server block.
- The QT decision rule ("a full Qwen rerun at T = 1.0") then concerns only the population runs. The battery part of it is done here.

**Label.** Qwen3-4B-Thinking-2507 · Life battery, world 1 · the 20 class-A cells of the stored battery · all battery conditions:
- lattice form, n = 8, k lines naming P_e and m naming the prefix;
- complete-graph form, n = 88, share of P_e lines;
- both directions: memory E (adoption) and memory P_e (abandonment).

Nothing passes between agents: each call is one cell with a constructed inbox.

## Design

- **Prompts.** Exactly the stored Qwen battery: the same condition list, cells, draws, prompt bytes and response schema (2,960 calls per arm). The dry build re-renders every prompt from the stored records and requires 2,960 of 2,960 prompt sha256 matches.
- **Model and engine.** The same revision, SGLang image, launch spec and chat template as the stored Qwen battery.
- **Arms.**
  - **T10:** temperature 1.0.
  - **T06:** temperature 0.6. This is a fresh control, run in the same block with no cache reuse.
  - Everything else is identical in both arms: top_p 0.95, top_k 20, min_p 0, max_tokens 32,768.
  - Only the temperature differs. top_p and top_k are not changed to the gpt-oss values, so that one thing changes at a time.
- **Order.** Arms are interleaved per prompt. The first arm is chosen by `sha256("qbat10|<prompt_sha256>")`: an even first byte means T06 first.
- **Concurrency.** 16 requests at a time. Every request body is a pure function of (cell, condition, draw, arm).
- **Reasoning.** It is stored for every call.
- **Calls.** 2 × 2,960 = 5,920.
- **Output.** A new directory, `runs/qwen_battery_t10/`, one subfolder per arm. It must not exist at launch. The stored battery directory `runs/contagion/local_qwen` is read only.

## Measures

These are the paper's measures (Table 6, Appendix F.9), computed by the same code:
- the lattice mean of a;
- S88 = α(0.60) − α(0.40) at n = 88;
- M88, the mean α over shares 0.10–0.30;
- R88 = β at share 0.30;
- E8 = a(1, 0) − a(1, 7) at n = 8;
- the logistic fits of a, α and β.

Intervals use the paper's bootstrap over the 20 cells.

## Predictions stated in advance, derived before the lock

**Reference model.** This is the same one-token reference as QT1 in `AMENDMENT_QWEN_TEMPERATURE.md`. If a choice were one sampled token with a fixed logit gap, its log-odds would scale as 1/T. Each stored T06 per-condition rate p (clipped to [0.5/n, 1 − 0.5/n], where n is that condition's number of calls) is mapped to σ(0.6 · logit p). This gives a reference T10 rate for every condition, and from those rates the reference S88, M88, R88, E8 and the reference class. A thinking model reaches its answer through a long chain, so the reference is a point of comparison, not a fitted prediction.

**The dry build computes and prints**, before the lock, from the stored T06 battery (the original run and, where present, its reproduction runs, pooled as in Section 6.1):
- the reference values of S88, M88, R88 and E8;
- the reference class.

These numbers are copied into this amendment as v2 before the lock.

**Dry build values (v2).**
- Conditions: 58, which is 29 layouts × adopt/abandon, over 20 cells. Eight conditions have n = 120 (six draws per cell): `n88-k4-m84`, `n88-k9-m79`, `n88-k18-m70` and `n88-k26-m62`, both directions. The other 50 have n = 40.
- T06 rates pool the original battery with both reproducibility arms where they have rows, as in Section 6.1.
- Reference values at T10: S88 0.1321, M88 0.0706, R88 0.6531, E8 0.1769.
- Reference class: **graded**. S88 lies inside both gpt-oss-20b intervals ([−0.069, 0.434] and [0.016, 0.531]) and outside gpt-6-luna's ([0.714, 1.000]). Stubborn fails, because the reference α is above 0.10 at shares 0.10, 0.50, 0.60 and 0.75 (maximum 0.211).
- The class rule, verbatim, from `AMENDMENT_LIFE_HAIKU55.md` (sha256 `7e7611c69b23f00de01d567b5cf1e9caaa5693c80e12ed79c126c8b5062e4e78`): "Threshold if S88 lies inside Luna's battery interval and outside gpt-oss-20b's; graded if inside gpt-oss-20b's (either run) and outside Luna's; stubborn if a ≤ 0.10 at every `all` share below 1 (Qwen's definition); otherwise unclassified. Intervals: cell-bootstrap 95 % as for O3." The intervals for the T10 class are the same 95 % cell bootstrap as in that rule; the 99 % intervals below are for QB2 and QB3 only.
- Power at the reference values (fresh arms, actual n, 4,000 simulations): QB2 0.91; QB3 0.18. **QB3 is underpowered.** It is kept and reported, and its failure would not be evidence against the reference.

**Tests** (T10 against the fresh T06 arm, paired over the 20 cells, 99 % cell bootstrap, 2,000 resamples, seed 0):
- **QB1 (primary): the class at T10**, by the paper's locked class rule (Appendix C, A1–A4 and HL1):
  - the rule is applied verbatim as locked for Claude Haiku 5.5;
  - the dry build quotes that rule text and its source file sha256 into v2, so nothing is reworded.

  **Prediction: graded** (the reference class).
- **QB2: M88 rises** (T10 − T06 > 0, lower end of the interval above 0). The derivation: M88 at T06 is 0.017, and at rates below 0.5 the reference moves toward 0.5. **Prediction: holds.**
- **QB3: R88 falls** (T10 − T06 < 0, upper end of the interval below 0). The derivation: R88 at T06 is 0.76, and at rates above 0.5 the reference moves toward 0.5. **Prediction: holds.**
- **S88, E8, the lattice mean and the fitted curves** are descriptive, with their intervals. The reference gives no sign for S88, which is a difference of two small rates.

**Power.** The dry build simulates QB2 and QB3 at the reference values with the actual n per condition and reports their power. If either power is below 0.5, the test is kept but marked underpowered in v2. It is not dropped.

## Readings stated in advance

| outcome | reading |
|---|---|
| QB1 class at T10 is stubborn | The stubborn label does not come from T 0.6 alone. The paper reports the class for both temperatures. |
| QB1 class at T10 is graded or threshold | The stubborn label depends on the sampling temperature. The paper states that the Qwen class is temperature-dependent, and every Qwen result keeps its T 0.6 label. |
| QB2 and QB3 hold, values near the reference | Consistent with a plain sampling effect on the choice. |
| QB2 or QB3 holds, values far beyond the reference | Temperature changes the reasoning that leads to the choice, not only its sampling. |
| QB2 and QB3 fail | Raising the temperature does not move Qwen's adoption or abandonment in this battery. |

**T06 reproduction (descriptive).**
- The fresh T06 arm is compared with the stored battery by the paper's reproducibility rule (Section 6.1: 99 % cell bootstrap per measure, Bonferroni over five).
- Section 6.1 found that E8 did not reproduce, so a T06 departure on E8 is expected and does not stop the run.

## Use in the distillation plan (step 0)

- The T10 and T06 batteries are the student's baseline response functions at both temperatures.
- The plan fixes the student's sampling temperature for training and for its distilled battery before step 1, in its own amendment. This amendment fixes nothing about distillation.

## Gates

- **Format.** If unparsed or truncated answers exceed 2 % in either arm of any condition block, the run stops and reports. The retry rule is that of the stored battery.
- **Prompt identity.** All 2,960 prompts match the stored prompt sha256. The two arms' request bodies differ only in `temperature`.
- **Dry build** (CPU, no call):
  1. re-render and match all prompts;
  2. print the condition list with its n per condition;
  3. compute the reference values and class, and the power;
  4. run the exact launch path, including any `setup()`, on one stub cell per arm with the network refused;
  5. check that every output path is free.

## Limits

- One model, one world, the battery's 20 class-A cells.
- Only the temperature changes: top_p 0.95 and top_k 20 stay, so Qwen at T10 still does not decode as the gpt-oss models do.
- A battery class is a statement about single calls with constructed inboxes. A population at T 1.0 is a separate run (QT decision rule).

## Calls

5,920 calls, run locally. The agent reports the wall time from the first hour's rate.