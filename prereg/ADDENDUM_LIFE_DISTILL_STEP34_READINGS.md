# Addendum — distillation steps 3 and 4: wording, arm contrasts, gap readings and the B transfer check

**Status:** LOCKED 2026-12-08 by the reviewer. Locked text = draft v1 (`f86ba13d…`) with this status line, section G approved and G′ removed. It is written before any training or any trained-student call. It adds to `AMENDMENT_LIFE_DISTILL_TRAIN.md` (locked `84954536…`) and `AMENDMENT_LIFE_DISTILL_BATTERY.md` (locked `d37089e5…`). Their text is unchanged. Where this addendum names a reading, it is the reading of record, and the locked words are reported beside it. It comes from an external review judged on the merits. Section G adds model calls; it was approved before the lock.

## A. Wording of the training objective (step 3)

- **The objective** is an importance-weighted sequence NLL on the student's own completions. It trains the reasoning text inside each answer as well as the action. The phrase "in expectation this is forward KL to the teacher" describes only the action marginal, and only on covered actions. It is not a claim about the whole objective.
- **The per-state total weight.** With c_s the teacher's covered mass in state s, the weights of its examples satisfy Σ w_i / n_s = c_s, as stated. The arm averages over examples, so the state's total coefficient is n_s · c_s. A state with more parsed answers carries proportionally more. n_s is reported per state, and its distribution is reported per arm at training time.

## B. Which states feed MARG and the R draws (step 3)

- p̄_T, the pooled teacher distribution behind the MARG+R weights and the MARG+R signal draws, is built from the training states only, A_train ∪ B_train: the held-back 5 % of each set is excluded.
- W-SFT+R's per-state targets are built only for the states that are trained on, as the locked text already does.
- The A + B dry build checks both points before those arms train.

## C. Gap readings (step 4)

- **Measure of record.** For every rule measure and for the nonzero-signal shares: Δgap = |trained − teacher| − |base − teacher|, recomputed in each paired resample. For the grid, the same cells are drawn for all three batteries; for the initiation set, the same states. The interval is 99 %, from 2,000 resamples, seed 0.
- **Words:**
  - **gap closed:** the upper bound is below 0;
  - **gap widened:** the lower bound is above 0;
  - **no resolved change in the gap:** the interval contains 0.
- **The locked words**, renamed for precision and reported beside it:
  - "moved toward the teacher" → **moved in the teacher's direction**. It can overshoot: with base 0.10, teacher 0.20 and trained 0.40, the student moved in the teacher's direction while the gap widened.
  - "did not move" → **no resolved change**.
  - "already at the teacher" → **no resolved baseline gap**.
  - A trained − teacher interval that contains 0 → **no resolved residual gap**.

## D. Direct contrasts between arms (step 4)

- W-SFT+R / A + B − W-SFT+R / A, and W-SFT+R / A + B − MARG+R / A + B, for every measure.
- Each is a paired difference on the same cells (grid) or states (initiation set) in each resample: 99 %, 2,000 resamples, seed 0.
- They need no extra call, and they are the readings for "does B add?" and "does state dependence add?".

## E. Initiation set (step 4)

- **Primary set.** The 48 of the 50 initiation states whose inbox shows no nonzero signal. The two others (`all/r1|3|79`, `all/r1|3|98`, each with a line carrying 4) are reported separately and in the all-50 summary.
- **Two shares:**
  - nonzero-signal answers among all parsed answers: how often a turn introduces a signal;
  - nonzero-signal answers among publishing answers.
- **The measure named "agreement" is renamed signal-value mention.** The pattern matches any mention of the value near "signal", including a negation such as "do not send signal 7". When a source has no nonzero-signal answer, it is reported as undefined, not as 0 or 1. The base student had none on these states in the dry build.

## F. Grid, descriptive (step 4)

Among nonzero-signal answers on the grid, the share whose value appears on at least one inbox line of that prompt. This is reported for the trained student, the base and the teacher.

## G. Transfer to the teacher's states (extra calls)

- **Why.** Step 3 says the arms' effect on the A-against-B state-shift contrast is measured in step 4. The grid and the A initiation set do not measure it on B.
- **What.** After the B blocks, each stage-1 adapter is served merged, as in step 4, on the 50 held-back B states (lowest `sha256("dtr-val|<state_key>")` within B). There are 8 calls per state, 400 per adapter and 1,200 for the three adapters. The order is `sha256("dtb-B|<arm>|<state_key>|<i>")`.
  - The A-only adapter is evaluated here too: B is out of its training data for every arm.
- **References on the same states.** The teacher's 32 step-1c calls and the base student's 8 step-2b answers.
- **Measures.**
  - By topology × class: the P_e, prefix and publish rates, and Δgap for each.
  - The nonzero-signal shares and signal-value mention.
  - The contrasts of section D.
  - 99 % bootstrap over states.
- **When.** After both A + B arms have trained, in one server session per adapter. It goes before stage 2. Its runner and waiter are built and dry-built (CPU) before they run, with a stub and pinned to this addendum.


## Limits

This addendum changes how results are read and adds checks. It changes no training target, no weight, no sampling and no locked call.