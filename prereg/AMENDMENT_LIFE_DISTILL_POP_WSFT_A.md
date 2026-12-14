# Amendment — populations of the W-SFT+R / A student, with a simulator prediction fixed before them (distillation steps 5 and 6, first arm)

**Status:** LOCKED 2026-12-14, after the agent's dry build of v5 (step 5 runs end to end on the fresh T 0.6 arm; round-1 prompts match; stub clean) and the reviewer's review. Locked before the W-SFT+R / A battery finishes. No fit, response share by condition or simulation was taken from its rows; the reviewer saw only the agent's running status counts for the first rows (rows written, finish reasons, published against silent, signal values), which give no adoption or abandonment share. Text = draft v5 plus this status line and one limit line stating base-run facts known at the lock. No population call is made before the lock.

**Why.** Steps 3–4 train the student and measure its single-call responses (battery, initiation set). The question the distillation exists for is the population: on the same task, do cells of the trained student reach the true rule P_e more often, and do they form a signal convention? The paper's method is to predict a population from single-agent measurements before running it. This amendment does that for the first trained arm, ahead of the B blocks, so that its result is not delayed by about two weeks.

**Label.** Qwen3-4B-Thinking-2507 + LoRA W-SFT+R / A, merged (sha256 3cf8e727bd0042344e9908b9dd095d28ce53753941e062e69cb8d7173c6f25f6) · world 1 · lattice (8 neighbours) and complete graph (`all`) · two runs per topology · 20 rounds · 100 cells · rule name + publish flag + integer signal 0–7 passed between cells, never examples · the student's sampling (temperature 0.6, top_p 0.95, top_k 20, min_p 0, at most 32,768 tokens) · 8,000 calls.

## Design

- **Runs.** The trained student replaces the base model in the stored base Qwen world-1 runs: same world, same constitution, same prompt template, same run seeds and therefore the same examples, queries and speaking order. The only change is the model weights. All four base runs use world seed 1; r1 and r2 of a topology share the world and the round-1 prompts and differ only by sampling. Run names: `wsft_r_a-w1-lattice-r1`, `-r2`, `wsft_r_a-w1-all-r1`, `-r2`, paired with the base runs of the same seed.
- **Runner.** The base Qwen population runner, unchanged except for the served model path (the merged student) and the output directory. If a code change beyond that is needed, the dry build lists it and the reviewer checks it.
- **Order.** The four runs run one after another in the order lattice r1, all r1, lattice r2, all r2 (one server, concurrency as in the base runs).
- **Output.** `runs/distill/pop_wsft_r_a/<run>/`. It must not exist at launch.

## Step 5: the simulator prediction (CPU, in the chain, before any population call)

- **Simulator.** The record simulator of Section 6.2 of the paper (V0), unchanged, by sha256.
- **Response functions.** Fitted to the trained student's battery (`runs/distill/battery_wsft_r_a/`, 2,960 calls) exactly as the paper fits the battery: the same logistic forms in (k, m) for the lattice and in s for n = 88, the same code.
- **Starting state and publication (held out, as for Claude Haiku 5.5).** The trained student has no populations, so round 1 and publication cannot come from its own runs. As for Haiku (Section 6.6): witnesses follow the simulator's witness convention (every witness on P_e from round 2, hB = 1), and publication rates come from the trained student's battery. The base student is simulated by the same script with the same input rules and the base battery, so that the two simulations differ only in the battery. The base battery is the fresh T 0.6 arm of the T10 battery (`runs/qwen_battery_t10/`, 2,960 calls): the same 2,960 prompts, the same sampling and the same request body as the trained battery except the model name, and the base reference already named in the locked battery amendment (AMENDMENT_LIFE_DISTILL_BATTERY.md, d37089e5…). The stored battery used in the paper has parsed rules only and no publication field, so it cannot give the publication input; its fits are reported beside the prediction as a sensitivity check (fits from the stored battery, publication from the fresh T 0.6 arm) and are not scored.
- **Publication input.** Per battery and direction, the share of answers that publish, as the step-5 script computes it (`distill_pop_step5.py`); constant over rounds, as for Haiku. Both batteries are read from their stored call files; the script prints the row counts and refuses if any row lacks the publication field.
- **Output.** For each model (base, trained) and topology: the 200-run medians of x(10–20) and of the class-A share over rounds 10–20, with 5–95 % bands, seed 0.
- **A bound of the simulator.** V0 holds all 25 witnesses on P_e from round 2, so simulated x(10–20) ≥ 0.25 and the simulated change in x cannot fall much below 0.25 − x_base,sim. The simulator therefore cannot predict a fall in x larger than about the floor, and the observed x carries a witness component the simulator does not model (base Qwen witnesses leave P_e; observed base x is 0.16–0.25). For this reason the primary prediction is on the class-A share, which the battery governs, and x is decomposed. The script writes `prediction.json` and the waiter logs its sha256 before the first population call. Nothing in it depends on population data of the trained student.

## Measures

- **x(10–20):** per run, the mean over rounds 10–20 of the share of all 100 cells holding P_e (the paper's run outcome).
- **Class-A share** x_A: per run, the share of class-A cell-rounds on P_e over rounds 10–20.
- **Witness share** x_W: per run, the share of witness cell-rounds on P_e over rounds 10–20.
- **Decomposition:** x = 0.75·x_A + 0.25·x_W in every run (75 class-A cells, 25 witnesses), so Δx = 0.75·Δx_A + 0.25·Δx_W; both parts are reported with every change in x.
- **Convention:** the paper's definition (Section 6.7): a run has a convention when the share of some signal value differs by more than 0.5 between messages naming P_e and messages naming the prefix; computed by the paper's table script (`build_table.py`, sha256 f29ace91…). Reported with the value and the first round it holds.
- **Nonzero signals:** per run and round, the share of published messages with a nonzero signal.
- **Initiation rate:** an eligible turn is a cell-round whose inbox shows no nonzero signal; an initiation is a published nonzero signal on an eligible turn. Reported per run as initiations / eligible turns and initiations / eligible publishing turns, always with the absolute numerator and denominator, and NA where the denominator is 0; separately for round 1 and rounds 2–20, for the trained and the base runs. (The first nonzero signal in a closed synchronous population is always an initiation by construction, so the event alone says nothing; the rate does.) Round 1 and later rounds are different quantities: in round 1 every cell starts with an inbox of zeros, so the rate is a property of the model on the start states; from round 2 the number of eligible turns depends on what the population has already sent, and on the complete graph it can fall sharply once one nonzero signal appears, so the later rate is read only with its denominator.
- **How a convention starts (descriptive).** For each trained `all` run, per round 1–8: (a) concentration, the share of that round's most frequent nonzero value among messages naming P_e and among messages naming the prefix; (b) establishment, the share of s* among messages naming P_e, where s* is the run's convention value if a convention holds in round 20, otherwise the most frequent nonzero value on P_e messages over rounds 10–20 (NA if there is none), fixed from the end of the run as in paper Section 6.7; the source of s* (`convention20` or `late_mode`) is printed beside every curve, since a run where every message carries one value regardless of rule has concentration and establishment 1.00 and no convention (the prefix-line concentration shows that case too); (a) can be 1.00 in every round while the value itself changes from round to round, (b) cannot; and for every nonzero signal on a P_e message, whether the sender's inbox in that round showed that value. Set beside the same readout for gpt-oss-20b world-1 complete-graph runs r1 and r2 (paper Section 6.7: an arbitrary value on P_e in round 1, copied until it holds 1.00 of P_e lines by round 4–5).

## Predictions and readings (fixed before data)

**P1 (primary, direction of change of the class-A share, per topology).** Let Δsim_A = simulated median class-A share of the trained student − that of the base student, and Δobs_A = mean observed class-A share of the two trained runs − mean of the two base runs of the same seeds. Where |Δsim_A| ≥ 0.02 (the floor locked for Haiku), the prediction is sign(Δobs_A) = sign(Δsim_A); it holds if the signs agree. Where |Δsim_A| < 0.02, no direction is predicted and Δobs_A is reported. The dry build prints the base simulated class-A share; if it is below 0.02, a fall is not predictable either and this is stated beside the result.

**P1x (secondary, x).** The same rule on x(10–20) (base observed: lattice 0.24, 0.25; all 0.16, 0.20), reported with its decomposition; read with the bound of the simulator above (a predicted fall is not possible beyond about the floor).

**P1 and P1x are not independent.** In V0 every witness holds P_e in rounds 10–20, so the simulated witness share is 1 in every simulated run, x_sim = 0.75·x_A,sim + 0.25 run by run, and Δsim_x = 0.75·Δsim_A exactly (medians included). With the same floor of 0.02, P1 predicts where |Δsim_A| ≥ 0.02 and P1x only where |Δsim_A| ≥ 0.02/0.75 ≈ 0.0267; both never count as two confirmations. The observed changes are not tied in this way: Δx_A and Δx can differ in sign when the witnesses move (for example Δx_A = +0.04 and Δx_W = −0.16 give Δx = −0.01). Such a split is reported as a result in its own right, with both parts.

**P2 (level).** Each trained run's x(10–20) lies inside its simulated 5–95 % band. Holds if at least 3 of 4 runs do. Read with the paper's limits: the witness convention is faster than populations, and for Haiku and gpt-oss-120b the level failed.

**P3 (ranking, only if predicted).** If |sim lattice − sim all| ≥ 0.02 for the trained student, the sign of (lattice − all) in the observed means equals the simulated sign. Otherwise not scored.

**Conventions and initiation: no prediction (the simulator has no signal input).** Readings stated in advance:

| outcome | reading |
|---|---|
| a convention forms in k of 2 trained `all` runs | reported as k of 2 against 0 of 2 base runs, descriptive; with component R and no MARG control for the A arm, it cannot be attributed to the state-dependent part of the training |
| no convention, but the initiation rate rises over the base runs | the student initiates, but the population does not lock onto a value in 20 rounds |
| the round-1 initiation rate is not above the base runs | training did not raise initiation in populations; initiations that occur are reported with their counts, set beside the initiation-set result |
| signals change (initiation or a convention) while x_A does not | signalling and reaching the true rule changed separately in this arm |
| x_A changes in the direction predicted by P1 | the change in the single-agent response carries to the class-A cells of the population, as in the paper's method |
| x_A changes against P1, or changes where the battery shows no change in the response | the change in class-A cells is not explained by the battery |
| Δx_A and Δx differ in sign | the witnesses moved against the class-A cells; reported with Δx_W, outside the simulator, which fixes witnesses |

With two runs per topology every population comparison is descriptive in size; P1–P3 are scored as signs and bands, not as significance.

## Gates

- **Format.** Stop if unparsed or truncated answers exceed 2 % of a run's calls.
- **Reasoning.** Stop if any of the first 100 rows has empty reasoning.
- **Model identity.** The served model id equals the merged path, and the merged sha256 equals 3cf8e727…, checked by the waiter before the first call; one live GET /v1/models through the runner's own urlopen before the first POST (as in the battery runner v2).
- **Prompt identity.** Round-1 prompts of each run equal, byte for byte, the round-1 prompts of the base run of the same seed (round 1 does not depend on the model).
- **Live-path check before arming.** The runner is imported in a fresh process, its setup and rendering path run, and `urllib.request.urlopen` must be the original afterwards.
- **Dry build** (CPU, no call):
  1. name the four base runs (paths, seeds, run outcome as in the paper) and the runner and simulator files with sha256;
  2. run the step-5 script on the base battery for both "base" and a stand-in "trained" (the base battery again) and print the output, so that the script runs end to end before the real battery exists; the base numbers are printed for the reviewer; on the trained battery file in progress, only parse it and print row counts and the presence of the publication field, never a fit, a share or a simulation;
  3. render round 1 of each run with the merged model path and match the base round-1 prompts;
  4. run a stub through the exact waiter command with the network refused;
  5. check that every output path is free.

## Queue

- New waiter: waits for the battery's DONE marker (battery and initiation set both finished), runs step 5 on CPU and logs the prediction sha256, then waits for a free GPU, serves the merged model, runs the four populations, writes its own DONE marker.
- Teacher B's waiter is re-armed with its PREV changed to this waiter's DONE marker (same procedure as on 2026-12-08: queue_stop, quarantine of its waiting-phase files, new waiter with PREV changed only). Student B is unchanged.

## Limits

- One world, two runs per topology; differences in x between two pairs of runs are descriptive.
- The base fits differ from the paper's Qwen simulation: the paper used the stored battery and Qwen's own round-1 and publication rates (in-sample); here both students use the fresh T 0.6 battery protocol and the Haiku input rule. The paper's Qwen values (lattice 0.2745, all 0.2655) are therefore not the base numbers of this prediction.
- Known at the lock, from base data only: under this input rule the simulated base medians are lattice x 0.3027 [0.2845, 0.3264], x_A 0.0703 [0.0461, 0.1018]; all x 0.2745 [0.2655, 0.2864], x_A 0.0327 [0.0206, 0.0485] (seed 0, 200 runs, fresh T 0.6 arm). The observed base runs lie below these bands (x 0.237, 0.249 and 0.164, 0.195; x_A 0.025, 0.048 and 0.004, 0.019). The input rule therefore overstates the base level, mostly through the witness convention and the constant battery publication; P2 for the trained runs is read against this, and P1 compares the trained and base simulations under the same rule.
- Inputs for the simulator are held out by the Haiku rule (witness convention, publication from the battery), which missed Haiku's level; the base student is simulated with the same rule, so P1 compares like with like.
- The student was trained on states from its own base populations; these populations start from the same seeds, so early rounds resemble training states. Later rounds diverge as the trained student acts.
- A result says which answers follow which prompts; it says nothing about how the model computes them.

## Calls

8,000 calls (4 runs × 20 rounds × 100 cells), run locally. At the battery's rate of about 110 calls per hour, about 3 days.