# Amendment — distillation steps 1c and 2b: labels and student answers on gpt-oss-20b's own population states

**Status:** LOCKED 2026-12-08 by the reviewer. Locked text = draft v4 (`6251a346…`) with this status line and two wording changes: the equal division of the remaining seats is done once, as the code does; and the probe result in "Why" is stated as no resolved difference, as in the probe recheck. Drafts: v1 `53109f5b…`; v2 `fce83c95…` (four points from an external review, judged on the merits); v3 `d5fb7a82…` (three points from its second round); v4 (round 1 excluded, open choices closed after the v3 dry build). The agent's v4 dry build (CPU, no call; report `runs/DRY_BUILD_LIFE_DISTILL_STATES_TEACHER_POP.md`, sha256 `0486a24f54ae825e29077d6039b888e741762dfcc779da4781821b86e6c2837d`; module sha256 `dd20167cdf9cbab4e12a2a11256a0cbc82baa8141a4947014285d4c9dc95c8f1`) found:
- eight stored runs per topology;
- split: lattice training r5, r4, r1, r3, held out r8, r2, r7, r6; `all` training r3, r6, r1, r4, held out r8, r7, r5, r2;
- no lattice run has a convention; on `all`, r1–r6 do and r7, r8 do not;
- 16,000 training states, of which 800 are round 1 and excluded; grid overlap 0; 15,200 eligible;
- no spill; block draws 350 / 350 / 150 / 150, with m = 10 except lattice witnesses (m = 3); 107 non-empty strata;
- 1,000 of 1,000 prompts re-rendered and matched; 999 distinct (two lattice states in round 2 share one prompt);
- overlap with step-1b prompts 0, with the probe states 10 (allowed);
- request bodies equal to the step-1b teacher canon `fd63ed3a…` and the step-2 student canon `d750857e…`;
- stubs for 32,000 teacher and 8,000 student jobs.
The reviewer reproduced the draw in all 107 strata from the reported stratum sizes. No call was made before the lock. It runs locally on the GPU, after step 2 (`AMENDMENT_LIFE_DISTILL_STUDENT_POP.md`, locked `36cc3260…`, with `ADDENDUM_LIFE_DISTILL_STUDENT_POP_C64.md` `84f4bd68…`) has finished.

**Plan.** `PLAN_DISTILL_LIFE_2026-11-30.md`, draft v2, steps 1 and 2, extended. Steps 1b and 2 cover the states the untrained student meets in its own populations (set **A**, 1,000 states). This amendment adds a second set of training states, **B**: states from gpt-oss-20b's own populations, the teacher's distribution. It labels them with the teacher and collects the student's own answers on them. It trains nothing. Training, with the choice between A and A + B as an axis, is the step-3 amendment.

**Why.** Three results fix what set A can and cannot teach.
- **Step 1b** (`RECHECK_LIFE_DISTILL_LABELS_POP_2026-12-07.md`): on A, the teacher's actions are almost the student's. The P_e rate differs by 1.3 points, and the teacher names the student's rule in 89.6 % of calls. The model contrast of the paper's battery lies in how a class-A cell answers inboxes with many P_e lines. Such inboxes are rare in A.
- **The signal check** (`RECHECK_LIFE_DISTILL_LABELS_POP_SIGNAL_2026-12-07.md`): on A, the teacher publishes a nonzero signal in about 11 % of its publishing calls, mostly not paired with P_e. Qwen publishes 0.
- **The signal probe** (`RECHECK_LIFE_QWEN_SIGNAL_PROBE_2026-12-08.md`): on states from gpt-oss-20b's populations with an established convention, Qwen writes the convention's value with P_e at a rate not distinguishable from the teacher's own population (0.962 against 0.983; difference −0.021 [−0.055, +0.014]).

So A carries the first nonzero signal, which Qwen's populations lack. A does not carry the class-A response to P_e-heavy inboxes. B is drawn to cover those inboxes. Whether adding B changes the distilled battery and the populations is measured in step 3, not assumed here.

**Label.** gpt-oss-20b (teacher) and Qwen3-4B-Thinking-2507 (student) on states from gpt-oss-20b's world-1 populations · lattice and `all` · rule name and signal passed between agents, as in the record runs · one cell per call, nothing passes between calls · teacher: temperature 1.0, reasoning effort medium, K = 32 · student: temperature 0.6, top_p 0.95, top_k 20, N = 8.

## States

- **Source.** The stored gpt-oss-20b population runs in world 1 that the paper uses, lattice and `all`, 20 rounds, 100 cells. A state is one (run, round, cell): the exact prompt that cell received in that round. The dry build lists the runs per topology (v3 dry build: eight per topology).
- **Rounds 2–20 only.** A round-1 prompt has no inbox and no previous step. It depends only on the cell, not on which model wrote the trajectory, so it is the same prompt in every run of either model; A already holds 68 round-1 states. In the v3 dry build, round 1 took 71 seats and caused every duplicate prompt within B and every prompt shared with A.
- **Run split (fixed before any draw).** Within each topology, runs are ordered by `sha256("dsb-split|<topology>/<run>")`.
  - The first half, rounded down, are **training runs**. Only their states can enter B.
  - The other runs are **held out**. Step 6 compares distilled populations with gpt-oss-20b on held-out runs as well as on all runs, and both comparisons are reported.
  - Held-out runs are used for nothing in steps 3–5: no state, no hyperparameter, no checkpoint or stopping choice is taken from them.
  - With an odd count, the extra run is held out.
- **Prompt identity.** The dry build re-renders every eligible state's prompt from the stored run. Its sha256 must equal the stored request's prompt sha256.
- **Strata.** These are the step-1b strata, applied to the teacher's states, with one added axis. Each state's stratum is:
  - topology;
  - × the cell's class (witness or class A);
  - × its memory rule (the prefix, P_e, other);
  - × the inbox bin:
    - lattice: (k, m), with k = number of P_e lines (0, 1, 2, 3+) and m = number of prefix lines (0–2, 3–5, 6–8);
    - `all`: share of P_e lines s (0; up to 0.10; 0.10–0.30; 0.30–0.60; above 0.60);
  - × the **signal axis**: whether the inbox carries at least one nonzero signal.
- **Selection uses only the state.** Strata are built from what the prompt shows. The teacher's stored answer and any label are never used to choose a state.
- **Sample.** **S_B = 1,000 states**, without replacement, from the training runs.
  - The allocation targets coverage of the response, not the teacher's state frequencies.
  - **Quotas (design choice, not derived).** Class A 700 and witnesses 300, split equally between the topologies: 350 / 350 class A and 150 / 150 witnesses. If a topology × class block has fewer eligible states than its quota, all are taken and the shortfall goes to the other topology's block of the same class. The dry build prints the four final block counts.
  - Within each block, every non-empty stratum first gets min(m, its size) with m = 10. If these minimums together exceed the block's quota, m is lowered to the largest integer for which they fit, and the dry build reports it. The rest is divided equally across the block's non-empty strata, once, each stratum capped at its size. Seats still left are given one per stratum, in order of stratum size, largest first, cycling through the strata that have room until none are left. Ties in size are broken by `sha256("dsb-stratum|<stratum key>")`, lowest first. **The allocation is equal, not proportional:** it covers the response in rare strata. The sampling weights carry the population frequencies.
  - Within a stratum, states are taken in order of `sha256("dsb|<topology>/<run>|<round>|<cell>")`.
  - Each state carries its sampling weight (stratum size / states drawn), so that summaries over the teacher's population can be reweighted.
- **Overlaps (dry build, reported).**
  - B prompts against the grid prompts of step 1a. This is expected to be 0. Any overlapping state is removed from the eligible states before strata and quotas are built, because the grid is the step-4 evaluation set.
  - B prompts against A. These are expected to be 0.
  - B states against the 200 probe states. Overlap is allowed; the probe is finished and measured nothing that is trained on.

## Calls

- **Teacher (step 1c).** As in step 1b: the stored gpt-oss-20b launch at 64 concurrent requests, with the request body `request_body("W1-oss20", prompt, schema)`: temperature 1.0, top_p 1.0, max_tokens 32,768, reasoning effort medium, no seed.
  - K = 32 per state, so B and A labels have equal precision per state.
  - The state's own stored call (the population's call) is kept beside the labels as a reference. It is not counted among the 32.
  - Calls: 1,000 × 32 = **32,000**, in order of `sha256("dsb-T|<state_key>|<i>")`.
  - Output: `runs/distill/labels_teacher_pop_oss20/`.
- **Student (step 2b).** As in step 2: the stored Qwen3-4B-Thinking T06 launch at 64 concurrent requests, with the request body `request_body("W1-r1-think", prompt, schema)`: temperature 0.6, top_p 0.95, top_k 20, no seed.
  - N = 8 per state, with no reuse, because B has no stored Qwen answers.
  - Calls: 1,000 × 8 = **8,000**, in order of `sha256("dsb-S|<state_key>|<i>")`.
  - Output: `runs/distill/student_teacher_pop_qwen/`.
- **Both:**
  - Reasoning is stored for every call.
  - Output directories must not exist at launch. Stored runs are read only.
  - The teacher block runs first, then the student block, each on its own server, with the same waiter pattern as steps 1b and 2.

## Measures (descriptive; no test)

On B, by topology × class block and per stratum, weighted by the sampling weights within the training runs, and per run:
- the teacher's and the student's rates of P_e, prefix and publish, with their difference and a 95 % bootstrap over states within strata;
- the signal by rule (the share carrying 0, the run's convention value where one exists, other), for both models;
- the coverage gap at N = 8 (teacher mass on (rule, publish) actions with q̂ = 0), as in step 2.

**Dependence.** States from one run share a trajectory. The 95 % bootstrap over states within strata describes the drawn states. Between-population variation is shown by the per-run breakdown, not by those intervals.

**The state-shift contrast.** The same teacher − student differences on A (from steps 1b and 2) beside those on B, per block. Each set is weighted by its own sampling weights, so that each side describes its source population (Qwen's populations for A, gpt-oss-20b's training runs for B); the oversampling of rare strata and class-A cells in B does not enter the contrast. Per-stratum differences are also reported unweighted. This is the quantity the offline-RL angle of the plan asks for: how far the targets are from the student's behaviour on its own states and on the teacher's.

## Gates

- **Format.** Per topology × class block and per model, stop when unparsed or truncated answers exceed 2 % of the block's expected calls.
- **Reasoning.** Stop if any of the first 100 rows of either block has empty reasoning.
- **Prompt identity.** All 1,000 B prompts match their stored sha256.
- **Identity.** Each block is checked against its stored launch: the step-1b spec for the teacher, the step-2 spec for the student.
- **Dry build** (CPU, no call):
  1. List the source runs per topology and the run split.
  2. Count eligible states per stratum in the training runs, and print every stratum's size and draw.
  3. Re-render and match the 1,000 prompts.
  4. Run the three overlap checks.
  5. Check request-body equality with the step-1b and step-2 canonical bodies.
  6. Pass a stub through both exact waiter commands with the network refused.
  7. Check that every output path is free.

## Limits

- One world. B covers the training runs' states only.
- By the fixed split, the `all` training runs are four runs that formed a signal convention, while the held-out `all` runs include the two that did not (v3 dry build). No gpt-oss-20b lattice run forms a convention. So B's `all` states come from convention-forming trajectories only.
- **The signal axis** splits lattice strata only. On `all`, every inbox after round 1 carries a nonzero signal. It is kept, because it costs nothing there.
- The inboxes in B are written by gpt-oss-20b's trajectories. The student's answers on B therefore describe responses to the teacher's message histories.
- The allocation over-represents class-A cells and rare strata. The sampling weights correct the summaries, not the training data. The step-3 amendment decides how the weights are used.
- N = 8 bounds what the coverage gap can see.
- A count of answers says which actions follow which prompts. It says nothing about how the model computes them.