# Amendment — distillation step 1a: gpt-oss-20b teacher labels on the Life battery grid

**Status:** LOCKED 2026-12-05 by the reviewer. Locked text = draft v2 (`1f4dad88…`) with this status line; v1 (`edd1d8da…`) took no call. The agent's dry build (CPU, no call; report sha256 `1792c89671925155d5bd2b0ddbea166987bb93c45ade2b3377a20a29ab85e581`) was rechecked by the reviewer from the stored answers: the rule table (battery `f02c24ea…` + text rerun `d84a8176…`) and the publish table (text rerun) are equal in every condition (draws, p, τ²); τ² > 0 in 34 (rule) and 25 (publish); K_c ≤ 32 in 11 of 34 and 16 of 25; fallback K = 32; 31,200 new calls (1,000 × 28 + 160 × 20). No call was made before the lock. No call is made before Artem's go. It runs locally on the GPU, on a gpt-oss-20b server block, after the Qwen3-4B T10 battery (`AMENDMENT_LIFE_QWEN_BATTERY_T10.md`) has finished.

**Plan.** `PLAN_DISTILL_LIFE_2026-11-30.md`, draft v2: teacher gpt-oss-20b, generative student Qwen3-4B-Thinking-2507, action-level distillation. This amendment covers step 1a only: the teacher's action distribution in every state of the battery grid. It trains nothing and fixes nothing about training.

**Label.** gpt-oss-20b · Life battery, world 1 · the 20 class-A cells of the stored battery · all 58 battery conditions (29 inbox layouts × memory E for adoption or memory P_e for abandonment):
- lattice form, n = 8, with k lines naming P_e and m naming the prefix;
- complete-graph form, n = 88, with a share of P_e lines.

Nothing passes between agents: each call is one cell with a constructed inbox.

## What a label is

A **state** s is one (cell, condition), so there are 20 × 58 = 1,160 states. Every state has one prompt, byte-identical to the stored battery prompt.

The **action** parsed from a call is a = (rule, publish, signal):
- rule ∈ {P_e, prefix, other};
- publish ∈ {yes, no};
- signal ∈ {0, …, 7}.

The parser is the Life parser of the stored battery. The **label** of a state is the count of each action over its K calls and the stored calls, together with the stored reasoning of every call.

## Design

- **Prompts.** Exactly the stored battery prompts, the same bytes for every model. The dry build re-renders them from the stored records and requires all 1,160 prompt sha256 to match.
- **Model and decoding.** Those of the stored gpt-oss-20b battery and population runs: the same revision, launch spec and chat template, temperature 1.0, top_p 1.0, reasoning effort medium, and the same max tokens.
- **Reuse.** The stored gpt-oss-20b battery calls of each state count toward K, provided the dry build shows that their prompt sha256 and request body (apart from the call index) equal the new ones. The text rerun (paper Appendix C, R1–R3) is reused under the same condition.
- **Stored calls found (dry build).** Both sources match the new request body: `request_body("W1-oss20", …)`, temperature 1.0, top_p 1.0, max_tokens 32,768, reasoning effort medium, no call index and no seed. The keys (condition, cell, draw) match.
  - The battery: `runs/contagion/local_oss/answers.jsonl`, 2,960 rows, sha256 `f02c24eae10687194b16adfc68bce9a4ee904b6cef8166d69ae01a270a934119`.
  - The text rerun: `runs/parta_text_replication/oss20/answers.jsonl`, 2,960 rows, sha256 `d84a817675fc708c398fe60a6914218fd15c42501b1ac6459bb267bf9574ce56`.
  - Each state has 4 stored calls (1,000 states) or 12 (160 states, the eight n = 120 conditions).
  - The stored calls carry no reasoning. They count toward the action labels only. SFT-T uses the new calls, which store reasoning.
- **New calls.** K − (stored calls) per state. The order is interleaved by `sha256("dlg|<prompt_sha256>|<i>")`.
- **Reasoning.** It is stored for every call: SFT-T needs it.
- **Output.** A new directory, `runs/distill/labels_grid_oss20/`. It must not exist at launch. Stored battery directories are read only.

## K, derived before the lock

The labels are used per state, so K must resolve the differences between cells that the teacher actually has within a condition. The derivation runs on the stored gpt-oss-20b battery (and its text rerun), per condition and per action component, for the rule (adopt in E-memory conditions, abandon in P_e-memory conditions) and for publish:

1. Estimate the between-cell variance τ² of the cell-level probability by the beta-binomial method of moments. Floor it at 0.
2. A state's label is shrunk toward its condition mean: p̃ = (K p̂ + λ p̄)/(K + λ), with λ = p̄(1 − p̄)/τ² − 1 (λ = ∞, which means the condition mean, when τ² = 0).
3. **Resolution.** With the beta prior (λp̄, λ(1 − p̄)), whose SD is τ, the posterior SD after K draws is about √(p̄(1 − p̄)/(λ + K + 1)). It is at most τ/2 exactly when K ≥ K_c = 3(λ + 1). K_c is computed per condition, and is infinite when τ² = 0.
4. **K is the smallest value in {8, 12, 16, 24, 32} that is at least K_c in 75 % of the conditions with finite K_c.** If none is (the 75th percentile of K_c exceeds 32), then K = 32. The shrunk labels are used, and the conditions below the τ/2 resolution are listed: in them the labels carry mostly the condition mean.
5. **Pooling.** If fewer than 10 % of conditions have τ² > 0 for the rule, the labels are pooled per condition, and K = 8 per state. This gives 160 calls per condition and an SE of at most 0.04 on the condition mean.
6. **Precision of the estimate.** τ² comes from 2 (or 6) stored draws per cell, plus the text rerun where present, so it is imprecise. The dry build prints a 95 % cell-bootstrap interval for τ² per condition beside the point value. K is chosen from the point values.

The dry build prints τ², λ and the K reached per condition, and the chosen K.

**Dry build values (v2).**
- Prompts: `runs/contagion/part_a_prompts.json`, sha256 `007f4c665d4acc0729b4f7cb6eb5ba7daef54b3d2664ae7eaba4621bb4b39d98`, 1,160 of 1,160 matched.
- τ² > 0 for the rule in 34 of 58 conditions (0.586), so pooling does not apply.
- No K in the set covers 75 % of the finite K_c. At K = 32 the rule is covered in 11 of 34 conditions (0.324) and publish in 16 of 25 (0.640). The fallback gives **K = 32**.
- Below the τ/2 resolution at K = 32: 47 conditions for the rule and 42 for publish. In those conditions a state's label is close to its condition mean.
- The τ² intervals: cell bootstrap, 2,000 resamples, numpy `default_rng(0)`, linear quantile. This fixes the replicate count, which v1 did not.

The signal has 8 values and is not used to choose K. Its per-state counts are recorded and are descriptive.

## Calls

**31,200 new calls**: 1,000 states × 28 and 160 states × 20. No state already has more than 32 stored calls. The stored gpt-oss-20b answers have a median of 834 completion tokens (90th percentile 1,639). The agent reports the wall time from the first hour's rate.

## Measures (descriptive; no test)

Per condition and per state:
- p̂ and p̃ for rule and publish;
- the signal histogram.

Per condition, the label means are compared with the stored gpt-oss-20b battery (S88, M88, R88, E8, the lattice mean of a, β at share 0.30) by the paper's reproducibility rule: 99 % cell bootstrap per measure, Bonferroni over five. This checks that the labels are the teacher the paper measured, not a drifted one. A departure is reported. It stops nothing unless the format gate fails.

## Gates

- **Format.** If unparsed or truncated answers exceed 2 % in any condition block, the run stops and reports. The retry rule is that of the stored battery.
- **Prompt identity.** All 1,160 prompts match the stored sha256.
- **Teacher identity.** The served model and launch spec equal the stored gpt-oss-20b battery's (the spec check of the NC20 runs).
- **Dry build** (CPU, no call):
  1. re-render and match all prompts;
  2. list the reusable stored calls per state, with request-body equality;
  3. derive K as above;
  4. run the exact launch path, including any `setup()` and any import that patches the network, on one stub state with the network refused, through the exact waiter command;
  5. check that every output path is free.

## Limits

- One world, one teacher, the 20 class-A cells of the battery. These are constructed inboxes, not population states: step 1b labels states from the student's own populations.
- The labels estimate the teacher's action distribution from K samples. The divergence axis of the plan is the comparison under that noise.
- A label says which actions follow which prompt. It says nothing about how the teacher computes them.