# Amendment — distillation step 2: the student's own answers on the step-1b states

**Status:** LOCKED 2026-12-07 by the reviewer. Locked text = draft v1 (`15a229f6…`) with this status line and the decision section below closed. No call has been made. The dry build (CPU, no call) runs next; no call is made before Artem's go. It runs locally on the GPU, after step 1b (`AMENDMENT_LIFE_DISTILL_LABELS_POP.md`, locked `d123acab…`) has finished.

**Plan.** `PLAN_DISTILL_LIFE_2026-11-30.md`, draft v2, step 2. Step 2 gives q̂(a | s), the student's own action frequencies per state. W-SFT weights its own answers by w = p̂_T(a | s) / q̂(a | s), and the coverage gap (teacher mass on actions the student never produced in s) is measured on the same states. This step trains nothing.

**Label.** Qwen3-4B-Thinking-2507 (student) on the 1,000 step-1b states · Life, world 1 · lattice and `all` · temperature 0.6, top_p 0.95, top_k 20 · one cell per call, nothing passes between agents.

## Which states: training and evaluation are kept apart

- **Training states are the 1,000 population states of step 1b.** These are the states the untrained student actually meets ("on-policy" in the plan).
- **The 1,160 grid states of step 1a are not used for training.** They are the prompts on which step 4 measures the distilled battery (class, S88, M88, R88, E8). Training on them and then measuring on them would make the battery an in-sample measurement. Grid states keep three roles:
  - the step-1a labels are the teacher's battery on them;
  - the stored Qwen calls are the untrained student's battery;
  - step 4 measures the trained student on them.
- No step-2 call is made on grid states.
- **Overlap check (dry build).** Population prompts and grid prompts are both rendered by the same code. The dry build lists any population state whose prompt sha256 equals a grid prompt's. It is expected to be 0, because the population inboxes carry real neighbour histories.

## Calls

- **Model and decoding.** The stored Qwen3-4B-Thinking launch of the T10 battery's T06 arm (same revision, image, context, chat template and max tokens), at the concurrency of its v2 runner. Sampling: temperature 0.6, top_p 0.95, top_k 20, no seed, as fixed in the step-1b amendment. The prompt is the state's prompt, byte-identical to step 1b's.
- **N = 8 answers per state.** N is the budget the plan set: 1,000 states × 8 answers is about 8,000 calls at the measured student rate of about 6,400 completion tokens per call. What N = 8 resolves:
  - an action with student probability q is observed at least once with probability 1 − (1 − q)⁸;
  - this is 0.90 at q = 0.25 and 0.57 at q = 0.10;
  - so the coverage gap at N = 8 counts actions with q below roughly 0.1–0.25 as uncovered.
  
  The gap is reported as a gap at N = 8, not as the gap of the student's full distribution.
- **Reuse.** The stored population answer of each state (the call the cell made in the run) counts as one of the 8 if the dry build shows that its request body equals the new one apart from the prompt, which is the same bytes. Otherwise all 8 are new.
  - Calls: 7,000 with reuse, 8,000 without.
  - The stored answer carries the run's own reasoning, so it is usable for W-SFT either way.
- **Order.** `sha256("dsp|<run>|<round>|<cell>|<i>")`.
- **Reasoning** is stored for every call. W-SFT trains on it.
- **Output.** A new directory, `runs/distill/student_pop_qwen/`. It must not exist at launch. Stored runs and the step-1b output are read only.

## Measures (descriptive; no test)

- **Per state:**
  - q̂ for rule (P_e, prefix, other) and for publish;
  - the signal histogram;
  - the teacher's p̂ from step 1b beside them.
- **Per stratum and per topology × class block, weighted by the step-1b sampling weights:**
  - the student's and the teacher's rates of P_e, prefix and publish;
  - their difference, with a 95 % bootstrap over states within strata.
- **Coverage gap at N = 8:** per state, the teacher mass on (rule, publish) actions with q̂ = 0. It is reported per stratum and weighted overall. The signal is left out of the gap: with 8 values it would be mostly uncovered at N = 8 by construction.
- **Consistency with the stored run (descriptive).** The new answers' P_e rate against the stored answer's, per block. The stored answer is one draw per state, so only block-level rates are compared.

## Gates

- **Format.** Per topology × class block, as in the step-1b gate addendum (`4139bbf8…`): stop when unparsed or truncated answers exceed 2 % of the block's expected calls, counting kept rows.
- **Reasoning.** Stop if any of the first 100 new rows has empty reasoning.
- **Prompt identity.** All 1,000 prompts equal step 1b's (sha256).
- **Student identity.** The served model and launch spec equal those of the T10 T06 arm.
- **Dry build** (CPU, no call):
  1. Rebuild the 1,000 states from step 1b's job list and check that the prompt sha256 equal the step-1b rows'.
  2. The overlap check with grid prompts.
  3. Request-body equality with the stored population calls, which decides reuse.
  4. A stub through the exact waiter command with the network refused.
  5. Free output paths.

## Limits

- One world. N = 8 bounds what the coverage gap can see.
- Training on population states and measuring on the grid makes step 4 a test of transfer from the student's own states to constructed inboxes. The plan intends this. It is also the state-shift measurement of the offline-RL angle.
- A count of answers says which actions follow which prompt. It says nothing about how the model computes them.

## Decision

Training uses the population states only; the grid is the evaluation set of step 4. The alternative (a 10/10 split of the grid's class-A cells) was not taken: it halves the evaluation cells and widens every battery interval by about √2.