# Amendment — single calls of Qwen3-4B-Instruct-2507 on stored states (candidate student without the reasoning mode)

**Status:** LOCKED 2026-12-21 11:01 ET as v4, after the agent's CPU dry build of v4 (zip 04a959068eeb75753866a3d91d7cd60aca0350f79a9d96c8fa17544f2a4eeaff), checked by the reviewer. No model call before the lock.

**Values fixed at the lock:**
- **δ = 0.025820427728613576**, the median of the 35 split δ values; range 0.019183–0.041298. Computed from Thinking's stored witness calls only (678 states, 5,424 valid decisions, 3,782 inferring P_e), with the dry build's pinned generator and draw order.
  - The reviewer's independent recomputation used another generator (NumPy PCG64, seed 0, on the same 678 states and the same 35 splits). It gave a median of 0.026180 and a range of 0.020280–0.041298, so the generator moves the median by about 0.0004. The pinned value above is the one the scoring code uses.
- **Pins:** Instruct revision cdbee75f17c01a7cc42f958dc650907174af0554; teacher revision 6cee5e81ee83917806bbde320786a8fb61efebee; server image digest sha256:9e148f5ac788e856a06166bd6347a831831eb9fcfab4d1770874823a7c29a1a1; teacher system date 2026-10-22.
- **Swap-eligible states: m = 184.** Calls: Instruct 17,104, teacher 1,104. v2–v4 follow outside reviews (Astra 6.3) of v1–v3. The reviewer reran their synthetic checks and the marker-state checks on the raw rows; all passed. Earlier drafts are kept as `.v1_5cb2f56a.md`, `.v2_f1f835e4.md` and `.v3_65788e0c.md`.

## Label

Single calls, not a population, on stored states from world 1.
- **Model.** Qwen3-4B-Instruct-2507: the same family and size as the current student, Qwen3-4B-Thinking-2507, without a reasoning mode.
- **Input.** One cell's prompt, including its inbox of messages; each message names a rule and carries a signal 0–7.
- **Output.** The cell's decision: inferred rule, publish or stay silent, and signal.
- **Part 2.** The teacher gpt-oss-20b answers the same marker-run states.

## Why

- **Supplied marks in the student's own population.** In the two runs with scripted markers (`AMENDMENT_LIFE_QWEN_MARKERS.md`, LOCKED aac91376…; report 15a52637…), the current student repeated the supplied marks in 3 of 94 round-2 prefix publications. On boards from teacher runs, its single calls repeat them at 59/285; the teacher's at 739/1,244. After publishing the prefix with 4, no cell's next decision was the prefix with 4 (0 of 71), and one was 4 on another rule (1 of 71).
- **Start.** On an empty inbox on the complete graph, the student publishes a nonzero signal on 12/238 of its publications, the teacher on 253/938.
- **Motivating question.** Reinforcement learning on verifiable answers narrows the variety of a model's outputs (Yue et al., 2025). A model of the same family without the reasoning mode may start and repeat more often.
- **What this check can and cannot show.**
  - The two releases differ in post-training details that are not public, and the Instruct card does not say that reinforcement learning was absent. This is a comparison of two models with their recommended decoders. It does not establish the role of any training stage.
  - The teacher is itself a reasoning model and starts often.
  - A model without reasoning may infer the rule less well, so the rule is checked too.

This is the fastest available check: stored prompts, short outputs, no population.

## States

- **S-AB.** The 2,000 stored states of sets A and B, with exactly the prompts in `runs/signal_sim_v3/prompt_cache.json`. Eight Instruct calls per state.
- **S-M.** All 184 round-2 records of the 92 ordinary cells in each of the two marker runs. They are fixed before any filter on a round-2 action, publishers and non-publishers alike.
  - Exposure, checked on the raw rows: run 1, all 92 saw 8 prefix messages with 4; run 2, 90 saw 10 and 2 saw 9 (the two round-1 senders of 4).
  - Prompts are rebuilt by the marker runner's replay, using only what the cell had before acting: its example, its previous rule and publication bit, and its inbox in the original order with sender, generation, rule and signal. Each rebuilt inbox must equal the stored inbox of that cell-round. Stored prompt shas are matched where kept; otherwise the record is marked reconstruction-only.
  - The 94 records whose live Thinking decision published the prefix form a labelled secondary slice. One live Thinking decision per record is kept as the Thinking reference, silence included.
  - **Original draws:** four per state per model.
  - **Swap control:** two more draws per state per model on a matched copy, with signals 4 and 1 exchanged on prefix messages only. Zeros, message order, generation, other rules, memory and the example stay unchanged. Each state's eligibility is fixed in the dry build: 4 must be the unique nonzero mode on the prefix before the swap, and 1 after it.

## Models and settings

- **Part 1: Qwen3-4B-Instruct-2507 on S-AB and S-M.**
  - The revision is pinned at the dry build.
  - Sampling as on the model card: temperature 0.7, top_p 0.8, top_k 20, min_p 0.
  - Response schema and max_tokens as in the student's runs; no reasoning parser; the same server image as the marker runs.
- **Part 2: gpt-oss-20b on S-M (original and swapped).**
  - Settings exactly as in the stored teacher calls, with a spec-check against the stored teacher battery and the teacher's system date recorded in the render manifest.
  - Part 2 runs whatever the result of part 1, and part 1 is reported as soon as it ends.
- **Call count:** S-AB 16,000; S-M original 736 per model; S-M swap at most 368 per model, fewer if some states are ineligible.

## Counts reported for every model and slice

Each model and slice reports, separately for run 1 and run 2 and pooled:
- valid decisions;
- prefix (E) publications;
- nonzero E publications;
- E+4 publications.

The adjacent ratios split a change into three steps:
- publishing E;
- choosing a nonzero signal on E;
- choosing 4 once nonzero.

E+4 per decision is also reported, even where a ratio is undefined. Invalid, truncated and fallback answers are shown separately and excluded.

## Readouts and gates (locked before any model call)

Resampling is the same for every comparison:
- **Draws.** One common draw of state indices across models and all repetitions of a state. S-AB is stratified by set × topology. S-M is sampled within run.
- **Statistic.** In each draw, each model's ratio of summed counts is recomputed and the difference taken.
- **Settings.** 2,000 draws, seed 0, linear percentiles. Undefined draws are reported. States where only one model published are kept.
- **Scope.** Intervals describe variation over states on these boards, not run-to-run reliability.

**(a) Start.** On the 34 empty-inbox complete-graph states of S-AB:
- the share of Instruct publications with a nonzero signal, against Thinking's stored 12/238 on the same states;
- the paired difference, Instruct − Thinking;
- nonzero per decision reported beside it.

Gate (a): the 2.5th percentile of the paired difference is above 0.

**(b) Repeat on the student's own boards.** On all 184 S-M records, original draws: E+4 among E publications, Instruct against the live Thinking decision of each record (3 E+4 in 94 E publications), as a paired difference. E+4 per decision is reported beside it (Thinking 3/184).

Gate (b): the 2.5th percentile of the paired difference is above 0.

**(b′) The archived cell, on common inputs.** This restores v1's readout 3.
- **Input mask, from the inbox alone, before any response is looked at.** Let n be the number of visible E messages, zeros included, and k the number carrying 4. A complete-graph state is eligible if k is 8 or 9, 5k < n, and k is larger than the count of every other nonzero digit on E. The same mask applies to every model, separately on S-AB and on original S-M. Eligible states and coverage are reported.
- **What is reported, for each model:**
  - V, valid decisions, including silence and other rules;
  - P, E publications;
  - K, E+4 publications.

  K/P and K/V are given separately, NA for a zero denominator.
- **Stored references.** On the stored calls, the mask reproduces K/P = 59/285 (Thinking) and 739/1,244 (teacher). These check K/P only; V is new in the dry build.
- **The same mask on S-M (original draws).** Checked on the raw rows: in run 1 all 92 records are eligible; in run 2 the 2 records that saw 9 marks are. The live Thinking reference is K/P 1/50 and K/V 1/92 for run 1, and NA and 0/2 for run 2. The live E publishers stay a secondary slice.

This is descriptive. It separates a difference between models on common inputs from a difference between archived and live boards.

**(c) Rule.**
- **Primary measure:** among all valid S-AB decisions of witness cells (the 25 cells holding examples that separate P_e from the prefix), the share inferring P_e, for Instruct and Thinking (stored), paired by state.
- **Also reported:** P_e publications per witness decision; P_e among publications (stored overall 0.380 teacher, 0.327 Thinking); the same for non-witness cells and by topology.
- **Margin δ, derived from measured noise** (value fixed at the lock, see the status line).
  - **Split δ values.** In the dry build, Thinking's eight stored calls per witness state are split into two halves of four in each of the 35 ways that put call index 0 in the first half. For each split, the 97.5th percentile of the absolute difference between the halves (P_e inferred per valid decision), under the same resampling, gives a split δ.
  - **δ is the median of the 35 split δ values.** The choice of one split can change the gate result, so no single split is used. All 35 values and their range are reported.
  - **Fixed before Instruct is called.** δ depends on Thinking's stored calls only and is written into this file at the lock.
  - **Meaning.** A difference within δ is within Thinking's own split-to-split variation at this sample; it is not a statement that the loss is unimportant for the task.

Gate (c), with Δ = Instruct − Thinking:
- lower 2.5 % bound of Δ strictly above −δ: within tolerance;
- upper 97.5 % bound strictly below −δ: outside tolerance;
- otherwise: inconclusive.

The tolerance a pass would have needed (−1 × the lower bound) is reported beside the result.

**Undefined draws.** A draw with a zero denominator is undefined. Zero hits with a positive denominator are valid. If any draw of a gate's paired difference is undefined, that gate is reported as undefined.

**Candidate criterion.** Instruct is a candidate student only if (a) and (b) pass and (c) is within tolerance. An inconclusive or undefined gate does not qualify the candidate.

**What passing means.** On empty inputs, a higher share of publications carries a nonzero signal. On the two original marker boards, a higher share of prefix publications carries 4. It does not mean more such messages per decision: a model can pass while publishing less. The per-decision readouts stand beside each gate.

Passing also does not show that a population would form a convention; that needs its own amendment. E is the incorrect prefix, so a drop in E publications can come with a better rule choice.

**(d) Teacher on the student's boards (part 2, descriptive).**
- The same counts and ratios for gpt-oss-20b on the 184 records.
- The teacher − Thinking and Instruct − teacher paired differences.

This answers whether the teacher also stops repeating on the student's boards.

**(e) Swap control (descriptive).** For each model, on eligible states, let p(a, d) be the probability per valid decision of publishing E with digit d when a is the marked digit. Report

    D = [p(4, 4) − p(4, 1) + p(1, 1) − p(1, 4)] / 2

with its interval. D measures the net shift between E+4 and E+1 per valid decision toward the displayed digit. A value near zero leaves other responses to the edit open; for example, a digit other than 4 or 1 can change while D = 0.

Reported for each condition, by run and pooled:
- the counts of each E digit 0–7;
- all E publications;
- valid decisions.

Every draw uses the same eligible original states and their swapped partners. Thinking has only the original condition, so D is not compared with Thinking.

**(f) Descriptive table.** Signal-layer parameters for Instruct on S-AB, with the definitions and code of `RECHECK_LIFE_SIGNAL_SIM_v3`.

## Limits

- One model pair, each with its own recommended decoder.
- S-M covers two boards from two runs. Its intervals do not cover other runs.
- Thinking has one live decision per S-M record and three positive actions, so gate (b) is coarse at the low end.
- E is the competing, incorrect prefix. Better matching on E would reinforce a wrong rule in a population. The rule gate guards the true-rule side only.

## Gates before the run

1. **Dry build, no model call, stub server, real path, including server start and removal before DONE.** Show:
   - **Pins and requests:** the revision pin; the full request body except the prompt, for both models; the render manifest, including the teacher system date.
   - **S-AB:** prompts equal to `prompt_cache.json`; 2,000 keys; the 34 empty complete-graph states.
   - **S-M:** the 184 keys; exposure counts (run 1: 92 × 8; run 2: 90 × 10, 2 × 9); a board check (for each digit, the E counts summed over the 92 inboxes equal 91 per ordinary message plus 92 per scripted message, giving 68 and 61 round-1 E publications); the 94-record slice and its intersection with the 8–9-mark exposure (50); rebuilt inboxes equal to the stored ones; prompt sha matches or reconstruction-only flags; the eligible swap states (m) and one original/swapped prompt pair. Applying the swap twice must restore the input, and ties stay ties.
   - **Call counts:** Instruct 16,736 + 2m, teacher 736 + 2m; total 17,472 + 4m, at most 18,208.
   - **Resampling pins:** the generator, stable key order, stratum order, and reuse of the same state draws across models and both versions of the inbox.
   - **Stub coverage:** silence, no E, no nonzero E, missing output, repeated state keys, and the two self-excluded senders.
   - **Readout code on stored calls:** reproduce 12/238, 253/938, 59/285, 739/1,244, 1/50, 2/44, 3/94, 0.380 and 0.327, and the witness denominators. Compute the 35 split δ values and their median.
2. Lock: status LOCKED, the value of δ (median of the 35 split δ values), and pins of the input manifest, scoring code, render manifest, model revisions and seed schedule.
3. Part 1, report; part 2, report.