# Amendment — gpt-oss-20b world-1 runs r1 and r2 continued from round 20 to round 80

**Status:** LOCKED 2026-12-01 by the reviewer, from the filled draft sha256 `f4b32cc061912d9631d8c91986259ce777f766d667fd0f253196c671ba38aad7` with two text changes: this status line and the wording of gate 2. Drafted 2026-11-28; scope chosen by Artem on 2026-11-28 at 17:15 (world 1, r1 and r2 of each topology); run length confirmed by Artem on 2026-12-01 ("Let's just do 80"). No outcome after round 20 exists. Nothing in the predictions changes after any call.

**Basis.**
- `AMENDMENT_OSS120_CONTINUE80.md` (locked 2026-11-05, sha256 `7cb8c3af…`), whose structure this follows.
- The gpt-oss-20b world-1 runs and their recheck (`PAPER_LIFE_CHANGELOG.md`, R-oss20 `0b73c0be`).
- `AMENDMENT_REPLICATES.md`.
- The paper, §8: "continuations of the other local models to round 80 are [PENDING]".

**Label.** gpt-oss-20b · world 1 · rule name + signal passed · one example per cell · lattice (eight neighbours) and complete graph (`all`) · r1 and r2 of each · rounds 21–80.

## Why

The gpt-oss-120b continuation showed that a topology ranking seen in a 20- or 40-round window need not hold later. Its `all` runs that had frozen near 0.3 tipped after round 40, and its lattice runs stalled below the predicted level. gpt-oss-20b ranks the other way: `all` above the lattice, in world 1 and in all 36 replicate pairs. The question is whether that ranking, and each run's level, last to round 80 when the same populations are left to run from their own round-20 state.

**State at round 20** (reviewer, from the viewer export; recomputed from `rule_history.json`, which is what these four runs stored). The dry build aborts if a rounded figure differs. The stored directories have no `cell_states.jsonl` and no `records.jsonl`. The replay writes both, and its round-20 holdings are this table:

| run | x(10–20) | x(15) | x(20) | witnesses on P_e at 20 (of 25) |
|---|---:|---:|---:|---:|
| lattice r1 | 0.374 | 0.37 | 0.34 | 24 |
| lattice r2 | 0.445 | 0.46 | 0.58 | 25 |
| `all` r1 | 0.850 | 0.86 | 0.92 | 25 |
| `all` r2 | 0.871 | 0.89 | 0.87 | 25 |

## Runs

- **Calls.** The four runs above, rounds 21–80: 4 × 60 × 100 = 24,000 calls.
- **Duration.** From cache mtimes, in blocks of 100 (round 1 has no previous end). The three projections, summed over the four runs: **31.7 h** at the mean wall of rounds 2–20, **32.3 h** at the mean wall of rounds 11–20, and **43.4 h** on the linear trend fitted to rounds 2–20. A trend fitted only to rounds 11–20 gives 57.0 h. Figures: `runs/oss20/continue80_dry/dry_check.json`.
- **Same configuration as the original runs.** `openai/gpt-oss-20b`, revision `6cee5e81ee83917806bbde320786a8fb61efebee`, image `sha256:223b675fee9ec3020a7b1479a6d1a3d24296f729f2eb6049f69f1e0423118e7e`, context 40,960, max_tokens 32,768, `reasoning_effort: "medium"`. The original launch passes no `--chat-template`. The offline count uses the snapshot template `a4c9919cbbd4acdd51ccffe22da049264b1b73e59055fa58811a99efbd7c8146`. The 2026-10-25 pin is `runs/signal_intervention/pinned/chat_template_date_20261025.jinja` `41a49103792969de208d87207f70dccb116dcb7db7e544a2336f2ca2c387bd6d`. Builders: `runs/run_r_oss20.py` `ca7c2673ad028d184cabe7eeda22f3e45e258d143f477acefd3947d2d6bf83a8`; `runs/run_life_panel_full.py` `4c64afae7754695dca30780a70c6c957cc67f6e115f8f8d70a7595af6bd7d4fc`; `runs/run_life_panel_wave1.py` `ff4713fe53536b7d08f3456c6fae44cfb7ca0dd46e2fe3cfead25cd5211dbeff`; `runs/panel_full_context.py` `1b3872f42a69593fb37250688c24ce46f26bf4c5117e31b135d441a2f883cb3e`. Continuation runner `runs/run_oss20_continue80.py` `743921e237da48851c715fa8a01e58f61fd6a20e3c5c03839355145be62f09b8`. Gates 1 and 3 passed on `cc9676023334aee26f5585f13b5344c0d879364fa35a6d28a8cfdf25cf4ff719` (`runs/oss20/continue80_dry/dry_check.json` `9700c6d1fc4f86b07ee91a53f15b27f498f490175437c7eeedbb4180e02909fa`). The live command was added after that check. Before the waiter is armed it is run once on a stub with the network refused, through the exact launch path including `setup()`, for the restore and one continued round; the waiter is armed only if that passes.
- **EPOCH_LENGTH.** Pinned to **81** in `constitutional_life.sim.engine.EPOCH_LENGTH`, `constitutional_life.v1a_constants.EPOCH_LENGTH`, `run_life_dr_qwen.PINNED_EPOCH`, `run_life_dr_qwen_stage1.PINNED_EPOCH` (`slots_for`) and `run_r_oss20.EPOCH`. Set after the build, asserted before every round. The pin test set 81, flipped the engine, v1a and `slots_for` back to 21 one at a time (each assertion fired), and a `PINNED_EPOCH` of 21 refuses the build.
- **Run order.** lattice r1, `all` r1, lattice r2, `all` r2.
- **Storage.** A fresh cache per continued run, with no resume. Per call: final text, finish reason and launch fields. Per round: cell states.
- **Health during the run.** Counts only (calls, empty texts, retries, truncations, tokenize mismatches). No x or other outcome is looked at before the end.

**How a run is restored.** As for gpt-oss-120b, rounds 1–20 are replayed through the original builder at EPOCH_LENGTH 81, with every answer served from that run's own cache under its original cache key. A cache miss aborts the run, and no call is made in rounds 1–20. The four caches replay. Every key is used once, and the rule history of rounds 1–20 matches. Each run has 2,000 entries, not 4,000. Lattice r2 has 2,001: one call was retried after an empty text.

| run | cache | entries | sha256 of the sorted index |
|---|---|---:|---|
| lattice r1 | `runs/model_panel/full/W1-oss20-lattice/cache_r1` | 2,000 | `1fdd42a7636b9775c8ad417193b2929f465779aafe895158b3e25bd30418dc2a` |
| `all` r1 | `runs/model_panel/full/W1-oss20-all/cache_r1` | 2,000 | `25d5d33947fabbe93b9ad24eee192e5dc0a86f785ea8095b460b6077282b8889` |
| lattice r2 | `runs/model_panel/full/W1-oss20-lattice/cache_r2` | 2,001 | `67b6f39662d3f0d2c1791a2ea1aee601966c5793f02e8b44ab1232032c484e98` |
| `all` r2 | `runs/model_panel/full/W1-oss20-all/cache_r2` | 2,000 | `3a2c5fe323c491bab8b7600aace0edac4f80a4cb2cdd89298d62e377b528995d` |

## Gates (no live call unless stated)

1. **Continuation identity** (CPU, stub). Three arms per topology, as in the 120b amendment:
   - (a) the original runner for 20 rounds;
   - (b) 25 rounds without a break at 81;
   - (c) a restore of (a) followed by rounds 21–25 through the live path.

   Prompts of rounds 21–25 must be byte-identical between (b) and (c). The full engine state must be identical at round 20 and at round 25.
2. **Restored round 20 equals the stored round 20**, all four runs. These runs stored only `rule_history.json` and the cache, so the replay of rounds 1–20 must reproduce the stored rule history for every round and use every cache entry once, and its round-20 holdings must equal the table above. The replay writes `cell_states.jsonl` and `records.jsonl` for rounds 1–20. This gate is repeated at the start of every live run, through the live command.
3. **Horizon.** A stub run of rounds 1–80 at 81 must satisfy all of the following:
   - rounds 1–20 are byte-identical to the original build;
   - one template is used across rounds 1–80;
   - every header reads "Epoch 0, generation t";
   - no horizon word appears in the template (the list of the 120b amendment).
4. **Context.** I_max for rounds 21–80 is 4,189, the locked round-20 figure; it does not grow. 4,189 + 32,768 = 36,957 ≤ 40,960. Headroom 4,003 tokens. The sampler gate runs at server start.
5. **GPU exclusivity, monitor and request count.** As in the 120b amendment, gate 5.

## Model used for the predictions

**The simulator.** `runs/sim_oss20_continue80_r1r2.py` (`fc194e93c428d52af73b60a93079206d7518d617f921020b97dcada81603e183`). The fits are the gpt-oss-20b §6.2 battery logits in `runs/contagion/oss_part_a_readout.json` (`7331d2c7baf73bd12f757b5042dee2758eb12c4b35d3a3fcbec4b76666590d7e`). The only fit fields read are `fits.n8_adopt.beta`, `fits.n8_abandon.beta`, `fits.n88_adopt.beta` and `fits.n88_abandon.beta`: sigmoid on (k, m) for the lattice and on the inbox share for `all`. `runs/oss120/sim_inputs.json` (`a6771107caddd31ebfdf5237bae8955d815663cb2f6fa06a4ad0726f53965c78`) contributes `neighbours.lattice_lists` only. The complete graph is built in the simulator. The 120b `fits` block in that file is not read. `class_b_cells` there is compared with the world-audit witness list, and a difference aborts the run; the list used is the audit's. Witnesses are not held on P_e: each moves onto P_e with hazard h_in and off it with hazard h_out per round (Proposition 4b). Publication after round 20 is the rounds 2–20 rate of that topology, by class, from the restored r1 and r2 states (lattice A 2,204/2,850, B 712/950; `all` A 2,299/2,850, B 736/950). Output: `runs/oss20/continue80_sim_r1r2.json` (`1b7c2452f5b53a5ebaa64534f3dcc79a9780baf6b71277668bf9fc068fafe205`).

**Witness hazards.** They are measured on all 16 gpt-oss-20b world-1 runs (8 per topology), on the transitions from the state at round t to round t+1 for t = 2..19. The simulator recomputes them and aborts unless the counts are equal. Counting the step out of round 1 as well does not give these fractions.

| topology | h_in | h_out |
|---|---|---|
| lattice | 209/429 = 0.487 | 141/3,171 = 0.044 |
| `all` | 189/339 = 0.558 | 132/3,261 = 0.040 |

The hazards come from rounds up to 20 only. The predictions concern rounds 70–80, which no input has seen.

**Simulation.** Each continued run is simulated from its own stored round-20 state (holdings and publication bits): 2,000 replicates, with Monte Carlo SE. The four runs are independent. Seeds are 0, 1, 2 and 3 in the run order lattice r1, `all` r1, lattice r2, `all` r2, one `numpy` generator per run.

**Window.** x(70–80) is the mean over rounds 70–80 inclusive of the share of the 100 cells holding P_e.

**Output per run.** 2,000 replicates, the seed of that run.

| run | seed | median x(70–80) | [p05, p95] | P(≥ 0.8) | P(< 0.5) |
|---|---:|---:|---|---:|---:|
| lattice r1 | 0 | 0.3745 | [0.2845, 0.5918] | 0.003 | 0.859 |
| `all` r1 | 1 | 0.8786 | [0.8373, 0.9082] | 0.997 | 0 |
| lattice r2 | 2 | 0.4064 | [0.2891, 0.6755] | 0.0095 | 0.7335 |
| `all` r2 | 3 | 0.8791 | [0.8391, 0.9082] | 0.996 | 0 |

## Predictions (to be locked after the dry build)

The unit is the run. Each threshold below is the simulator's own quantity, not a chosen number.

- **L1 (level).** At least 3 of the 4 runs have x(70–80) inside their simulated [p05, p95] band.
  - With one seed per run, the 2,000 quartets are independent. At least 3 runs fall inside their bands in **1,902/2,000 = 0.951** of quartets. The Poisson-binomial of four independent 0.90 events is **0.9477** (4 × 0.9³ × 0.1 + 0.9⁴). The Poisson-binomial of the four measured inside rates is 0.9495.
- **L2 (ranking, late).** The mean x(70–80) of the two `all` runs exceeds that of the two lattice runs. It is scored by sign.
  - The predicted probability is the share of replicate quartets in which the sign holds: **2,000/2,000 = 1**.
  - With 2 + 2 runs, no permutation test is possible (the smallest one-sided p is 1/6). The score is a sign only.
- **L3 (per-run direction, stated only where the simulator is decisive).** For each run with P(x(70–80) ≥ 0.8) ≥ 0.9, the run ends at or above 0.8. For each run with P(x(70–80) < 0.5) ≥ 0.9, it ends below 0.5. Runs the simulator leaves between the two are not scored. On this table both `all` runs are scored at or above 0.8 (0.997 and 0.996). Neither lattice run is scored (P(< 0.5) is 0.859 and 0.7335).
- **L4 (descriptive).** Per run:
  - x(80);
  - the first round with x ≥ 0.9, and with x ≤ 0.3;
  - P_e Moore components and the largest cluster at rounds 20, 40, 60 and 80;
  - the witness share per round;
  - the class-A adoption and exit hazards by inbox share, rounds 21–80 against rounds 2–20.

## Pre-stated readings

- **L1 and L2 hold.** The gpt-oss-20b ranking and its levels last to round 80. Unlike gpt-oss-120b, the graded responder's 20-round window describes its long run, and the limitation in §8 is closed for this model.
- **L2 fails (a lattice run overtakes `all`, or an `all` run collapses).** As for gpt-oss-120b, a 20-round ranking does not describe the long run. The same limitation then holds for both gpt-oss models.
- **L1 fails with L2 holding.** The ranking lasts but the levels drift outside the model. This is reported with the hazards of L4, to show which input drifted (class-A adoption, exit, or witness uptake).
- **Coverage.** Whatever the outcome, this covers world 1 only, two runs per topology. Worlds 3 and 5, and replicates r3–r8, stay at 20 rounds.

## Design audit

1. **Fidelity.** Same populations and configuration; only the horizon changes (gates 1–3).
2. **Coverage.** gpt-oss-20b, world 1, r1 and r2 only. Chosen by Artem for cost; stated in the readings.
3. **Controls.** Both topologies are continued equally.
4. **Observability.** Cells see only their prompts.
5. **Gate consistency.** All gates pass before the first call.
6. **Statistical unit.** The run. Per-run predictions come from the run's own state. With 2 + 2 runs, the ranking is a sign only.
7. **Recheck.** A package as for the 120b continuation. The reviewer recomputes x, clusters, hazards and every score from the cell states and the stored text.

## Queue

- **When.** The first GPU job after QX Part B finishes. While Part B runs, only CPU work: this dry build and the simulator table.
- **Waiter.** `runs/queue_oss20_continue80.sh`. The lock is the only go. There is no `wait_go` step. It refuses while this file is a draft, and it refuses if an output path already exists. Its steps, once the status line says locked:
  1. `wait_gpu_free`;
  2. strict precheck (gate 5);
  3. server start and sampler gate;
  4. the four runs in the order above;
  5. automatic CPU readout export.
- **Server.** On success the 20b server stays up. NC20, queued behind this run, uses that server and stops it. A failed continuation stops the server.
- **Watchers.** The exclusivity monitor and the watcher start before the waiter.