# Amendment — Who Speaks First, gpt-oss-120b and gpt-oss-20b without the channel (world 1)

**Status:** draft v2, 2026-11-28. v1 `9a574f07…` was written at Artem's request at 18:03 so that the gpt-oss-120b arm runs right after QX Part B, while 120b is still served. v2 takes three points of an outside review, judged on their merits:
- NC2's opposite case now compares with the highest parent run, not the lowest;
- the NC1 reading is stated as consistency with the chain under the coverage criterion;
- the uncertainty is named Beta posterior sampling.

Not locked. No call before the lock and Artem's go. `[FILL]` marks a fact the agent fills from stored files before the dry build.

**Parent design:** `AMENDMENT_LIFE_HAIKU55_NOCHANNEL.md` (Claude Haiku 5.5 no-channel arm). This amendment uses the same arm, the same source guard and the same form of prediction.

**Parent runs.**
- gpt-oss-120b: Stage 2, world 1, lattice r1–r4 and `all` r1–r4 (`runs/oss120/stage2/{lattice,all}/r{1–4}/rule_history.json`).
- gpt-oss-20b: world 1, lattice r1–r8 and `all` r1–r8, i.e. r1–r2 plus the six replicates (`runs/model_panel/full/W1-oss20-{lattice,all}/r{1,2}/seed1/rule_history.json` and `runs/oss_replicates/r_oss20/{lattice,all}/r{3–8}/rule_history.json`).

**Labels.**
- **NC120:** gpt-oss-120b · world 1 (P_e `shift_symbols(1);swap(2,3)`, 25 witnesses) · **no channel** (nothing delivered, no publishing) · one example per cell · 100 cells · 20 rounds · replicates r1–r4 · reasoning stored.
- **NC20:** the same for gpt-oss-20b.

## Why

Every gpt-oss population in Who Speaks First ran with the channel. Without a no-channel arm, the topology results say how a model uses the channel, not whether the channel helps at all. Two cases are open:

- **gpt-oss-20b.** Its `all` level (x(10–20) 0.48–0.87) is far above its lattice level (0.29–0.46). Which of the two is a channel effect, and by how much?
- **gpt-oss-120b.** Its two topologies are close at x(10–20) (lattice 0.28–0.41, `all` 0.22–0.54). The question is whether either is above what witnesses reach from their own example alone.

As stated in §4 of the paper, the comparison is between two prompts that differ in the constitution's channel lines and the inbox, not in delivery alone.

## Arm

One arm per model, **NC**: the parent request with the channel off. Without messages topology does not matter, so there is no lattice/`all` split.

**Builder.** The builder of the parent runs, with the no-channel constitution used by the gpt-6-luna DRs, the Qwen3-4B-Thinking DRs_T and the Haiku NC arm:
- `run_life_distributed_phase1.py`: `_WORLD_DIST`, `_SEES_NO`, `_TAIL_JSON_NO`, and no `_PUBLISH`;
- `SimulationV1b(channel=False)`;
- gpt-oss-120b: `oss120_stage2_horizon_gate.build_stage2('lattice')`, then arm DRs and `channel=False`;
- gpt-oss-20b: `run_life_panel_full._build('W1-oss20-lattice')`, then arm DRs and `channel=False`.

**World and epoch.** The same world record (`world_audit.json` by_seed["1"], example sha256 `6d8792a6…`). The epoch pin is the parent's (41 for gpt-oss-120b, 21 for gpt-oss-20b); all 20 rounds are epoch 0. k = 0.

**No seeded sources in any round** (the Haiku NC guard):
- `source_ids_override(())` is kept around every step;
- `source_raw_decision` is replaced by a function that raises;
- every round must have 100 completer calls and an all-false `source_mask`.

**Model, server and decoding.** As in the parent runs:
- gpt-oss-120b: image `lmsysorg/sglang@sha256:06441be3…`, `openai/gpt-oss-120b` at revision `b5c939de…`, context 40,960, memory fraction 0.82, 4 concurrent requests, sampler flashinfer;
- gpt-oss-20b: image `sha256:223b675f…`, `openai/gpt-oss-20b` at revision `6cee5e81…`, memory fraction 0.70, 16 concurrent requests, sampler flashinfer;
- request body, both: temperature 1.0, top_p 1.0, max_tokens 32,768, reasoning_effort medium, schema `life_cell_decision_v2` (strict).
- **Output schema and closing paragraph.** Those of the parent, unchanged. A published `communication` is accepted by the parser and dropped by the channel-off encoder. The memory line from round 2 reads `Previous step: rule='…' published=no.`
- **Runs.** r1–r4 per model, each with a fresh cache and no resume.
- **Stored per call.** The final text, the reasoning, the finish reason and the fields actually sent.
- **Stored per round.** `cell_states.jsonl` in the parent format; inbox_lines must be 0 in every cell-round.

## Prediction (derived before the lock; locked with this file)

**Derivation.** `nc_predict_oss.py` uses the method of the Haiku NC arm, with one change: class-A cells are a chain too, because the gpt-oss models name P_e without a P_e line in their inbox. Each witness and each class-A cell is a two-state chain (on P_e / off P_e). Its rates are measured, per model, on the parent **lattice** runs, rounds 2–20, over cell-rounds whose inbox held **no P_e line**:

| model | class | off→on p | on→off q |
|---|---|---|---|
| gpt-oss-120b | witness | 17/185 | 13/185 |
| gpt-oss-120b | class A | 0/545 | 1/1 |
| gpt-oss-20b | witness | 55/179 | 30/444 |
| gpt-oss-20b | class A | 0/933 | 26/30 |

- **Uncertainty.** 20,000 draws of Beta posterior sampling: each rate is drawn from Beta(k+1, n−k+1), the posterior under a uniform prior. This is not a bootstrap. Cell-rounds within one population are dependent, so these draws may understate the uncertainty of the rates.
- **Round 1.** The round-1 on-P_e count of each class is drawn from the parent runs' round-1 counts, all topologies, because round 1 has no inbox in any run: gpt-oss-120b witnesses 10, 12, 11, 14, 12, 14, 15, 16, class A 0, 0, 0, 0, 0, 0, 0, 0 (lattice r1–r4, then `all` r1–r4); gpt-oss-20b witnesses 15, 13, 8, 8, 10, 16, 15, 9, 14, 14, 9, 16, 14, 15, 18, 16, class A 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1 (lattice r1–r8, then `all` r1–r8).
- **Outcome.** x(10–20) is the mean share on P_e over rounds 10–20.
- **What the band covers.** Parameter and sampling uncertainty only. It excludes structural error: transitions are pooled over cells and rounds, cells of one class are treated as alike, and the no-channel constitution differs from the parent's. The record says so.

**Predictions, per model m ∈ {120b, 20b}.**
- **NC1-m (main).** The mean x(10–20) of the four NC runs lies in the chain's 5–95 % band for a four-run mean: gpt-oss-120b [0.1075, 0.1761], gpt-oss-20b [0.1880, 0.2193]. The single-run band is descriptive: gpt-oss-120b [0.0982, 0.1855], gpt-oss-20b [0.1809, 0.2255].
- **NC2-m (channel effect, stated only where the chain is decisive).** For each topology T of model m, let L_T and U_T be the lowest and the highest observed parent run of T.
  - **If the chain's 95th-percentile single-run x(10–20) is below L_T:** predict that every NC run is below every parent run of T. The score is an exact one-sided permutation, holding at p ≤ 0.05. The smallest p is 1/70 for 120b (4 + 4) and 1/495 for 20b (4 + 8).
  - **If the chain's 5th-percentile single-run x(10–20) is above U_T:** predict that every NC run is above every parent run of T, scored the same way.
  - **Otherwise:** no NC2 prediction for T. The comparison is reported descriptively.

  Which case applies to each (m, T) is fixed when the table is filled, before the lock:

  | model | T | parent x(10–20), L_T … U_T | chain single-run 5–95 % | case | smallest p |
  |---|---|---|---|---|---|
  | gpt-oss-120b | `lattice` | 0.2800 … 0.4118 | [0.0982, 0.1855] | below L_T: every NC run below every parent run | 1/70 |
  | gpt-oss-120b | `all` | 0.2155 … 0.5409 | [0.0982, 0.1855] | below L_T: every NC run below every parent run | 1/70 |
  | gpt-oss-20b | `lattice` | 0.2927 … 0.4636 | [0.1809, 0.2255] | below L_T: every NC run below every parent run | 1/495 |
  | gpt-oss-20b | `all` | 0.4809 … 0.8709 | [0.1809, 0.2255] | below L_T: every NC run below every parent run | 1/495 |

## Readout

- **NC1 held:** without messages, the level of model m is consistent with the chain from its zero-P_e-line lattice rates, under the predefined coverage criterion. This does not show that the chain's mechanism is correct. Where NC2 also holds, the parent topology's level is a channel effect, of size (parent mean − NC mean).
- **NC1 below the band:** without the channel the cells do worse than the chain predicts. Either the lattice zero-line rates already contain a channel effect (for example memory of earlier P_e lines), or the no-channel constitution lowers re-derivation. NC3 separates the two.
- **NC1 above the band:** without the channel the cells do better than the chain predicts.
- **NC2 not held where predicted:** that topology's level is not shown to be a channel effect.

**NC3 (descriptive), per model:**
- off→on and on→off rates in NC, per class, against the parent zero-line rates;
- the round-1 on-P_e count per class against the parent's round-1 counts (the effect of the constitution text alone);
- the class-A share on P_e per round;
- the rules named by witnesses off P_e.

## Dry build (CPU, before the lock)

1. **Round-1 prompts.** All 100 cells against the parent lattice r1 round-1 prompts, per model. The diff may contain only the constitution strings named above and the absent message-slot block. Examples, query, memory line, catalog (as a multiset) and cell header must be equal.
2. **Request body.** Equal to the parent's, schema included.
3. **Stub run of 20 rounds.**
   - `source_mask` all false and 100 completer calls in every round;
   - `source_raw_decision` never called;
   - inbox_lines 0 in every cell-round;
   - a published `communication` accepted and ignored;
   - memory line `published=no`;
   - the readout code computes NC1–NC3.
4. **The chain.** `nc_predict_oss.py` fills the rate table and the bands from the stored parent cell states. The reviewer recomputes them independently before the lock.
5. **Duration.** Projected from the parent runs' per-call times at no-inbox prompt length.

## Order and constraints

- **Order.**
  - **NC120:** runs right after QX Part B, before the server is switched, so gpt-oss-120b stays loaded.
  - **NC20:** runs in the gpt-oss-20b block: integration (QX), then the 20b continuation (WSF), then NC20.
  - Each model's arm has its own go from Artem.
- **Runner and edits.** A new runner file. No running script is edited.
- **Predictions.** They are not changed after any NC call.
- **Page and paper.** A page entry comes only after the reviewer's recheck, with the NC runs in the viewer. In the paper, the result goes to §4 and Limitations, labelled as above.