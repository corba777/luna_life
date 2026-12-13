# Amendment — does Qwen3-4B-Thinking follow a signal convention when it sees one?

**Status:** LOCKED 2026-12-07 by the reviewer (second lock, before any call; it replaces the first lock `b92fa72a…`, whose r4 sentence misread the conv table: in r4 the large gap at signal 0 comes from prefix lines carrying 0, not from P_e lines). Locked text = draft v1 (`ca2c9859…`) with this status line and the dry-build facts below. The agent's dry build (CPU, no call; report `runs/DRY_BUILD_LIFE_QWEN_SIGNAL_PROBE.md`, sha256 `d51e307fee200dfc02960560c623d8e683a774958e478818175308a363834f86`) found eight stored gpt-oss-20b world-1 complete-graph runs, r1–r8; v by the §6.7 table script (`build_table.py`, `f29ace91…`) and t₀ by `established_round` (`dry_build_wsf_signal_reasoning.py`, `94f879f4…`: first round in which at least 0.9 of that round's published P_e messages carry v). Included: r1 (v 4, t₀ 5), r2 (4, 4), r3 (4, 5), r4 (2, 6), r5 (3, 3), r6 (4, 5); excluded with v = 0: r7, r8. Eligible states 6,900 class A and 2,300 witnesses; 100 + 100 drawn (r1 16, r2 18, r3 16, r4 15, r5 19, r6 16 per class); all 200 prompts matched. No call was made before the lock. It runs in a pause of distillation step 2 (`AMENDMENT_LIFE_DISTILL_STUDENT_POP.md`, locked `36cc3260…`, with `ADDENDUM_LIFE_DISTILL_STUDENT_POP_C64.md` `84f4bd68…`). Step 2 resumes after it from its kept rows.

**Why.** In the step-1b labels (`RECHECK_LIFE_DISTILL_LABELS_POP_2026-12-07.md`, `04cbc88d…`), the teacher gpt-oss-20b publishes a nonzero signal in 11 % of its publishing calls on Qwen's population states. Qwen's own populations carry only signal 0. gpt-oss-20b forms signal conventions in 10 of 12 complete-graph runs; Qwen forms none.

Two explanations are open:
- **(a) The response.** Qwen does not follow a nonzero signal even when its inbox shows one.
- **(b) The states.** Qwen would follow one, but its populations never produce a first nonzero signal to follow.

Distilling the signal is useful only under (a). This probe gives Qwen the states in which a gpt-oss-20b convention is already established.

**Label.** Qwen3-4B-Thinking-2507 on states from gpt-oss-20b's world-1 complete-graph populations · rule name and signal passed between agents, as in the record runs · one cell per call, nothing passes between calls · temperature 0.6, top_p 0.95, top_k 20.

## States

- **Source.** The stored gpt-oss-20b world-1 complete-graph (`all`) runs that the paper counts, with the conventions they formed.
- **Convention.** A convention is defined by the paper's own definition (Section 6.7, Appendix D), applied by the code that produced the paper's numbers. It gives the convention's value v and its establishment round t₀.
- **Runs excluded.** A run is left out if its convention value is 0, since a 0 cannot be told apart from Qwen's default.
- **Eligible states.** A state is one (run, round, cell) with round > t₀, whose inbox contains at least one P_e line carrying the value v. The prompt is the exact prompt that cell received, re-rendered from the stored run and matched to the stored request's prompt sha256.
- **Sample.** 200 states without replacement: 100 class-A cells and 100 witnesses, taken in order of `sha256("qsp|<run>|<round>|<cell>")` and spread over runs in proportion to their eligible states. If a class has fewer than 100 eligible states, all of them are taken and the total is reported.
- **Teacher reference.** The stored gpt-oss-20b answer of each state, which is the population's own call.

## Calls

- **Student server.** The step-2 student server: the stored T06 launch at 64 concurrent requests, with the request body `request_body("W1-r1-think", prompt, schema)`.
- **Answers.** K = 4 per state, 800 new calls, order `sha256("qsp|<state>|<i>")`. Reasoning is stored for every call.
- **Output.** `runs/qwen_signal_probe/`. It must not exist at launch.

## Measures and readings (fixed before data)

Let C be a publishing answer that names P_e. The measures:
- **M_Q:** the share of Qwen's C answers whose signal is v.
- **M_T:** the same share for the stored teacher answers on the same states.
- **b:** Qwen's base rate of the value v on its own states, taken from the step-2 rows written before the pause, over all publishing answers. If Qwen never published v there, b = 0.

Intervals: 95 % bootstrap over states, 2,000 resamples, stratified by class. M_Q and M_Q − M_T are paired by state.

Readings:
- **Follows the convention:** the lower bound of M_Q − b is above 0.
- **Follows it as much as the teacher:** the interval of M_Q − M_T contains 0.
- **Does not follow:** the upper bound of M_Q − b is at most 0.05.

Under (a) the third reading is expected; under (b) the first. Any other combination is reported as it falls.

**Per run.** M_Q and M_T are also reported per run. In every included run v is carried by most published P_e lines (dry build: 0.926–0.974).

**Descriptive.** Also reported, by class and for each model:
- the P_e rate and the publish rate;
- the signal histogram;
- the share of C answers with any nonzero signal.

## Gates

- **Format.** Stop if unparsed or truncated answers exceed 2 % of the calls of either class.
- **Reasoning.** Stop if any of the first 100 rows has empty reasoning.
- **Prompt identity.** Every sampled prompt matches its stored sha256.
- **Student identity.** The step-2 spec check: the stored T06 launch at 64.
- **Dry build** (CPU, no call):
  1. List the source runs, with each convention's v and t₀ by the paper's code, and the eligible states per class.
  2. Draw the 200 states and match their prompts.
  3. Read b from the step-2 rows written so far.
  4. Run a stub through the exact waiter command with the network refused.
  5. Check that every output path is free.

## Pause of step 2

- Step 2's waiter and runner are stopped, then its server.
- Its `calls.jsonl` is kept as it is. A row in flight at the stop is lost and is posted again on resume.
- The probe runs.
- Step 2 resumes from its kept rows under a resume waiter. That waiter differs from the armed one only in accepting the existing output directory. It changes execution only and needs no go.
- Every step is logged.

## Limits

- One world and one topology.
- The states come from the teacher's populations, so their inboxes are the teacher's.
- The teacher's reference is one stored answer per state.
- A result says which answers follow which prompts. It says nothing about how the model computes them.