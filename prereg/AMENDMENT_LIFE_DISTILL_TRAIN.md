# Amendment — distillation step 3: training the student on A and on A + B

**Status:** LOCKED 2026-12-08 by the reviewer. Locked text = draft v4 (`e81b3f4d…`) with this status line. Drafts: v1 `2a7ce88a…`; v2 `91b52278…` (R adopted; the A-only arm first); v3 `0d6727da…` (points from an external review, judged on the merits); v4 (the reviewer's reading of the v3 code: the loss stated exactly, R in place, robust loss checks, held-back states for step 4). The agent's v4 dry build (CPU, no call; report sha256 `f0f8221e388b88419722ebf84e5ab4eb90db3b97c97ebb8189e76f5fbd454353`) found:
- the weighted loss checked on a small model with gradient accumulation: the gradient of one optimizer step equals (1 / 64) Σ w_i ∇NLL_i / L̄ to within 1.2 × 10⁻⁷;
- every R edit changes only the signal integer;
- the (rule, publish) weight gate and every signal-draw distribution matched on every state;
- on a partial step-2 snapshot (1,941 rows): n_A = 1,752, S = 55, L̄ ≈ 6,471, maximum length 22,304;
- on that snapshot, R relabelled 174 answers; after R, 172 publishing answers carry a nonzero signal, and the reasoning names that value in 73 of them.
n_A, S, L̄ and the maximum length are recomputed by the stated formulas on all step-2 rows when training starts. Nothing has been trained. Training starts after step 2 (`AMENDMENT_LIFE_DISTILL_STUDENT_POP.md`, locked `36cc3260…`) has finished; the order with the B blocks (`AMENDMENT_LIFE_DISTILL_STATES_TEACHER_POP.md`, locked `0aa1ebff…`) is given under Order. The evaluation is `AMENDMENT_LIFE_DISTILL_BATTERY.md`.

**Plan.** `PLAN_DISTILL_LIFE_2026-11-30.md`, draft v2, step 3. Student Qwen3-4B-Thinking-2507, teacher gpt-oss-20b, action a = (rule, publish, signal).

**Question of this step.** Which training states does the student need to take on the teacher's response?
- **A** is the student's own population states.
- **A + B** adds the teacher's population states.

The comparison is the state-shift measurement of the plan's offline-RL angle. A second question is whether a state-independent control (MARG) moves the student as much. If it does, the change is "acts like gpt-oss-20b on average", not "responds to states like gpt-oss-20b".

**What the earlier steps fix.**
- On A, the teacher's rule and publish targets are close to the student's current answers. The P_e rate differs by 1.3 points (`RECHECK_LIFE_DISTILL_LABELS_POP_2026-12-07.md`).
- The teacher's nonzero signal on A (about 11 % of its publishing calls) is the one action component with a gap. It is mostly unpaired with P_e (`RECHECK_LIFE_DISTILL_LABELS_POP_SIGNAL_2026-12-07.md`).
- The student already writes an established convention's value when it names P_e and publishes. No difference from the teacher was resolved (`RECHECK_LIFE_QWEN_SIGNAL_PROBE_2026-12-08.md`). Following needs no training; initiation does.
- The rule response in class A is the other part of the model contrast. It lives in inboxes with many P_e lines, which B covers.

**Label.** Qwen3-4B-Thinking-2507 (student) trained toward gpt-oss-20b (teacher) action distributions · Life, world 1 · lattice and `all` · rule name and signal passed between agents, as in the record runs · states A (1,000, step 1b) and B (1,000, step 1c) · student answers at temperature 0.6, top_p 0.95, top_k 20.

## Data

- **Per state s:**
  - the teacher's 32 labelled calls → p̂_T(a | s);
  - the student's 8 answers with reasoning → q̂(a | s), over the n_s answers of s that parse (n_s ≤ 8). A state with n_s = 0 is not trained on and is counted.
  - A uses steps 1b and 2; B uses steps 1c and 2b.
- **Action a** = (rule key, publish, signal), parsed from the raw answer as in the rechecks.
  - Silence carries no signal.
  - Unparsed and truncated answers carry no action and are not trained on.
- **Grid states are never used.** They are the step-4 evaluation set.
- **Held-out runs are never used** (the B amendment's split).
- **Validation.** No checkpoint is selected on any evaluation. Each arm trains for a fixed number of steps and its last checkpoint is the arm's student. Training loss and the weighted log-likelihood of the teacher's actions on a held-back 5 % of the training states are logged and reported, never used to choose. The 5 % are the lowest `sha256("dtr-val|<state_key>")` within each set. The 50 held-back A states are also step 4's initiation states: no arm trains on them.

## Arms (stage 1)

The arms fall under two groups: stage 1 runs first; stage 2 (below) runs after the stage-1 battery, under its own go. All stage-1 arms start from the same base checkpoint, with the same LoRA configuration and the same update budget, and all three use component R (below). Their labels are W-SFT+R / A, W-SFT+R / A + B and MARG+R / A + B.

1. **W-SFT+R / A.** Importance-weighted SFT on the student's own answers in A.
   - An answer with action a in state s gets w = p̂_T(a | s) / q̂(a | s). With R, a is (rule, publish); see below.
   - Since q̂ ≥ 1/n_s for every observed action, w ≤ n_s ≤ 8 without clipping.
   - Answers whose action has p̂_T = 0 get w = 0.
   - In expectation this is forward KL to the teacher on the actions the student produced; the remaining teacher mass is the coverage gap, reported per state.
2. **W-SFT+R / A + B.** The same objective on A and B together.
3. **MARG+R / A + B.** The control. The same objective, but the weight uses the teacher's state-independent marginal: w = p̄_T(a) / q̂(a | s). Here p̄_T is the teacher's action distribution pooled over all A and B states, equal weight per state.

**State weighting.** No state is up- or down-weighted by where it came from: the sampling weights of steps 1b and 1c are not used in training. The aim is to cover the response in the strata where the contrast lies, and population weights would shrink exactly those. The weights are kept for the reweighted summaries.

Within that, a state's total weight is its covered teacher mass: the sum of w / n_s over its answers equals the teacher's probability of the actions the student produced there (at most 1). States with a larger coverage gap therefore carry less weight. This is a property of the method and is kept: renormalising would move the uncovered mass onto the covered actions and change the target. The covered mass per state is reported.

**The signal.** W-SFT can only reweight answers the student produced. On A, the student published a nonzero signal in 1 of 239 publishing answers (step 2, at the pause). So W-SFT can barely teach initiation there: almost all of the teacher's nonzero-signal mass on A is in the coverage gap. Every stage-1 arm therefore uses component R:

- **Signal relabel (component R).** For a student answer that publishes, the signal integer in its final JSON is replaced in place (only that integer changes; every other byte of the answer is kept) by one drawn from the teacher's signal distribution in that state, conditional on the same rule category (P_e, the prefix, other) and on publishing.
  - If the teacher has no publishing call in that rule category in that state, the draw uses the teacher's publishing calls of that state over all rules. If the teacher never publishes in that state, the student's signal is kept. Both cases are counted and reported.
  - The reasoning is kept as the student wrote it.
  - This edits the answer only, at the one field where the support is missing.
  - The cost is a possible mismatch between a reasoning that argued for 0 and an answer that carries another value. The dry build reports how often the student's reasoning mentions the signal value it then wrote.
  - The draw uses `sha256("dtr-sig|<state_key>|<i>")` as its random source.
  - With R, the W-SFT weight is computed on (rule, publish) only: w = p̂_T(rule, publish | s) / q̂(rule, publish | s). The signal's target is then carried by the draw, so the weighted data still match p̂_T on (rule, publish), and on the signal given (rule, publish).
  - In MARG+R the weight is p̄_T(rule, publish) / q̂(rule, publish | s), and the draw uses the pooled marginal p̄_T(signal | rule category, publish), with the same conditioning as W-SFT+R.
  - Arms with R are labelled "+R".

Without R, W-SFT cannot be expected to change the signal on A. That would be a property of the method, not a result. With R, it can.

**Loss.** The loss is the weighted sequence log-likelihood of the completion (the student's `<think>` reasoning and its answer). Example i contributes w_i × NLL_i / L̄, where NLL_i is the sum of its completion-token losses and L̄ is the mean completion length of the arm's training examples, a constant fixed when the dataset is built. An optimizer step averages this over its 64 examples. Weights are never renormalised within a micro-batch or a step. The dry build checks on a small model on the CPU that the gradient of one step equals (1 / 64) Σ w_i ∇NLL_i / L̄, with gradient accumulation as configured.

**Update budget.** Every stage-1 arm runs the same number of optimizer steps S, with the same effective batch of 64 sequences. S is fixed from A, because the A-only arm trains before B's student answers exist: S = ⌈2 × n_A / 64⌉, where n_A is the number of A training examples with nonzero weight after the 5 % are held back. Two passes over A equal, to within B's zero-weight share, one pass over A + B, which has twice the states. The A + B arms then run the same S, and the dry build of their data reports how many passes over A + B that is.

## Order

1. Step 2 finishes.
2. W-SFT+R / A trains (A data only), then its battery runs under the step-4 amendment.
3. The B blocks run (teacher, then student), as locked.
4. W-SFT+R / A + B and MARG+R / A + B train, then their batteries run.

Everything in this amendment is fixed before step 2 finishes. Nothing for the A + B arms is changed after W-SFT+R / A's battery is seen, except an execution fix that changes no method.

## Training setup (fixed in the dry build, written into the lock)

- **Framework.** TRL with PEFT on the box's GPU. W-SFT and MARG are SFT with per-example weights, using the loss on completion tokens only: the student's `<think>` reasoning and its answer.
- **Starting values** (to be confirmed by the dry build on the hardware):
  - LoRA rank 16, alpha 32, dropout 0, on all attention and MLP projections;
  - learning rate 1e-4, cosine schedule with 3 % warm-up;
  - bf16;
  - effective batch 64 sequences;
  - maximum sequence length = the largest prompt + completion in the data, rounded up. No sequence is cut. A sequence that does not fit is reported and the lock decides.
- **One training seed per arm.** Run-to-run variation of the training is not measured in stage 1.
- **The base checkpoint and its revision** are the stored T06 launch's (`768f209d…`). Each arm's adapter is saved with its sha256; step 4 serves it merged into the base weights.

## Stage 2 (named now, run later under its own go)

- **PG-R / A and PG-R / A + B** (+R). RLOO with reward log p̃_T(a | s) − log q̂(a | s) on fresh student samples. p̃_T is p̂_T with add-½ smoothing over the actions observed for s by either model.
- **SFT-T / A + B.** SFT on the teacher's own calls, with its reasoning rewritten into the student's format. This is the off-policy baseline.
- **OPD-R.** One refresh. Distilled populations are run with the best-documented stage-1 student, and their states are labelled and trained on. The mixed roll-in (a share β of gpt-oss-20b cells) is the variant if the refresh alone stays on the student's states.

## Measures of this step (descriptive)

- Per arm:
  - training loss;
  - the weighted log-likelihood of teacher actions on the held-back states;
  - the coverage gap on the training data, by set, block and action component;
  - for +R, the share of relabelled answers and their values, and how often the reasoning names the original and the new value as a signal (the step-4 agreement pattern).
- After training, the run stops without an adapter if any logged loss is not finite. A last-tenth mean loss above the first-tenth mean is reported, not gated.
- The state-shift table from the B amendment (teacher − student on A beside B) is the baseline these arms try to close. The arms' effect on it is measured in step 4, not here.

## Gates

- **Data.** Every training example's prompt sha256 equals its state's. No grid prompt and no held-out-run state is in any arm's data.
- **Weights**, checked on every state before training:
  - on (rule, publish), the weighted distribution of each arm's data equals its target on the covered actions, to rounding (p̂_T for W-SFT+R, p̄_T for MARG+R);
  - for the signal, the distribution each R draw is made from equals the target's conditional distribution (p̂_T or p̄_T of the signal given rule category and publish, or the stated fallback). The empirical signal shares of 8 draws are reported, not gated.
- **Smoke.** Ten optimizer steps of each arm on the GPU, with every loss finite and the mean loss of steps 6–10 below the mean of steps 1–5. The adapter loads in the serving engine. The smoke prints tokens per second and the projected duration of the arm.
- **Dry build** (CPU except the smoke):
  1. Build the W-SFT+R / A dataset, and the code that builds the A + B datasets once B exists (run on the step-2 and step-1b data only, with B absent).
  2. Print, per set and block: the number of examples, the token-length distribution and the weight distribution.
  3. Print the coverage gap per action component, and the R statistics.
  4. Fix S and the maximum length. The maximum length is re-checked on B before the A + B arms. A B sequence longer than the fixed maximum is reported and the lock decides; it is not cut.
  5. Check that output paths are free.

## Limits

- One world. One training seed per arm.
- LoRA, not full fine-tuning.
- Action-level targets: the student's reasoning is trained only through the weights on its own answers (and, under R, next to an edited answer field).
- Stage-1 arms differ in data and in the weight's target, not in method; method differences are stage 2.
- R is in every stage-1 arm, so its effect is not separated from the effect of the data. The A against A + B comparison is unaffected, since both sides carry R.
- W-SFT has no push-down: an answer whose action has p̂_T = 0 gets weight 0, not a negative signal. Mass the student puts on actions the teacher never takes falls only as other actions gain.
- With S fixed from A, W-SFT+R / A makes about two passes over its data and the A + B arms about one. The arms are matched on updates, not on passes.
- A statement about a trained student is about which answers follow which prompts after training. It says nothing about how the model computes them.