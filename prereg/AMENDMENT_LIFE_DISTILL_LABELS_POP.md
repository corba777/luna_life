# Amendment — distillation step 1b: gpt-oss-20b teacher labels on the student's own population states

**Status:** LOCKED 2026-12-06 by the reviewer. Locked text = draft v1 (`cb88d11e…`) with this status line and the round-1 memory wording below. The agent's dry build (CPU, no call; report sha256 `0e3f781f3c6be1bd757a8005d7a595743c4f0bc457a0ae7265b90989d98f9470`) found: the four runs with mean x over rounds 10–20 of 0.237, 0.249 (lattice) and 0.164, 0.195 (`all`); 8,000 of 8,000 prompts re-rendered and bound to their stored requests; 64 non-empty strata; 1,000 states drawn; every request body equal to the step-1a canonical body. The reviewer reproduced the allocation from the report's stratum sizes: the draw in all 64 strata. The run must reproduce the same stratum sizes and draws, or it stops. No call was made before the lock. No call is made before Artem's go. It runs locally on the GPU, on a gpt-oss-20b server block, after step 1a (`AMENDMENT_LIFE_DISTILL_LABELS_GRID.md`, locked `f856285a…`, with `ADDENDUM_LIFE_DISTILL_LABELS_GRID_C64.md` `d0ae78b1…`) has finished.

**Plan.** `PLAN_DISTILL_LIFE_2026-11-30.md`, draft v2, step 1(b). Step 1a labels constructed inboxes. This step labels the states that Qwen3-4B-Thinking actually met in its own populations: these are the "on-policy" states of the plan, before any training. It trains nothing.

**Student temperature.** The student's sampling temperature for steps 1b–6 is **0.6**, with top_p 0.95 and top_k 20, as in the stored Qwen battery and populations. Reasons:
- The T10 battery (recheck 2026-12-06) found no measure that differs between 0.6 and 1.0.
- 0.6 is the model's recommended setting.
- Every stored Qwen population ran at 0.6, so the states below are the student's on-policy states at its training temperature.

**Label.** gpt-oss-20b (teacher) on states from Qwen3-4B-Thinking populations · Life, world 1 · lattice and `all` · rule name and signal passed between agents, as in the record runs · rounds 1–20.

## States

- **Source.** The stored Qwen3-4B-Thinking population runs in world 1 that the paper uses: 2 lattice runs and 2 `all` runs, 20 rounds, 100 cells, temperature 0.6. These are the runs behind the overview's topology table (0.24, 0.25 / 0.16, 0.20). The distributed-world pair, run before the seeded-cell fault was fixed and not used in the paper, is not a source. A state is one (run, round, cell): the exact prompt that cell received in that round. That gives 4 × 20 × 100 = 8,000 states.
- **Prompt identity.** The dry build re-renders every state's prompt from the stored run and requires its sha256 to equal the stored request's prompt sha256, for all 8,000. The stored Qwen answer of each state is kept beside it.
- **Strata.** Each state gets a stratum: topology × the cell's class (witness or class A) × its memory rule (the prefix, P_e, other; `none` in round 1, whose prompt says `Previous step: none.`) × an inbox bin.
  - Lattice inbox bins: (k, m) with k = number of P_e lines (0, 1, 2, 3+) and m = number of prefix lines (0–2, 3–5, 6–8).
  - `all` inbox bins: share of P_e lines s (0; up to 0.10; 0.10–0.30; 0.30–0.60; above 0.60).
  - Round 1, with no inbox, is its own bin.
- **Sample.** **S = 1,000 states**, without replacement.
  - Each non-empty stratum first gets min(10, its size) states.
  - The rest is allocated in proportion to stratum size, by largest remainder.
  - Within a stratum, states are taken in order of `sha256("dlp|<run>|<round>|<cell>")`.
  - The minimum puts rare states (P_e memory, high shares) into the labels. Proportional allocation keeps the sample close to what the student meets.
  - Each state carries its sampling weight (stratum size / states drawn from it), so that population-level summaries can be reweighted.
- **Why S = 1,000.** The binding cost is step 2, the student's own answers per state, at about 150 calls per hour on this machine. For the grid states, step 2 can start from the T10 battery's stored T 0.6 calls (2 or 6 per state, with reasoning). S = 1,000 population states with 8 student answers each is about 8,000 calls, about two days, the largest block that keeps step 2 within a few days.

## Teacher calls

- **Model and decoding.** As in step 1a: the stored gpt-oss-20b launch (revision `6cee5e81`, same image, context 36,864, no chat template) at 64 concurrent requests as in the step-1a addendum. The request body is `request_body("W1-oss20", prompt, schema)`: temperature 1.0, top_p 1.0, max_tokens 32,768, reasoning effort medium, no seed. The prompt is the state's prompt, byte-identical to what the Qwen cell received.
- **K = 32 per state, as in step 1a.** Step 1a derived K = 32 for the same teacher, prompt family and action components, so grid and population labels then have equal precision per state. No stored gpt-oss-20b calls exist for these states, so all 32 are new.
- **Calls.** 1,000 × 32 = **32,000**. The order of all jobs is `sha256("dlp|<state_key>|<i>")`.
- **Reasoning** is stored for every call. The action a = (rule, publish, signal) is parsed as in step 1a.
- **Output.** A new directory, `runs/distill/labels_pop_oss20/`. It must not exist at launch. The stored population runs are read only.

## Measures (descriptive; no test)

- Per state: the teacher's counts of each action, p̂ for rule and publish, the signal histogram, and the stored Qwen answer.
- Per stratum: the teacher's mean action rates against Qwen's own rate in the same states. This is the gap distillation has to close, reported with a 95 % bootstrap over states within strata.
- The coverage preview: the share of teacher probability on actions that Qwen never took in the stratum. In step 2 it becomes W-SFT's coverage gap.

## Gates

- **Format.** The step-1a rule: stop as soon as unparsed or truncated answers in a stratum exceed 2 % of its expected calls.
- **Reasoning.** Stop if any of the first 100 new rows has empty reasoning.
- **Prompt identity.** All 1,000 sampled prompts match the stored sha256.
- **Teacher identity.** The served model and launch spec equal step 1a's at 64. The spec check is that of the step-1a C64 runner.
- **Dry build** (CPU, no call):
  1. List the stored Qwen population runs used (paths, sha256, rounds, cells).
  2. Re-render and match all 8,000 prompts.
  3. Build the strata and print every stratum's size and draw.
  4. Draw the 1,000 states and print their counts by topology, class, memory rule and round.
  5. Check the request bodies against the canonical step-1a body.
  6. Run a stub through the exact waiter command with the network refused, on one state.
  7. Check that every output path is free.

## Limits

- One world. The populations are four runs at temperature 0.6, so the states are those of the untrained student. Step 6 (OPD-R in the plan) labels the states a trained student reaches, in its own amendment.
- A stratum's minimum of 10 over-represents rare states. The sampling weights correct the summaries, not the training data. The training amendment decides how the weights are used.
- A label says which actions follow which prompt. It says nothing about how the teacher computes them.