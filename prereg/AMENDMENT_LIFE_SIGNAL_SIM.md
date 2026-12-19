# Amendment — a signal layer for the Life simulator, checked on pure populations, then used on mixtures

**Status:** LOCKED 2026-12-19 as v3. v3 follows an outside review of v1 (ChatGPT via Artem, judged on the merits; its nine synthetic checks rerun by the reviewer and passed). v3 applies only if no simulated outcome of v2 had been computed when it reached the agent; otherwise v2 stands as locked and the v3 additions are computed and labelled as post-hoc diagnostics. v2 was locked after the agent's CPU dry build of v1 (zip 02fdbac9c1c15d2039f8f76ec923234fc0ccef5cc496c7a0bd41feaf0a52cdd6: parameters, targets script 3a437cc0… reproducing the targets table, code paths equal to run_lagged on x). One change from v1, made after seeing the parameter values and before any simulated outcome: the copy probability c depends on how many visible messages carry the signal (see the signal layer). CPU only; no model call.

**Why.** The record simulator (V0, `contagion_sim.run_lagged`, c77a4f85…) predicts how a rule spreads from single-cell measurements; it has no signals, so it cannot say when a signal convention forms. The distillation line asks how much initiation a Qwen3-4B-Thinking population needs for a convention to form, and insight T2 (RECHECK_LIFE_DISTILL_INSIGHT_T2_I3_2026-12-19.md, 1406451e…) found that one written statement makes the student publish with signal 1 on every publication, on every rule. Live mixed populations need new serving code and 12–19 h per run (feasibility check, STATE 2026-12-19 12:10). This amendment adds a signal layer to V0, estimated from single calls only, checks it against the observed pure populations, and only then runs mixtures.

**Disclosure.** The observed population targets below were computed by the reviewer from the run data in the Life overview (`docs/life_overview.html`, c7658146…) before this draft. They are used only as checks, never to estimate a parameter.

## Label

Simulated populations of 100 cells, world 1, 10 × 10 torus, lattice (eight neighbours) or complete graph; 20 rounds; what passes between cells: a published message naming a rule and carrying a signal 0–7, visible from the next round, as in the live runs. 200 simulated runs per setting. Models represented: gpt-oss-20b (teacher) and Qwen3-4B-Thinking-2507 (student), each by parameters measured on single calls.

## The signal layer

Each publishing cell attaches a signal to the rule it publishes:

- if a visible message names the same rule with a nonzero signal: with probability c(m) it uses the most common such nonzero signal (ties broken at random), where m is the number of visible messages naming that rule with that signal; otherwise it uses the initiation step below;
- otherwise (initiation step): with probability i (i₀ if the inbox is empty) it uses a nonzero value drawn from the model's distribution v of initiating values, otherwise 0.

Silent cells carry no signal. The rule layer, the publication probability and the witnesses are V0's, unchanged.

## Parameters, from single calls only

Computed by code from the stored step-1b (teacher) and step-2 (student) calls on state sets A and B (no population outcome is used):

- i₀: nonzero publications / publications on states whose inbox is empty; if fewer than 100 such publications, i is used instead and this is reported.
- i: nonzero publications / publications on states whose inbox is not empty and shows no nonzero signal.
- c(m): estimated, separately for m = 1, 2, 3, 4 and m ≥ 5, so that it is the probability of the copy branch rather than the observed match rate (a cell that declines to copy can still hit the visible value by initiating). For each publication j with a non-empty set M_j of tied most-common nonzero values on its own rule, Y_j = 1 if its signal is in M_j, and b_j = i · Σ_{d∈M_j} v_d; c = Σ(Y_j − b_j) / Σ(1 − b_j), clipped to [0, 1] for use, with the observed match rate, the chance term, the denominator, the raw and clipped values reported and clipping flagged. The copy branch picks uniformly among tied values. A bin with fewer than 30 publications is merged with the next lower bin before the simulation, and the merge is reported. Beside it: the nonzero rate in each bin and the value c + (1 − c) · i it implies. (In the v1 dry build the pooled c was 0.476 for gpt-oss-20b and 0.377 for Qwen; a single pooled c cannot represent a cell that sees one such message and a cell that sees eight.)
- v: the distribution of nonzero values among initiating publications.

Each with its count, the number of distinct states, and a 95 % interval from a bootstrap over unique states within set and topology, all paired calls of a state kept together, all parameters refitted together (2,000 draws, seed 0); undefined draws are counted. Inboxes where nonzero signals appear only on other rules are tabulated separately (the layer treats them with i and v). Scope: "single calls only" applies to the signal parameters; the rule layer, publication probabilities and starting states are V0's record inputs, listed by file in the run output. If a parameter has fewer than 30 publications behind it, it is reported as weak and the check below states it.

## Check on pure populations (fixed before any simulation)

Observed in the live runs at round 20 (gpt-oss-20b: 8 complete-graph and 8 lattice runs; Qwen: 2 and 2):

| population | nonzero share of publications | most common nonzero value, share of publications | messages with that value naming P_e | neighbour agreement (lattice) |
|---|---|---|---|---|
| gpt-oss-20b, complete graph | 0.71–0.90 in 7 runs; 0.14 in 1 | ≥ 0.71 in 7 runs; 0.09 in 1 | ≥ 0.97 in the 7 | — |
| gpt-oss-20b, lattice | 0.64–0.79 | 0.14–0.21 | 0.18–0.85 | 0.41–0.64 |
| Qwen, both | 0 in 4 runs | — | — | — |

Neighbour agreement A: the share of nonzero publications whose value is also published by at least one of the cell's eight neighbours in the same round. Its baseline B is the exact expectation of A when the nonzero values are shuffled among the same nonzero sites (formula in the review, REVIEW_LIFE_SIGNAL_SIM_v1.md §3); A, B and A − B are reported for live and simulated lattices as diagnostics.

The simulator passes the check if all of the following hold over its 200 runs per setting:

1. Qwen, both topologies: mean nonzero share at round 20 ≤ 0.05.
2. gpt-oss-20b, complete graph: the share of runs with the most common nonzero value on ≥ 0.5 of publications at round 20 is between 0.5 and 1; and in those runs the mean share of that value's messages naming P_e is ≥ 0.8.
3. gpt-oss-20b, lattice: mean nonzero share at round 20 in [0.54, 0.89]; mean share of the most common nonzero value ≤ 0.35; mean neighbour agreement in [0.31, 0.74].

A criterion that cannot be evaluated (no publications, or no nonzero publication where one is needed) fails. If any criterion fails, the report says which, the mixtures are still run and reported, and they are labelled "simulator not validated"; they are then not used to choose a live run.

## Mixtures (Qwen population, after the check)

All on both topologies, 200 runs each, k cells placed at random positions (seeded per run):

- **M1, P_e markers.** k ∈ {1, 2, 5, 10, 20} cells always name P_e and always publish it with signal 4.
- **M2, any-rule markers (insight T2 statement 3).** k ∈ {1, 2, 5, 10, 20} cells follow Qwen's rule layer, publish with probability 103/112 and always use signal 1.
- **M3, initiation sweep.** All Qwen cells with i = i₀ ∈ {0.004, 0.02, 0.05, 0.10, 0.20, 0.30}; c and v as measured for Qwen (v as the teacher's if Qwen's is weak).
- **M4, one student among teachers.** 99 gpt-oss-20b cells and 1 Qwen cell; reported: the Qwen cell's share of publications that use the most common visible nonzero signal.

Marker cells (M1, M2) keep their identity for all 20 rounds, are drawn without replacement, and their overlap with witnesses is logged; placements are paired across M1 and M2 and across k, and pure Qwen is k = 0. The marker value's share is reported both over all publications and over the ordinary (non-marker) cells' publications.

Reported per setting, at round 20, as means over defined runs with missing counts: nonzero share; dominance (the most common nonzero value's share of publications; 0 when all publications are 0; NA without publications); the share of that value's messages naming P_e (averaged over tied leaders; NA without a leader); the rule-specific gap G₂₀ = max over d = 1–7 of [Pr(d | P_e, published) − Pr(d | prefix, published)], zeros included in each rule's denominator, NA when a rule has no publication, with both denominators and the P_e share of publications; on the lattice, A, B and A − B; the round of the first nonzero publication, and dominance at round 20 among runs where one appeared.

Crossing points, each counted over all 200 runs (undefined runs count as misses), with the full grid shown, including reversals and no crossing; the smallest tested k (M1, M2) and i (M3) is reported only when the condition holds there:
- **dominance**: dominance ≥ 0.5 in at least 100 of 200 runs;
- **convention**: G₂₀ > 0.5 in at least 100 of 200 runs (the separation used in the paper, §6.7);
- **local clustering** (lattice only): A − B ≥ 0.10 in at least 100 of 200 runs.

**Single-exposure diagnostic.** For each model, on archived publications whose inbox shows exactly one nonzero message, on the published rule, with value d, and no other nonzero signal: the observed Pr(signal = d) against the layer's c(1) + (1 − c(1)) · i · v_d, for d = 1 and d = 4 and pooled, with numerator, denominator and distinct states, by topology. Mixture settings that rely on Qwen's response where this support is thin are labelled extrapolations.

**M4** pools the lone student's round-20 publications across runs, with counts: the share that use a value in the tied most-common set on its published rule in the previous round's inbox (when that set is non-empty), and separately the share that use the globally most common value.

## Readings

A pass of the pure check is a retrospective consistency claim; transfer to mixtures is a prediction. With i close to 0, the pure Qwen check passes for any c, so it says little about Qwen's response to markers; the single-exposure diagnostic carries that. The outputs are model outputs, not observations. Their use is to choose whether and how to run a live mixed population (for example a Qwen population in which k cells carry insight T2's statement 3), whose predictions are then locked in its own amendment.

## Limits

- V0 holds the 25 witnesses on P_e from round 2; its known bounds (AMENDMENT_LIFE_DISTILL_POP_WSFT_A.md) carry over.
- The signal layer has three behaviours only (copy the signal of the same rule, initiate, use 0); it ignores the text of messages, a cell's memory of its own last signal, and any copying of a signal seen on a different rule.
- Parameters come from states drawn from earlier populations, not from the rounds being simulated.

## Gates

1. Dry run on CPU (done for v1): the parameters with counts and intervals; a pinned script that reproduces the observed targets table (`signal_sim_targets.py`, 3a437cc0…); one simulated run per pure setting, to check the code paths.
2. Before the check: c(m) by bin with counts and intervals and any merge, printed in the run output.
3. Lock sequence: the runner, the parameter and input manifests (caches, splits, parser, excluded answers, V0 inputs), the scoring code, the targets script and the seed schedule are hashed in the run output before the pure check is scored; then the four pure settings are scored, then all mixture settings are reported, whether or not the check passed.

## Dry-build record (v1)

gpt-oss-20b: i₀ 0.199 [0.174, 0.225] (388/1,955); i 0.109 [0.102, 0.117] (2,706/24,756); pooled c 0.476 (9,185/19,294); v over 1–7: 0.305, 0.114, 0.159, 0.218, 0.119, 0.045, 0.041. Qwen3-4B-Thinking: i₀ 0.045 [0.025, 0.067] (21/467); i 0.0004 [0, 0.0009] (2/5,508); pooled c 0.377 (1,523/4,036); v: 0.095, 0.189, 0.014, 0.554, 0.027, 0.014, 0.108 (148 values). Sets A and B pooled; bootstrap over states, 2,000 draws, seed 0.