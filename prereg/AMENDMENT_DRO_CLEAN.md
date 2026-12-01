# Amendment: the informed individual without the earlier output line (DRo-clean, DRo-iter-clean)

Label: gpt-6-luna · medium effort · single agent with the nine examples of one Moore neighbourhood · no channel · worlds 1–5.
Written 2026-12-01 by the reviewer, before any call of this amendment. Go: Artem, 2026-12-01 00:08, "Давай запустим".

## Why

- The informed-individual prompts of the paper, `B3_DRo.txt` (sha256 449c2944cdc4e6b0d226f919ad8b1e3117291da989f9682e5debc16291463c51) and `B3_DRo_iter.txt` (sha256 5eafc7d401474c8a378412326162a01928eea4f389c97568a4f44665d24052cf), contain three lines that the population prompts do not:
  ```
  Output shape:
  {"task_answer":"<4 symbols A-H>","inferred_rule":"<text>"}

  ```
  This block asks for a free-text rule field, while the closing instruction and the strict schema ask for a catalog key.
- Three results in the paper rest on these prompts:
  - DIST-D2 fails (56 % against at least 80 %);
  - CLEAN-C3 is +0.403 in world 1, the claim that the population ends ahead of the individual;
  - the individual is ahead in the other four worlds.
- This amendment reruns both arms with the block removed and nothing else changed, so that the effect of the block can be measured.

## Arms

- **DRo-clean.** One call per probe, the same probes as DRo: 20 per world, 100 calls in all.
- **DRo-iter-clean.** Ten generations per probe with memory of the agent's own previous rule and no feedback, the same probes as DRo-iter: 1,000 calls in all.

Everything except the removed block is identical to the original arms:
- model and effort (gpt-6-luna, Responses API, medium, as the original runner sends them);
- the strict schema;
- the neighbourhoods, probe order, query per generation and catalog order per prompt;
- the memory line;
- the 96-cell / 100-cell bookkeeping of F.14.

As in the original arms, no reasoning text of the closed model is stored.

## Construction check (before the first call)

1. Render every DRo-clean prompt and every generation-1 DRo-iter-clean prompt with the runner, and the same prompts with the original runner. Assert that for each pair the only difference is the deletion of exactly the three lines above: `Output shape:`, the JSON line, and the blank line after it. Assert also that the original renderings are byte-identical to the stored prompts of the original runs where these are stored.
2. Show that the code path that builds generations 2–10 is the original one with only the block removed: a diff of the runner against the original runner.
3. Run the exact launch path, including any setup the imported modules need, on a stub model through at least one full DRo-iter-clean probe (ten generations) into a temporary directory, with network refused.

If all assertions pass, start the calls without waiting. Report the check outputs together with the results.

## Locked tests and predictions

Notation:
- d = DRo-clean;
- i_w = DRo-iter-clean at generation 10 in world w, on the probe basis of F.14;
- m_w = the population term of CLEAN-C3, as locked there;
- m_1 = 0.703 (0.403 + 0.300).

**T1 (effect of the block, primary).**
- Statistic: the pooled share of DRo-clean answers naming P_e, minus the original 0.56.
- Noise band: 2·√(2·0.56·0.44/100) = 0.14.
- Prediction: the difference lies inside the band (no effect). Basis: all 1,100 original answers were catalog keys, so the strict schema overrode the block's format. Any remaining effect would have to come through reading, which is not measured.

**T2 (DIST-D2 under the clean prompt).**
- Statistic: the DRo-clean share against the original threshold, at least 0.80.
- Prediction: fails. This follows from T1: 0.56 + 0.14 < 0.80.

**T3 (CLEAN-C3, world 1, under the clean prompt).**
- Statistic: m_1 − i_1, against the locked band σ̂√1.5 = 0.232.
- Prediction: outside the band, so the population stays ahead (i_1 ≤ 0.47, at most 9 of 20). Basis:
  - the world-1 individual failure in the original run is the prefix `shift_symbols(1)`: 14 of 20 agents end on it, and it fits seven of their nine examples;
  - the measured checking blind spot for `swap(2,3)` is independent of the output block: WR-I2, 6/40 prefix answers for `shift_symbols(1);swap(2,3)` against 0/40 for `shift_symbols(1);swap(0,3)`.

**T4 (descriptive).** For each world, report:
- i_w against the original DRo-iter value, with a two-sided Fisher test and no threshold;
- m_w − i_w against the band 0.232;
- the per-world DRo-clean share;
- the number of agents ending on the prefix.

## How the result enters the paper

- The new arms are added to §4 and Table F.14 as a rerun with the block removed. The original values stay, and the run is labelled post hoc relative to the original comparison, with tests locked by this amendment.
- If T3 holds, the world-1 sentence may drop "descriptive" and cite T3.
- If T3 fails, the Results-at-a-glance clause about world 1 is removed. The Abstract, §1 and §10 follow.
- Either way, DIST-D2 keeps its original verdict, and T2 is reported next to it.

## Run rules

- New output directory. The runner refuses an existing one.
- API only. No GPU use, so this runs alongside NC120.
- `.env` and the key never enter any commit or package.
- If a call fails after retries, the probe is reported as missing. It is not re-drawn.
- Deliverables:
  - calls and answers (without reasoning);
  - the construction-check outputs;
  - T1–T4 computed by a script, with its sha256;
  - a readout.