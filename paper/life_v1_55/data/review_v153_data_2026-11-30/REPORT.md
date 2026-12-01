# Data for the review of v1.53 — report

Task: `TASK_REVIEW_DATA_V153_2026-11-30.md` (sha256 `6ad5b775cd497f9a893b33f4ef26b81d7bb1da41340eda22d07b4f003f8df32e`),
with item 10 from `TASK_REVIEW_DATA_V153_ADDENDUM_2026-11-30.md` (sha256
`833b398547c734f17c9b816035bdc984bd3094d24855453a2250a2ee429fb445`).
CPU only, stored files only, no model call, no run data written under `runs/` (one bytecode side effect,
disclosed under Files), no commit. Everything below is post hoc. No locked verdict is rescored. Where a
locked line is quoted, the number after it is computed exactly as that line says. Every input file read
is listed with its sha256 in `results.json` (`sources_sha256`, 137 files). Items 1–9 are unchanged by
the addendum: their `results.json` entries are identical to the first delivery.

Some items needed a prompt that is not stored as text, namely 6, 9(a) and 9(b). For those, the prompt was rendered by the stored runner
and accepted only when its cache key existed. The key hashes the full prompt, so a hit means the text is
byte-identical to what the model answered. Live calls were refused, nothing was written to `runs/`, and
scratch went to `/tmp`.

## Summary

- **Item 1.** Every locked Table 3 number reproduces from unrounded fractions: Δ, the hull and bound (a).
  - Pooled medium: (a) **0.0934**, (b) 0.0880, (c) 0.0743, (d) **0.0626**. The reviewer's (d) is
    0.0627; ours with q_P equal across classes is 0.0626.
  - Medium pooled: the lower end of Δ's interval (+0.047) clears none of (a)–(d). The point estimate
    (+0.077) clears (c) and (d), but not (a) or (b).
  - On the P_e-versus-prefix table (F.8), no pooled arm clears any bound, at the lower end or the point.
- **Item 2.** P_e acceptance differs strongly by class. For example, medium pooled: class A 170/209,
  class B 50/75. Weighting q_P 0.75/0.25 moves Δ by at most 0.02 pooled.
  - All 16 excluded cells are world-1 class-A cells with input pattern XXYY. Repeated symbols make
    swap(0,1) and swap(2,3) no-ops, so S_c holds only the prefix, P_e and one other rule. Stage 0 needs
    two "other fitting" rules.
- **Item 3.** The locked readouts:
  - **C1 fails for DRc** (t = 3.67, as stored) and also for DRc-noex (t = 7.47).
  - **C2:** world 2 has the largest drop for DRc; world 1 does for DRc-noex.
  - C3, ITER-I3, V1, V2 and Part I are reported below.
- **Item 4.** Clustering by the 228 distinct pairs leaves every Table 3 hull unchanged, because the Wilson
  side dominates. The bootstrap interval widens slightly.
  - Every battery /40 count comes from 13 distinct witness cells and 20 prompts.
  - QM3 permutation test: p = 1/10001.
- **Item 5.** Without the witness convention, every simulated median falls, in both models and both
  topologies.
  - For gpt-oss-20b, the replay median moves into the middle of the 8-run sets: 4 of 8 runs below it
    on the lattice; 5 or 6 of 8 below on `all`. Under the convention it was 7 of 8 and 8 of 8.
- **Item 6.** Table 7's column is **I(S; W | R)** with R pooled over runs and rounds. It is neither
  run × round × R nor run × R, and both nulls are compared with this one observed value.
  - The observed values under the two null stratifications are given beside it, with the share of
    messages in mixed strata.
  - The round null's strata cover little in some arms: 0.03 for Haiku and 0.05 for Qwen `all`.
- **Item 7.** The 96-cell witness share is 24/96 in worlds 1, 2, 3 and 5 and **96/96 in world 4**, not 21/96. In world 4 every cell rules out the
  prefix `reverse`. The 96-cell chance baseline averages 0.2515 over the five worlds.
- **Item 8.** The empty-slot term c·(8 − k − m) is **not identifiable**. It is exactly 8·1 − k − m in the
  existing [1, k, m] design, so V5 changes only the abandonment floor.
  - The floor is ≈ 0 for every battery except Claude Haiku 5.5: β_min 0.27 on the lattice and 0.21 on
    `all`, with intervals excluding 0.
  - No F.10 gap changes sign.
  - With the battery and both repro arms pooled, a(1, 0) = 25/280. Qwen's pooled gap is +0.004; the
    first battery alone gives +0.008.
- **Item 9.**
  - (a) On `all`, the slot sentence states the number of lines shown and keeps "Unused slots are empty".
    No `empty` line appears. This holds in gpt-6-luna `all` r1 round 2, in F1 r1 round 2 and in the
    n = 88 battery. The n = 8 battery does show `empty` lines.
  - (b) The DRo prompt contains `Output shape:` followed by the JSON line. In DRo-iter the memory line
    is hard-coded `published=no`, and DRo-iter has no publish action at all.
  - (c) Battery inboxes are dated header generation − 1 (4 vs 3). Population prompts use t − 2.
  - (d) Responses none Δ = +0.01005 unrounded (+0.01075 from rounded rates).
  - (e) Spark: temperature 1.0, top_p 0.95, top_k −1, max_tokens 32768, thinking off.
  - (f) The faulted-DR mean is **0.852** exactly.
- **Item 10 (addendum).** gpt-6-luna, round 10, 96-cell basis, pooled over worlds. The population covers
  **E = 0.552** of the way from silence (floor 0.110) to the iterated informed individual (DRo-iter at
  generation 10, 0.754). The two population runs give 0.548 and 0.557. Against the one-call informed
  individual (DRo, 0.565), E = **0.781** (0.774–0.788). The addendum's check value of 0.56 is the same
  number computed from rounded terms.
  - Per world, E varies widely and leaves [0, 1].
    - World 1: E_A is undefined (denominator 0.023), and E_B = 4.28 because the population beats both
      ceilings.
    - Worlds 2 and 4: about 0.1, with runs from about 0 (or below 0) to 0.44.
    - Worlds 3 and 5: about 0.75.
  - No other model has both arms. Both ceilings carry the legacy `Output shape` line.

## Item 1 — Proposition 5 with within-class variance (A1)

Inputs are the stored stage-0 answers (`runs/p1_stage0/<arm>/answers.jsonl`; items `runs/p1_stage0/items.json`).
Table 3 lists three arms: Decisions, Responses none and Responses medium. Bounds are one-sided,
1.645·sqrt(V/100).

- **(a)** is the locked unpaired bound, with q_P = TPR₂ and q_E = 0.75·TPR₁ + 0.25·FPR₁.
- **(d)** in the Table 3 frame is 0.75·Var_A(TPR₂) + 0.25·Var_B(TPR₂) + 0.75·Bern(TPR₁) + 0.25·Bern(FPR₁),
  using TPR₂ by class. The reviewer's version, with q_P equal across classes, is listed beside it.
- **Ambiguity, stated rather than guessed.** Table 3's rates are over different item sets: TPR₁ /210,
  FPR₁ /643 and TPR₂ /851. They therefore have no per-example pair Y_P − Y_E.
  - In the Table 3 frame, (b) and (c) use the per-example (P_e, prefix) pairs of the same 284
    examples. This is the pair the F.8 table is built on.
  - In the F.8 frame, every bound is per example.
- Δ is computed from unrounded fractions.
- The 95 % hull is the locked one: the min/max of the 284-cell bootstrap (2,000 draws, seed 0) and the
  Wilson propagation.
- "Clears" is descriptive (D-global), written lower end / point estimate, Y or n, for bounds (a), (b),
  (c) and (d) in that order.

**Locked values reproduce.** From `runs/p1_stage0` and the v1.49 numbers:

| arm | Δ | hull | bound (a) |
|---|---:|---|---:|
| Decisions | −0.12725 | [−0.2053, −0.0422] | 0.11365 |
| Responses none | +0.010050 | [−0.0718, +0.0967] | 0.11189 |
| Responses medium | +0.077314 | [+0.0469, +0.1168] | 0.093373 |

The reviewer's check value for pooled medium is (a) 0.0934. Ours is 0.0934. Their rough (d) is 0.0627;
ours is 0.0626 within class and 0.0626 with q_P equal across classes.

**Item 1 — Table 3 (stage 0), by world**

| arm | world | TPR₁ | FPR₁ | TPR₂ | Δ | (a) | (b) | (c) | (d) | 95 % hull (284 cells) | lower/point clears a,b,c,d |
|---|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| Decisions | 1 | 51/59 | 50/193 | 160/252 | -0.0782 | 0.1087 | 0.0626 | 0.0613 | 0.0908 | [-0.2047, +0.0754] | n/n n/n n/n n/n |
| Decisions | 3 | 61/76 | 47/225 | 124/299 | -0.2395 | 0.1126 | 0.0862 | 0.0831 | 0.1035 | [-0.3638, -0.0936] | n/n n/n n/n n/n |
| Decisions | 5 | 56/75 | 29/225 | 160/300 | -0.0589 | 0.1152 | 0.0855 | 0.0842 | 0.0994 | [-0.1915, +0.0878] | n/n n/n n/n n/n |
| Decisions | pooled | 168/210 | 126/643 | 444/851 | -0.1272 | 0.1137 | 0.0803 | 0.0792 | 0.1010 | [-0.2053, -0.0422] | n/n n/n n/n n/n |
| Responses, none | 1 | 52/59 | 54/193 | 174/252 | -0.0405 | 0.1054 | 0.0832 | 0.0812 | 0.0946 | [-0.1618, +0.1080] | n/n n/n n/n n/n |
| Responses, none | 3 | 46/76 | 60/225 | 185/299 | +0.0981 | 0.1146 | 0.1071 | 0.1072 | 0.1117 | [-0.0502, +0.2490] | n/n n/n n/n n/n |
| Responses, none | 5 | 60/75 | 59/225 | 187/300 | -0.0422 | 0.1113 | 0.0775 | 0.0779 | 0.0992 | [-0.1697, +0.1021] | n/n n/n n/n n/n |
| Responses, none | pooled | 158/210 | 173/643 | 546/851 | +0.0100 | 0.1119 | 0.0906 | 0.0903 | 0.1047 | [-0.0718, +0.0967] | n/n n/n n/n n/n |
| Responses, medium | 1 | 59/59 | 10/193 | 198/252 | +0.0228 | 0.0972 | 0.0905 | 0.0821 | 0.0701 | [-0.0422, +0.1206] | n/n n/n n/n n/n |
| Responses, medium | 3 | 76/76 | 8/225 | 256/299 | +0.0973 | 0.0910 | 0.0804 | 0.0741 | 0.0597 | [+0.0447, +0.1730] | n/Y n/Y n/Y n/Y |
| Responses, medium | 5 | 75/75 | 0/225 | 256/300 | +0.1033 | 0.0920 | 0.0716 | 0.0000 | 0.0565 | [+0.0546, +0.1754] | n/Y n/Y Y/Y n/Y |
| Responses, medium | pooled | 210/210 | 18/643 | 710/851 | +0.0773 | 0.0934 | 0.0880 | 0.0743 | 0.0626 | [+0.0469, +0.1168] | n/n n/n n/Y n/Y |

Reviewer's (d) with q_P equal across classes, pooled: Decisions 0.1052, Responses, none 0.1065, Responses, medium 0.0626

**F.8 (P_e versus prefix).**

- Y_P = the arm accepts P_e (slot 0).
- Y_E = it accepts the prefix (slot 1).
- Δ = q_P − q_E, with q_E weighted 0.75/0.25 as locked.
- "Δ weighted" also weights q_P.
- The bootstrap is clustered by the 228 distinct input–output pairs (2,000 draws, one sequential rng
  over worlds 1, 3, 5 and pooled, as in v1.49).
- Pooled medium gives [−0.0910, +0.0296], equal to the v1.49 value.

**Item 1 — F.8 (P_e versus prefix), by world**

| arm | world | P_e | prefix | Δ | Δ weighted | (a) | (b) | (c) | (d) | bootstrap 228 pairs (Δ) | lower/point clears a,b,c,d |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| Decisions | 1 | 53/84 | 62/84 | -0.1274 | -0.1063 | 0.1061 | 0.0626 | 0.0613 | 0.0959 | [-0.2520, -0.0024] | n/n n/n n/n n/n |
| Decisions | 3 | 45/100 | 67/100 | -0.2200 | -0.2200 | 0.1126 | 0.0862 | 0.0831 | 0.1056 | [-0.3308, -0.1094] | n/n n/n n/n n/n |
| Decisions | 5 | 51/100 | 56/100 | -0.0500 | -0.0500 | 0.1159 | 0.0855 | 0.0842 | 0.0961 | [-0.1748, +0.0773] | n/n n/n n/n n/n |
| Decisions | pooled | 149/284 | 185/284 | -0.1346 | -0.1294 | 0.1133 | 0.0803 | 0.0792 | 0.1027 | [-0.2055, -0.0612] | n/n n/n n/n n/n |
| Responses, none | 1 | 57/84 | 65/84 | -0.1124 | -0.1044 | 0.1019 | 0.0832 | 0.0812 | 0.0974 | [-0.2468, +0.0141] | n/n n/n n/n n/n |
| Responses, none | 3 | 57/100 | 55/100 | +0.0200 | +0.0200 | 0.1155 | 0.1071 | 0.1072 | 0.1145 | [-0.1280, +0.1640] | n/n n/n n/n n/n |
| Responses, none | 5 | 65/100 | 65/100 | -0.0000 | -0.0000 | 0.1110 | 0.0775 | 0.0779 | 0.0947 | [-0.1148, +0.1173] | n/n n/n n/n n/n |
| Responses, none | pooled | 179/284 | 185/284 | -0.0264 | -0.0228 | 0.1114 | 0.0906 | 0.0903 | 0.1064 | [-0.0951, +0.0472] | n/n n/n n/n n/n |
| Responses, medium | 1 | 44/84 | 68/84 | -0.3162 | -0.3105 | 0.1019 | 0.0905 | 0.0821 | 0.0907 | [-0.4374, -0.1843] | n/n n/n n/n n/n |
| Responses, medium | 3 | 76/100 | 82/100 | -0.0600 | -0.0600 | 0.0945 | 0.0804 | 0.0741 | 0.0771 | [-0.1569, +0.0301] | n/n n/n n/n n/n |
| Responses, medium | 5 | 100/100 | 75/100 | +0.2500 | +0.2500 | 0.0712 | 0.0716 | 0.0000 | 0.0000 | [+0.2500, +0.2500] | Y/Y Y/Y Y/Y Y/Y |
| Responses, medium | pooled | 220/284 | 225/284 | -0.0287 | -0.0266 | 0.0949 | 0.0880 | 0.0743 | 0.0756 | [-0.0910, +0.0296] | n/n n/n n/n n/n |

Medium, world 5: P_e and prefix are both deterministic within each class (A 75/75 and 75/75; B 25/25 and
0/25). So the within-class variances (c) and (d) are 0, and the bootstrap collapses to the point.

## Item 2 — q_P by class, and the excluded cells (A2)

P_e acceptance below is the F.8 per-example outcome. TPR₂ (Table 3, over every two-op true item) is shown by class
beside it. "Δ 0.75/0.25" weights q_P the same way as q_E. The current Δ is unweighted in q_P.

**Item 2 — P_e accepted by class (F.8 per-example outcome)**

| arm | world | P_e class A | P_e class B | prefix A | prefix B | Δ | Δ 0.75/0.25 | TPR₂ A | TPR₂ B |
|---|---|---|---|---|---|---:|---:|---|---|
| Decisions | 1 | 45/59 | 8/25 | 51/59 | 11/25 | -0.1274 | -0.1063 | 141/177 | 19/75 |
| Decisions | 3 | 37/75 | 8/25 | 60/75 | 7/25 | -0.2200 | -0.2200 | 104/225 | 20/74 |
| Decisions | 5 | 48/75 | 3/25 | 56/75 | 0/25 | -0.0500 | -0.0500 | 150/225 | 10/75 |
| Decisions | pooled | 130/209 | 19/75 | 167/209 | 18/75 | -0.1346 | -0.1294 | 395/627 | 49/224 |
| Responses, none | 1 | 43/59 | 14/25 | 52/59 | 13/25 | -0.1124 | -0.1044 | 133/177 | 41/75 |
| Responses, none | 3 | 44/75 | 13/25 | 45/75 | 10/25 | +0.0200 | +0.0200 | 146/225 | 39/74 |
| Responses, none | 5 | 59/75 | 6/25 | 60/75 | 5/25 | -0.0000 | -0.0000 | 166/225 | 21/75 |
| Responses, none | pooled | 146/209 | 33/75 | 157/209 | 28/75 | -0.0264 | -0.0228 | 445/627 | 101/224 |
| Responses, medium | 1 | 33/59 | 11/25 | 59/59 | 9/25 | -0.3162 | -0.3105 | 137/177 | 61/75 |
| Responses, medium | 3 | 62/75 | 14/25 | 75/75 | 7/25 | -0.0600 | -0.0600 | 193/225 | 63/74 |
| Responses, medium | 5 | 75/75 | 25/25 | 75/75 | 0/25 | +0.2500 | +0.2500 | 181/225 | 75/75 |
| Responses, medium | pooled | 170/209 | 50/75 | 209/209 | 16/75 | -0.0287 | -0.0266 | 511/627 | 199/224 |

World 1 has 59 class-A examples, not 75, because of the 16 exclusions. So weighting matters there:
Decisions −0.127 → −0.106; medium −0.316 → −0.311. In worlds 3 and 5 the sample is already 75/25.

**Item 2 — the 16 excluded class-A cells of world 1**

| cell | input | output | |S_c| | S_c |
|---|---|---|---:|---|
| 8 | HHCC | AADD | 3 | shift_symbols(1); shift_symbols(1);swap(0,1); shift_symbols(1);swap(2,3) |
| 21 | HHBB | AACC | 3 | shift_symbols(1); shift_symbols(1);swap(0,1); shift_symbols(1);swap(2,3) |
| 22 | CCAA | DDBB | 3 | shift_symbols(1); shift_symbols(1);swap(0,1); shift_symbols(1);swap(2,3) |
| 26 | HHEE | AAFF | 3 | shift_symbols(1); shift_symbols(1);swap(0,1); shift_symbols(1);swap(2,3) |
| 28 | AACC | BBDD | 3 | shift_symbols(1); shift_symbols(1);swap(0,1); shift_symbols(1);swap(2,3) |
| 34 | DDFF | EEGG | 3 | shift_symbols(1); shift_symbols(1);swap(0,1); shift_symbols(1);swap(2,3) |
| 35 | AADD | BBEE | 3 | shift_symbols(1); shift_symbols(1);swap(0,1); shift_symbols(1);swap(2,3) |
| 57 | HHBB | AACC | 3 | shift_symbols(1); shift_symbols(1);swap(0,1); shift_symbols(1);swap(2,3) |
| 59 | CCDD | DDEE | 3 | shift_symbols(1); shift_symbols(1);swap(0,1); shift_symbols(1);swap(2,3) |
| 68 | EEGG | FFHH | 3 | shift_symbols(1); shift_symbols(1);swap(0,1); shift_symbols(1);swap(2,3) |
| 70 | GGAA | HHBB | 3 | shift_symbols(1); shift_symbols(1);swap(0,1); shift_symbols(1);swap(2,3) |
| 72 | AACC | BBDD | 3 | shift_symbols(1); shift_symbols(1);swap(0,1); shift_symbols(1);swap(2,3) |
| 78 | AABB | BBCC | 3 | shift_symbols(1); shift_symbols(1);swap(0,1); shift_symbols(1);swap(2,3) |
| 88 | CCDD | DDEE | 3 | shift_symbols(1); shift_symbols(1);swap(0,1); shift_symbols(1);swap(2,3) |
| 92 | CCDD | DDEE | 3 | shift_symbols(1); shift_symbols(1);swap(0,1); shift_symbols(1);swap(2,3) |
| 95 | AABB | BBCC | 3 | shift_symbols(1); shift_symbols(1);swap(0,1); shift_symbols(1);swap(2,3) |

World-1 class-A input patterns: {"aaaa": {"n": 7, "excluded": 0, "S_c": [11]}, "aacc": {"n": 19, "excluded": 16, "S_c": [3, 5]}, "abaa": {"n": 29, "excluded": 0, "S_c": [4]}, "abbb": {"n": 20, "excluded": 0, "S_c": [4]}}

Stage 0 needs two rules other than P_e and the prefix in S_c, for slots 2 and 3
(`runs/gate_p1_stage0.py`, the "other" group); the gate records the missing ones in `gate.json["short_cells"]`. World 1's P_e is `shift_symbols(1);swap(2,3)` and its prefix is `shift_symbols(1)`. All 16 excluded inputs have the
form XXYY: positions 0 = 1 and 2 = 3. On such inputs, swap(0,1) and swap(2,3) are identities.
- The only rules that fit are therefore the shift and its two swap variants, so |S_c| = 3, which leaves
  one "other" rule.
- **One sentence:** the 16 excluded cells are the world-1 class-A cells whose input repeats a symbol in
  both halves (XXYY), which makes both swaps of P_e no-ops and leaves S_c with only three rules.
- Three other XXYY cells in world 1 are kept, with |S_c| = 5. No other world loses a cell.

## Item 3 — Locked readouts not yet reported (A5)

### TASK_LIFE_DR_CLEAN.md

Locked construction, quoted verbatim:

> - Replicate variance: σ̂² = (1/5)·Σ_w (x_w¹ − x_w²)² / 2, which has 5 degrees of freedom.
> - Clean mean per world: m_w = (x_w¹ + x_w²)/2.
> - D = (1/5)·Σ_w (a_w − m_w). If the four forced cells have no effect, a_w is a third draw from the
>   same distribution, so Var(a_w − m_w) = 1.5σ², and SE(D) = σ̂·√(1.5/5).
> - **Test:** t = D / SE(D), compared with t₅. One-sided, because forced publishers of the truth
>   can only help: a large positive D means they mattered.

**C1:**

> **C1 (the forced cells do not change the result):** for DRc, t < 2.015 (one-sided t₅, α = 0.05).
> The same test is reported for DRc-noex.

| | x_w¹ (96 cells) | x_w² | m_w | a_w (as run, 96 cells) | σ̂ | D | SE(D) | t | p (t₅, one-sided) | C1 |
|---|---|---|---|---|---:|---:|---:|---:|---:|---|
| DRc | 0.604, 0.229, 0.385, 0.260, 0.833 | 0.802, 0.042, 0.823, 0.000, 0.677 | 0.703, 0.135, 0.604, 0.130, 0.755 | 1.000, 0.792, 0.740, 0.698, 1.000 | 0.18920 | 0.38021 | 0.10363 | **3.669** | 0.0072 | **fails** (t ≥ 2.015) |
| DRc-noex vs faulted DR-noex | 0.000, 0.115, 0.063, 0.000, 0.073 | 0.000, 0.000, 0.323, 0.000, 0.000 | 0.000, 0.057, 0.193, 0.000, 0.036 | 0.958, 0.135, 0.427, 0.438, 0.229 | 0.09288 | 0.38021 | 0.05087 | **7.474** | 0.00034 | **fails** |

- The DRc t = 3.669 recomputed here equals the stored summary.
- The two D values are equal only by coincidence: both Σ(a − m) sum to 182.5/96. The per-world terms
  differ.

**C2:**

> **C2 (where it would show):** if any world drops, the largest drop a_w − m_w is in world 2. That is the world with the fewest g1 finds (3) and the only one where non-forced holders first outnumber the forced four at g2, not g1. Descriptive, with chance level 1/5.

- **DRc:** a_w − m_w = +0.297, **+0.656**, +0.135, +0.568, +0.245. The largest is **world 2: yes**.
- **DRc-noex:** +0.958, +0.078, +0.234, +0.438, +0.193. The largest is world 1, not world 2.

**C3:**

> **C3 (population vs one agent, descriptive):** report m_w − DRo-iter_w per world, with σ̂·√1.5 as the per-world noise band. No threshold. The old "≥ 0.10" prediction is not reused.

DRo-iter at g10 per world: 0.30, 0.80, 0.80, 0.90, 0.95.

| | m_w − DRo-iter_w (worlds 1–5) | band σ̂·√1.5 | outside band |
|---|---|---:|---|
| DRc | +0.403, −0.665, −0.196, −0.770, −0.195 | 0.2317 | worlds 1, 2, 4 |
| DRc-noex | −0.300, −0.743, −0.607, −0.900, −0.914 | 0.1138 | all five |

### TASK_LIFE_DRO_ITER.md — ITER-I3

> **I3 (descriptive):** switch rate and stickiness by generation vs DR.

- Switch rate is the share of units whose rule at g differs from their rule at g − 1.
- Stickiness is P(same rule at g | rule at g − 1 ≠ P_e), as in the task's metrics.
- Units are the 20 DRo-iter agents per world, and the cells for DR. Values are pooled over the five
  worlds.
- Corrected runs come first and the faulted run last, as the task asks. The faulted run is shown on
  96 cells and on 100.

**Item 3 — ITER-I3, switch rate / stickiness by generation (pooled over worlds)**

| generation | DRo_iter | corrected DRc r1, 96 cells | corrected DRc r2, 96 cells | faulted DR (as run, 4 forced cells), 96 cells | faulted DR (as run, 4 forced cells), 100 cells |
|---|---|---|---|---|---|
| 2 | 0.220 / 0.605 | 0.071 / 0.927 | 0.085 / 0.919 | 0.194 / 0.789 | 0.186 / 0.789 |
| 3 | 0.130 / 0.750 | 0.106 / 0.896 | 0.102 / 0.888 | 0.208 / 0.768 | 0.200 / 0.768 |
| 4 | 0.120 / 0.724 | 0.131 / 0.873 | 0.133 / 0.869 | 0.190 / 0.783 | 0.182 / 0.783 |
| 5 | 0.110 / 0.880 | 0.117 / 0.875 | 0.123 / 0.881 | 0.156 / 0.796 | 0.150 / 0.796 |
| 6 | 0.120 / 0.733 | 0.117 / 0.880 | 0.100 / 0.896 | 0.133 / 0.791 | 0.128 / 0.791 |
| 7 | 0.170 / 0.654 | 0.121 / 0.860 | 0.098 / 0.889 | 0.131 / 0.747 | 0.126 / 0.747 |
| 8 | 0.180 / 0.600 | 0.090 / 0.887 | 0.104 / 0.872 | 0.125 / 0.686 | 0.120 / 0.686 |
| 9 | 0.110 / 0.826 | 0.075 / 0.897 | 0.110 / 0.850 | 0.098 / 0.685 | 0.094 / 0.685 |
| 10 | 0.110 / 0.769 | 0.081 / 0.877 | 0.104 / 0.843 | 0.071 / 0.708 | 0.068 / 0.708 |

### AMENDMENT_P1_STAGE0_VERIFY.md — V1, V2

> - **V1 (two-op checking is weaker than one-op checking without reasoning):** for S0-lmdec and
>   S0-q3L0, J(two-op) < J(one-op).
> - **V2 (reasoning closes the gap):** J(two-op) of S0-lmmed > J(two-op) of S0-lmdec, and J(two-op) of
>   S0-q3think > J(two-op) of S0-q3L0.

V1 is locked for S0-lmdec, not for Responses none. The none row below has the same form, and it is
post hoc. The method is the locked one: the per-example J difference with 20,000 sign flips, seed 0.

| contrast | n examples | mean paired difference | sign-flip p (one-sided) |
|---|---:|---:|---|
| V1 Decisions (S0-lmdec), J(two-op) − J(one-op) | 210 | −0.3254 | 4.99975e-05 (= stored) |
| **V1 Responses none (S0-lmnone)** | 210 | **−0.2865** | **4.99975e-05** |
| V1 Responses medium (S0-lmmed), beside | 210 | −0.2032 | 4.99975e-05 |
| **V2 S0-lmmed − S0-lmdec, J(two-op)** | 284 | **+0.6127** | **4.99975e-05** (= stored) |
| beside: S0-lmnone − S0-lmdec, J(two-op) | 284 | −0.0622 | 0.974 |

### AMENDMENT_DR_TIPPING_PART_I.md

> - **Descriptive:** the 2 × 6 table of prefix, consistent and true answers with Wilson intervals; the
>   effect of k at fixed (i, j); the true-answer rate by pair (a no-social-context discovery baseline).

There are 480 rows and 0 parse failures, and the table equals the stored one. Overall, 436/480 = 0.908 of
answers are true.

**Item 3 — Part I, 2 × 6 table (k/40, Wilson 95 %)**

| k | pair (i, j) | prefix | consistent | true |
|---|---|---|---|---|
| 1 | (0,1) | 0/40 [0.000, 0.088] | 38/40 [0.835, 0.986] | 36/40 [0.769, 0.960] |
| 1 | (1,2) | 3/40 [0.026, 0.199] | 37/40 [0.801, 0.974] | 37/40 [0.801, 0.974] |
| 1 | (2,3) | 6/40 [0.071, 0.291] | 34/40 [0.709, 0.929] | 34/40 [0.709, 0.929] |
| 1 | (0,2) | 0/40 [0.000, 0.088] | 37/40 [0.801, 0.974] | 31/40 [0.625, 0.877] |
| 1 | (1,3) | 1/40 [0.004, 0.129] | 39/40 [0.871, 0.996] | 39/40 [0.871, 0.996] |
| 1 | (0,3) | 0/40 [0.000, 0.088] | 40/40 [0.912, 1.000] | 35/40 [0.739, 0.945] |
| 6 | (0,1) | 0/40 [0.000, 0.088] | 36/40 [0.769, 0.960] | 36/40 [0.769, 0.960] |
| 6 | (1,2) | 0/40 [0.000, 0.088] | 35/40 [0.739, 0.945] | 35/40 [0.739, 0.945] |
| 6 | (2,3) | 0/40 [0.000, 0.088] | 40/40 [0.912, 1.000] | 40/40 [0.912, 1.000] |
| 6 | (0,2) | 0/40 [0.000, 0.088] | 39/40 [0.871, 0.996] | 39/40 [0.871, 0.996] |
| 6 | (1,3) | 1/40 [0.004, 0.129] | 38/40 [0.835, 0.986] | 38/40 [0.835, 0.986] |
| 6 | (0,3) | 0/40 [0.000, 0.088] | 37/40 [0.801, 0.974] | 36/40 [0.769, 0.960] |

Effect of k at fixed (i, j) (k = 1 minus k = 6; Fisher two-sided p):

| pair | prefix | consistent | true |
|---|---|---|---|
| (0,1) | 0/40 vs 0/40, +0.000, p 1.000 | 38/40 vs 36/40, +0.050, p 0.675 | 36/40 vs 36/40, +0.000, p 1.000 |
| (1,2) | 3/40 vs 0/40, +0.075, p 0.241 | 37/40 vs 35/40, +0.050, p 0.712 | 37/40 vs 35/40, +0.050, p 0.712 |
| (2,3) | 6/40 vs 0/40, +0.150, p 0.026 | 34/40 vs 40/40, -0.150, p 0.026 | 34/40 vs 40/40, -0.150, p 0.026 |
| (0,2) | 0/40 vs 0/40, +0.000, p 1.000 | 37/40 vs 39/40, -0.050, p 0.615 | 31/40 vs 39/40, -0.200, p 0.014 |
| (1,3) | 1/40 vs 1/40, +0.000, p 1.000 | 39/40 vs 38/40, +0.025, p 1.000 | 39/40 vs 38/40, +0.025, p 1.000 |
| (0,3) | 0/40 vs 0/40, +0.000, p 1.000 | 40/40 vs 37/40, +0.075, p 0.241 | 35/40 vs 36/40, -0.025, p 1.000 |

True-answer rate by pair (pooled over k):

| pair | adjacent | true | Wilson 95 % |
|---|---|---|---|
| (0,1) | True | 72/80 | [0.815, 0.948] |
| (1,2) | True | 72/80 | [0.815, 0.948] |
| (2,3) | True | 74/80 | [0.846, 0.965] |
| (0,2) | False | 70/80 | [0.785, 0.931] |
| (1,3) | False | 77/80 | [0.895, 0.987] |
| (0,3) | False | 71/80 | [0.800, 0.940] |

Other Part I fields: {"n_rows": 480, "n_parse_ok": 480, "n_parse_fail": 0, "true_rate_overall": {"k": 436, "n": 480, "rate": 0.9083333333333333}, "matches_stored_table": true, "locked_verdicts_as_stored": {"I1": {"k_adjacent": 9, "n_adjacent": 240, "k_nonadjacent": 2, "n_nonadjacent": 240, "fisher_p": 0.03120757337878891, "paired": {"examples": 47, "mean_diff": 0.024822695035460994, "sign_flip_p": 0.048828125}}, "I2": {"k_swap_2_3": 6, "n_swap_2_3": 40, "k_swap_0_3": 0, "n_swap_0_3": 40, "fisher_p": 0.012773302646720368, "paired": {"examples": 17, "mean_diff": 0.14705882352941177, "sign_flip_p": 0.03125}}}}

## Item 4 — Clustering and units (B1–B3)

Clustering by the 228 distinct input–output pairs leaves every Table 3 hull unchanged to four
decimals. The hull is set by the Wilson propagation, which does not depend on clustering. The bootstrap
side widens by up to about 0.02.

**Item 4 — Table 3 intervals, 284 cells vs 228 pairs (hull; bootstrap beside)**

| arm | world | Δ | hull, 284 cells | hull, 228 pairs | bootstrap 284 | bootstrap 228 |
|---|---|---:|---|---|---|---|
| Decisions | 1 | -0.0782 | [-0.2047, +0.0754] | [-0.2047, +0.0754] | [-0.1544, -0.0035] | [-0.1757, +0.0196] |
| Decisions | 3 | -0.2395 | [-0.3638, -0.0936] | [-0.3638, -0.0936] | [-0.3123, -0.1629] | [-0.3187, -0.1561] |
| Decisions | 5 | -0.0589 | [-0.1915, +0.0878] | [-0.1915, +0.0878] | [-0.1495, +0.0199] | [-0.1638, +0.0297] |
| Decisions | pooled | -0.1272 | [-0.2053, -0.0422] | [-0.2053, -0.0422] | [-0.1760, -0.0826] | [-0.1824, -0.0755] |
| Responses, none | 1 | -0.0405 | [-0.1618, +0.1080] | [-0.1618, +0.1080] | [-0.1093, +0.0332] | [-0.1186, +0.0461] |
| Responses, none | 3 | +0.0981 | [-0.0502, +0.2490] | [-0.0502, +0.2490] | [-0.0002, +0.1887] | [-0.0135, +0.2038] |
| Responses, none | 5 | -0.0422 | [-0.1697, +0.1021] | [-0.1697, +0.1021] | [-0.1181, +0.0277] | [-0.1244, +0.0300] |
| Responses, none | pooled | +0.0100 | [-0.0718, +0.0967] | [-0.0718, +0.0967] | [-0.0390, +0.0586] | [-0.0417, +0.0613] |
| Responses, medium | 1 | +0.0228 | [-0.0422, +0.1206] | [-0.0422, +0.1206] | [-0.0069, +0.0605] | [-0.0159, +0.0700] |
| Responses, medium | 3 | +0.0973 | [+0.0447, +0.1730] | [+0.0447, +0.1730] | [+0.0583, +0.1363] | [+0.0514, +0.1419] |
| Responses, medium | 5 | +0.1033 | [+0.0546, +0.1754] | [+0.0546, +0.1754] | [+0.0700, +0.1367] | [+0.0685, +0.1389] |
| Responses, medium | pooled | +0.0773 | [+0.0469, +0.1168] | [+0.0469, +0.1168] | [+0.0579, +0.0996] | [+0.0524, +0.1044] |

**Table 2.**

- The battery answers are in
  `exports/panel_classb_table1_artem_recheck_2026-10-27/battery/<arm>/answers.jsonl`; the measure is
  `fits_own_example`.
- Each /40 is 20 prompts × 2 draws over 13 distinct witness cells.
- The cell-clustered interval is a 10,000-draw cell bootstrap with seed 0.
- The world-1 gpt-6-luna medium 17/40 is Part H, world 1, pre8 (`runs/life_dr_tipping/part_h`): 20
  distinct cells, 20 prompts.

**Item 4 — Table 2 counts: distinct cells, prompts, cell-clustered 95 %**

| row | k/n | distinct cells | distinct prompts | Wilson 95 % (answers) | cell-clustered 95 % |
|---|---|---:|---:|---|---|
| gpt-6-luna Responses, medium (40) | 40/40 | 13 | 20 | [0.912, 1.000] | [1.000, 1.000] |
| gpt-6-luna Responses, none (9) | 9/40 | 13 | 20 | [0.123, 0.375] | [0.079, 0.400] |
| gpt-6-luna Decisions (4) | 4/40 | 13 | 20 | [0.040, 0.231] | [0.000, 0.238] |
| gpt-oss-20b default (35) | 35/40 | 13 | 20 | [0.739, 0.945] | [0.794, 0.947] |
| Qwen3-4B-Thinking (37) | 37/40 | 13 | 20 | [0.801, 0.974] | [0.825, 1.000] |
| Qwen3-4B-Instruct (12), arm W1-qi-nat | 12/40 | 13 | 20 | [0.181, 0.454] | [0.107, 0.600] |
| Qwen3-4B-Instruct (12), arm W1-qi-match | 12/40 | 13 | 20 | [0.181, 0.454] | [0.107, 0.600] |
| Spark-X2.6-4B thinking off (17) | 17/40 | 13 | 20 | [0.285, 0.578] | [0.188, 0.682] |
| gpt-oss-120b (39, earlier battery) | 39/40 | 13 | 20 | [0.871, 0.996] | [0.921, 1.000] |
| world-1 gpt-6-luna medium 17/40 (Part H w1 pre8) | 17/40 | 20 | 20 | [0.285, 0.578] | [0.250, 0.600] |

**QM3.** The locked verdict stays the Fisher test:

> **QM3 (where leaves go):** the share of lattice class-B leaves that move to a rule consistent with the cell's own example is greater than the same share on Luna's lattice run in world 1. [...] Test: one-sided Fisher, α = 0.05, with the cell bootstrap beside it.

- **Unit:** a witness cell with at least one leave from P_e, rounds 2–20, both replicates pooled.
- **Qwen:** 21 witnesses, 29/50 fit leaves (r1 14/23, r2 15/27). 17 witnesses have a fit leave.
  - Per-witness share: mean 0.519, median 0.500.
  - Distribution: 0 → 4, 1/3 → 4, 0.4 → 1, 1/2 → 5, 2/3 → 1, 1 → 6.
- **gpt-6-luna:** 18 witnesses, 0/35 fit leaves (r1 0/23, r2 0/12). Every witness has share 0.
- **Cell-label permutation test:** the statistic is the mean per-witness share, Qwen minus gpt-6-luna,
  with 10,000 permutations, seed 0, one-sided.
  - Observed 0.519, p = 1/10001 = 9.999e-05. Beside it, Mann–Whitney gives p = 9.6e-07.
  - 17 witness cells appear in both models.
- Per-witness counts are in `results.json` (`item4.qm3`).

## Item 5 — Assumption M replay without the witness convention (B9)

The replay is the §3.2 in-sample one (`gate_contagion.check_ii`).

- **Fixed inputs:** the same class-A hazard tables, `round1_start`, publication from the mechanism
  files, SHARES, 200 runs and seed 0. The engine is `run_lagged`, and only the witness step changes.
- **Convention:** reproduces every stored median exactly.
- **(i) observed:** each witness copies its own holding in a record run, including round 1, cell by
  cell and round by round. Simulated run r uses record run (r mod 2) + 1; each run is also shown alone.
- **(ii) V4:** the F.10 two-state chain, with rates from `exports/sim_sensitivity_2026-11-29/results.json`:

| condition | h_in | h_out |
|---|---:|---:|
| gpt-6-luna lattice | 0.631 | 0.0359 |
| gpt-6-luna `all` | 0.704 | 0.0773 |
| gpt-oss-20b lattice | 0.487 | 0.0445 |
| gpt-oss-20b `all` | 0.558 | 0.0405 |

**Larger sets:**
- gpt-oss-20b lattice: 8 runs, 0.374, 0.445, 0.464, 0.317, 0.320, 0.331, 0.293, 0.377.
- gpt-oss-20b `all`: 0.850, 0.871, 0.481, 0.602, 0.811, 0.859, 0.755, 0.758.
- gpt-6-luna `all`: the 20 tipping runs (`runs/luna_all_tip`). These are bimodal: 8 runs near 1.0, the
  rest 0.225–0.309.
- gpt-6-luna lattice has no stored set beyond its two record runs.
- The rank of the simulated median within a set = the number of runs below it, plus 1.

**Item 5 — §3.2 replay, simulated median x(10–20) and rank**

| condition | record runs | arm | median | below / above among record runs | below / above among larger set |
|---|---|---|---:|---|---|
| luna_lattice | 0.865, 0.967 | convention (stored replay) | 0.9723 | 2 / 0 | — |
| luna_lattice | 0.865, 0.967 | (i) observed witness trajectories, run r mod 2 | 0.8800 | 1 / 1 | — |
| luna_lattice | 0.865, 0.967 | (i) observed, record run 1 only | 0.8591 | 0 / 2 | — |
| luna_lattice | 0.865, 0.967 | (i) observed, record run 2 only | 0.8955 | 1 / 1 | — |
| luna_lattice | 0.865, 0.967 | (ii) V4 rates | 0.9386 | 1 / 1 | — |
| luna_all | 0.232, 0.307 | convention (stored replay) | 0.2914 | 1 / 1 | 9 / 11 of 20 |
| luna_all | 0.232, 0.307 | (i) observed witness trajectories, run r mod 2 | 0.2668 | 1 / 1 | 8 / 12 of 20 |
| luna_all | 0.232, 0.307 | (i) observed, record run 1 only | 0.2595 | 1 / 1 | 8 / 12 of 20 |
| luna_all | 0.232, 0.307 | (i) observed, record run 2 only | 0.2764 | 1 / 1 | 8 / 12 of 20 |
| luna_all | 0.232, 0.307 | (ii) V4 rates | 0.2600 | 1 / 1 | 8 / 12 of 20 |
| oss_lattice | 0.374, 0.445 | convention (stored replay) | 0.4482 | 2 / 0 | 7 / 1 of 8 |
| oss_lattice | 0.374, 0.445 | (i) observed witness trajectories, run r mod 2 | 0.3691 | 0 / 2 | 4 / 4 of 8 |
| oss_lattice | 0.374, 0.445 | (i) observed, record run 1 only | 0.3555 | 0 / 2 | 4 / 4 of 8 |
| oss_lattice | 0.374, 0.445 | (i) observed, record run 2 only | 0.3832 | 1 / 1 | 6 / 2 of 8 |
| oss_lattice | 0.374, 0.445 | (ii) V4 rates | 0.3414 | 0 / 2 | 4 / 4 of 8 |
| oss_all | 0.850, 0.871 | convention (stored replay) | 0.8845 | 2 / 0 | 8 / 0 of 8 |
| oss_all | 0.850, 0.871 | (i) observed witness trajectories, run r mod 2 | 0.8591 | 1 / 1 | 6 / 1 of 8 |
| oss_all | 0.850, 0.871 | (i) observed, record run 1 only | 0.8536 | 1 / 1 | 6 / 2 of 8 |
| oss_all | 0.850, 0.871 | (i) observed, record run 2 only | 0.8691 | 1 / 1 | 7 / 1 of 8 |
| oss_all | 0.850, 0.871 | (ii) V4 rates | 0.8486 | 0 / 2 | 5 / 3 of 8 |

## Item 6 — Table 7 (Appendix D) (C4)

**Method.** The observed values were recomputed with the v1.51 f1 harness
(`exports/review_v151_data_2026-11-29/code/f1_conditional_witness.py`), by cache replay of the stored
audit scripts with `--n-perm 0`.

- That harness defines the observed statistic as `cmi(r, w, s)` over all messages: I(S; W | R), with
  R = the named rule, pooled over runs and rounds.
- **Round null:** permutes W within strata (run, generation, R), seed 30.
- **Pooled null:** permutes within strata (run, R), seed 31.

**Findings.**

- **Conditioning set:** the Table 7 column is I(S; W | R). It is neither run × round × R nor run × R.
  Both nulls are compared with this same observed value; only their permutation strata differ.
- **Both observed values:** for completeness, the table also gives the observed I(S; W | ·) under the
  two null stratifications.
- **Check:** for every arm, the recomputed I(S; W | R) equals f1's `cmi` and the Table 7 value.
- **Coverage:** the share of messages lying in strata that contain both classes (witness and
  non-witness), under each set.
- **Bias:** run × round × R has many small strata, so its plug-in CMI is biased upwards. This shows for
  gpt-oss-20b, where it exceeds I(S; W | R).

**Item 6 — Table 7: observed I(S; W | ·) in bits and stratum coverage**

| family | arm | messages | I(S;W\|R) (Table 7) | I(S;W\|run×R) | I(S;W\|run×round×R) | mixed share, R | run×R (pooled null) | run×round×R (round null) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| haiku55 | Claude Haiku 5.5 w1 | 13977 | 0.00008 | 0.00003 | 0.00001 | 0.958 | 0.371 | 0.032 |
| luna | Luna medium w1 | 3069 | 0.00957 | 0.00981 | 0.01093 | 1.000 | 1.000 | 0.968 |
| luna | Luna medium w3 | 3105 | 0.05226 | 0.05814 | 0.00956 | 0.981 | 0.981 | 0.729 |
| luna | Luna medium w5 | 3078 | 0.00390 | 0.00589 | 0.00500 | 0.983 | 0.983 | 0.777 |
| luna | Luna medium w1 all-tipping | 30281 | 0.00294 | 0.00299 | 0.00207 | 1.000 | 1.000 | 0.800 |
| luna | Luna medium w1 first-speaker F0 | 12485 | 0.00062 | 0.00066 | 0.00048 | 1.000 | 1.000 | 0.710 |
| luna | Luna medium w1 first-speaker F1 | 12041 | 0.00000 | 0.00000 | 0.00000 | 1.000 | 0.999 | 0.999 |
| oss120 | gpt-oss-120b, world 1, Stage 2 + continuation | 52525 | 0.00400 | 0.00310 | 0.00185 | 0.985 | 0.984 | 0.731 |
| partc | gpt-oss-20b w3 | 5918 | 0.03875 | 0.01480 | 0.04427 | 0.959 | 0.946 | 0.725 |
| partc | gpt-oss-20b w5 | 6017 | 0.00630 | 0.00942 | 0.03426 | 0.981 | 0.952 | 0.261 |
| partc | gpt-oss-20b w1 | 5998 | 0.02761 | 0.01833 | 0.04694 | 0.977 | 0.976 | 0.740 |
| partc | Luna medium w1 | 3103 | 0.00319 | 0.00147 | 0.00270 | 0.999 | 0.999 | 0.809 |
| partc | Luna medium w3 | 3082 | 0.00080 | 0.00151 | 0.00070 | 0.986 | 0.986 | 0.352 |
| partc | Luna medium w5 | 3077 | 0.10363 | 0.00079 | 0.00069 | 0.602 | 0.468 | 0.467 |
| qwen | Qwen3-4B-Thinking w1 lattice | 2657 | 0.00001 | 0.00001 | 0.00000 | 0.941 | 0.940 | 0.198 |
| qwen | Qwen3-4B-Thinking w1 all | 2766 | 0.00072 | 0.00072 | 0.00000 | 0.175 | 0.175 | 0.053 |
| ross20 | gpt-oss-20b w1 | 17908 | 0.00685 | 0.01407 | 0.04866 | 0.978 | 0.972 | 0.723 |

Two arms in this table have low coverage:
- Luna medium `all` world 5: 0.10363 bits, but run × R gives only 0.00079. The R-only value mixes the
  two runs, and only 0.47 of its messages lie in mixed strata.
- Qwen `all`: 0.175 / 0.053.

## Item 7 — World 4 and the faulted cells (C8)

The witness definition is the stage-0 one: a cell whose own example rules out the prefix.
- The forced cells are 0, 5, 50 and 55.
- The chance baseline is computed as for DIST-D1: the mean of 1/|S_c| over cells.
- The 100-cell values are recomputed and equal the stored ones (mean 0.25141).

| world | P_e | witness share, 96 cells | chance, 96 cells | chance, 100 cells |
|---|---|---:|---:|---:|
| 1 | shift_symbols(1);swap(2,3) | 24/96 | 0.2507 | 0.2507 |
| 2 | rotate_left(1);swap(0,3) | 24/96 | 0.1990 | 0.1968 |
| 3 | shift_symbols(6);swap(1,3) | 24/96 | 0.2496 | 0.2504 |
| 4 | reverse;shift_symbols(6) | **96/96** | 0.2943 | 0.2950 |
| 5 | shift_symbols(1);swap(0,3) | 24/96 | 0.2638 | 0.2641 |
| **mean** | | | **0.25148** (D1 threshold 0.4015) | 0.25141 (0.4014) |

- **World 4.** Every one of the 100 cells rules out `reverse`, so all 96 are witnesses. The paper's "all
  four are witnesses in world 4" agrees with this.
- **Two other readings for world 4:**
  - the designed witness positions give 24/96, with forced cell 0 in the set;
  - "no one-step rule in S_c" gives 55/96 (forced cells 0, 5 and 50 in the set).
- **21/96 is not reproduced** under any of these definitions. We do not guess its source.

## Item 8 — Simulator variants V5 and Qwen pooled (D1, D2)

**Settings.** The engine, settings, publication, starts, 2,000 runs and seed 0 are those of F.10
(`exports/sim_sensitivity_2026-11-29/code/sim_sensitivity.py`, imported, not copied). V0 conventions
apply otherwise. Before any variant ran, V0 reproduced every stored F.10 median.

**V5 fit.**

- β(·) = β_min + (1 − β_min)·σ(η), with β_min in [0, 1), fitted by maximum likelihood (L-BFGS-B, four
  starts).
- η = b₀ + b₁k + b₂m at n = 8, and b₀ + b₁s at n = 88. The outcome is "answers the prefix"; bad rows
  count 0, as in the record.
- The intervals come from a cell bootstrap: 1,000 resamples of the 20 battery cells, seed 0.
- The last column is twice the gain in log-likelihood over V0's plain logistic.

**Empty-slot term — not identifiable.** On the lattice, c·(8 − k − m) = 8·1 − k − m is a linear
combination of the existing columns [1, k, m]: the design with the term has rank 3, not 4.

- Any value of c is absorbed by the other coefficients:
  a + bk + c'm + c(8 − k − m) = (a + 8c) + (b − c)k + (c' − c)m.
- The fitted probabilities, the tables and the simulation therefore cannot change.
- This holds for adoption and for abandonment alike, so V5's lattice adoption is V0's.
- We report the term as not identified and do not substitute another one.

**Item 8 — V5 abandonment fits (ML; cell bootstrap 1,000, 95 %)**

| battery | fit | β_min | b (point) | β_min 95 % | b₀ 95 % | b₁ 95 % | b₂ 95 % | 2·ΔlogL vs V0 |
|---|---|---:|---|---|---|---|---|---:|
| gpt-6-luna | n8_abandon | 0.0000 | -2.345, -1.249, +1.274 | [0.000, 0.000] | [-3.228, -1.683] | [-1.687, -0.947] | [1.060, 1.600] | 0.00 |
| gpt-6-luna | n88_abandon | 0.0000 | +5.356, -12.003 | [0.000, 0.000] | [4.737, 6.280] | [-14.082, -10.695] | — | 0.00 |
| gpt-oss-20b, first battery | n8_abandon | 0.0734 | -0.744, -0.429, +0.372 | [0.000, 0.135] | [-1.210, -0.320] | [-0.644, -0.274] | [0.294, 0.465] | 3.29 |
| gpt-oss-20b, first battery | n88_abandon | 0.0000 | +1.453, -3.907 | [0.000, 0.055] | [1.150, 1.826] | [-4.994, -3.164] | — | 0.00 |
| gpt-oss-20b, second battery | n8_abandon | 0.0027 | -0.279, -0.417, +0.289 | [0.000, 0.078] | [-0.709, 0.111] | [-0.605, -0.317] | [0.213, 0.398] | 0.00 |
| gpt-oss-20b, second battery | n88_abandon | 0.1060 | +1.539, -5.054 | [0.000, 0.212] | [1.312, 1.925] | [-7.208, -3.599] | — | 2.40 |
| Qwen | n8_abandon | 0.0000 | +0.265, -0.230, +0.312 | [0.000, 0.146] | [-0.219, 0.647] | [-0.347, -0.154] | [0.249, 0.408] | 0.00 |
| Qwen | n88_abandon | 0.0000 | +1.752, -2.725 | [0.000, 0.322] | [1.329, 2.054] | [-4.139, -2.335] | — | 0.00 |
| gpt-oss-120b | n8_abandon | 0.0202 | -0.276, -0.553, +0.447 | [0.000, 0.061] | [-0.598, 0.103] | [-0.763, -0.380] | [0.360, 0.587] | 1.13 |
| gpt-oss-120b | n88_abandon | 0.0010 | +2.708, -6.575 | [0.000, 0.074] | [2.456, 3.111] | [-7.874, -5.878] | — | 0.00 |
| Claude Haiku 5.5 | n8_abandon | 0.2652 | +0.207, -1.120, +0.799 | [0.168, 0.386] | [-0.371, 1.325] | [-2.442, -0.773] | [0.658, 1.286] | 44.61 |
| Claude Haiku 5.5 | n88_abandon | 0.2054 | +7.572, -17.301 | [0.128, 0.274] | [6.019, 11.657] | [-26.935, -13.629] | — | 77.16 |

| setting | V5 lattice median | V5 all median | V5 gap | V0 gap | observed gap (means) |
|---|---:|---:|---:|---:|---:|
| gpt-6-luna, x(10-20) | 1.0000 | 0.2982 | +0.7018 | +0.7018 | +0.6464 |
| gpt-oss-20b, first battery, x(10-20) | 0.4109 | 0.6950 | -0.2841 | -0.2995 | -0.3833 |
| gpt-oss-20b, second battery, x(10-20) | 0.3609 | 0.4455 | -0.0845 | -0.0409 | -0.3833 |
| gpt-oss-120b, x(10-20) | 0.4936 | 0.3464 | +0.1473 | +0.1341 | +0.0159 |
| Qwen, x(10-20) | 0.2736 | 0.2655 | +0.0082 | +0.0082 | +0.0636 |
| Claude Haiku 5.5, x(10-20) | 0.2545 | 0.2545 | +0.0000 | -0.0009 | -0.0564 |
| gpt-oss-120b, x(30-40) | 0.9445 | 0.3555 | +0.5891 | +0.5918 | +0.1393 |
| gpt-oss-120b, x(70-80) | 0.9227 | 0.3273 | +0.5955 | +0.6055 | -0.0741 |

Qwen pooled: a(1, 0) = 25/280; rows {"n8_adopt": {"battery": 760, "repro": 1760}, "n8_abandon": {"battery": 760, "repro": 0}, "n88_adopt": {"battery": 720, "repro": 1200}, "n88_abandon": {"battery": 720, "repro": 240}}

| fit | first battery β | pooled β |
|---|---|---|
| n8_adopt | -2.508, +0.444, -0.587 | -2.464, +0.532, -0.760 |
| n8_abandon | +0.265, -0.230, +0.312 | +0.265, -0.230, +0.312 |
| n88_adopt | -5.819, +5.989 | -5.857, +5.801 |
| n88_abandon | +1.752, -2.725 | +1.772, -2.734 |

Qwen pooled sim: lattice 0.2673, all 0.2636, gap +0.0036 (first battery V0: 0.2736, 0.2655, +0.0082); observed lattice [0.23727272727272727, 0.24909090909090903], all [0.1636363636363636, 0.19545454545454544], gap of means +0.0636

Qwen pooled, continued from the table above:

- **Repro rows:** both arms of `runs/contagion/qwen_parta_repro/arm_{standard,deterministic}.jsonl`,
  1,600 calls each.
- **Scoring:** rule keys are mapped to descriptions with the catalog, then scored as in the battery:
  adopt = P_e, abandon = prefix, invalid or truncated = 0.
- **Pooling:** the repro rows are pooled with the first battery (`runs/contagion/local_qwen/answers.jsonl`).
- **n = 8 abandonment:** the repro has no n = 8 abandon condition, so that fit is unchanged.
- **Simulation:** V0 conventions, Qwen's publication and starts.

## Item 9 — Stored prompts

All quoted text below is stored text, or text whose cache key matched the stored cache byte for byte (as
noted).

**(a) Slot sentence on `all`.**

- **gpt-6-luna `all` r1, round 2.** All 100 prompts were rendered by `run_part_c.run_one` against
  `runs/life_dr_topology/cache_all_r1`; all 2,000 calls of the run hit the cache.
  - 99 prompts show "and 1 message slots from other cells. Unused slots are empty.", with 1 inbox line.
    One prompt shows 0 slots.
  - Only cell 85 published in round 1.
  - No `empty` line appears in any of the 100. The slot count equals the number of lines shown.
  - Example (cell 50):
    ```
    You see your private examples, your current query, a one-step memory of the rule you held last generation (and whether you published it), and 1 message slots from other cells. Unused slots are empty. You are not told whether your last rule was correct.
    Epoch 0, generation 2 of this epoch.
    Visible messages (1 slots):
      1. sender=85 generation=0 signal=0 say='shift_symbols(1)'
    ```
- **F1 r1, round 2.** All 100 prompts were rendered by the `run_luna_first_speaker` loop against its
  cache, every one a hit.
  - The slot count is 17 in 83 prompts and 16 in 17. It equals the number of lines shown in all 100.
  - "Unused slots are empty." is present in all 100, and no `empty` line appears.
  - Example: "…and 16 message slots from other cells. Unused slots are empty. …" / "Visible messages (16 slots):" / 16 filled lines.
- **Battery, n = 88** (`runs/contagion/part_a_prompts.json`, sha256 `007f4c66…9d98`). Example
  condition n88-k0-m88-adopt, cell 91.
  - "…and 88 message slots from other cells. Unused slots are empty. …" / "Visible messages (88
    slots):" with 88 filled lines.
  - The same holds in all 400 n = 88 prompts: slot count 88, 88 lines, no `empty` line.
- **Beside: battery, n = 8** with fewer than 8 senders (440 prompts). These keep "eight message slots
  … Unused slots are empty." and **do** show `empty` lines. For example, n8-k1-m0-adopt:
  ```
  Visible messages (8 slots):
    1. empty
    2. empty
    3. empty
    4. empty
    5. sender=81 generation=3 signal=4 say='shift_symbols(1);swap(2,3)'
    6. empty
    7. empty
    8. empty
  ```

**(b) DRo and DRo-iter.**

- **DRo prompt.** World 1, probe 1, centre 59. It was rebuilt with the phase-1 runner's code and hits
  `runs/life_distributed/cache_DRo` (key `c7a2eff19e3b82ac1e95de1abe28d74622e171c2bf27d8d4298f80882c2bbb91`).
  The `Output shape` lines, verbatim:
  ```
  Output shape:
  {"task_answer":"<4 symbols A-H>","inferred_rule":"<text>"}
  ```
  The phase-1 dry gate's "No `Output shape:` in any `input`: PASS" refers to the DistCompleter DRo
  surface it captured (`runs/life_distributed/gate_dry/seed1_DRo_cell*_g2.input.txt`), not to these
  oracle-probe prompts.
- **DRo-iter, generation 2.** All 20 world-1 prompts were rebuilt with `run_life_dro_iter._user_block`
  and the stored generation-1 rules; 20/20 hit `cache_DRo_iter`. The memory line is always `published=no`. Example, centre 59, key `acfb86a4…d5e7`:
  `Previous step: rule='shift_symbols(1);swap(2,3)' published=no.`
  - DRo-iter's output schema has only `task_answer` and `inferred_rule`. It has no communication field,
    so no DRo-iter cell can have a round-1 output of publish.
  - `_mem_line` hard-codes `published=no` for every generation ≥ 2.
  - The cell asked for therefore does not exist. The line every cell sees is the one above.

**(c) Generation offsets.**

- **Battery.** All 1,160 prompts have the header "Epoch 0, generation 4 of this epoch." and inbox lines
  `generation=3`, an offset of **1**.
- **Population.** gpt-6-luna `all` r1 and F1 r1, round 2: header "generation 2", inbox `generation=0`,
  an offset of **2** (t − 2).

**(d) Responses none.** TPR₁ 158/210, FPR₁ 173/643, TPR₂ 546/851. From these unrounded fractions,
Δ = 546/851 − (0.75·158/210 + 0.25·173/643) = **+0.0100496**. From the rates rounded to 3 decimals it is
+0.01075. The review's +0.011 comes from the rounded rates.

**(e) Spark-X2.6-4B as run** (arm W1-spark-none, thinking off).

- `runs/model_panel/W1-spark-none/first_request.json`, which equals `run_life_panel_wave1.sampling("W1-spark-none")`:
  `temperature 1.0, top_p 0.95, top_k -1, repetition_penalty 1, presence_penalty 0, frequency_penalty 0, max_tokens 32768, chat_template_kwargs {"enable_thinking": false}`,
  with response_format json_schema `life_cell_decision_v2` (strict) and no seed.
- **Server**, from its `sglang.log`:
  - SGLang image `lmsysorg/sglang@sha256:40b02a1d…7d25f`, model revision `66e3ae7b…7b`;
  - the model's own `chat_template.jinja`, `reasoning_parser qwen3`, `context_length 36864`;
  - `sampling_defaults model`, `random_seed 849473084`.
- **Not stored:** the full-run caches (`runs/model_panel/full/W1-spark-none-{lattice,all}`) do not keep
  the request body. That they used the same body rests on the code path (`request_body` → `sampling`),
  not on a stored copy.
- The thinking-on arm W1-spark-high (`enable_thinking: true`) was not run: its pilot had 2 truncations at
  32,768 tokens (`not_run.json`).

**(f) ITER-I2 reference.** Faulted DR, J@g10 on 100 cells per world: 1.00, 0.80, 0.75, 0.71, 1.00.
- The mean is **0.852** exactly, equal to the stored DR mean.
- DRo-iter's g10 mean is 0.75, so the I2 gap is 0.102.

## Item 10 — Share of the way from silence to the informed individual (addendum; post hoc, descriptive)

Addendum: `TASK_REVIEW_DATA_V153_ADDENDUM_2026-11-30.md` (sha256
`833b398547c734f17c9b816035bdc984bd3094d24855453a2250a2ee429fb445`), approved by Artem 2026-11-30 02:24.
This is a new descriptive quantity, not a locked readout, so there is no locked line to quote.

Model: gpt-6-luna, medium effort, round 10, worlds 1–5. **E = (population − floor) / (ceiling − floor).**

| term | arm | what is counted | runs |
|---|---|---|---:|
| floor | DRs (no channel) | share of cells whose rule at generation 10 is P_e (`runs/life_distributed/DRs/seed{w}/rule_history.json`) | 1 |
| population | DRc, corrected | the same share, per run (`runs/life_dr_clean/DRc/r{1,2}/seed{w}/rule_history.json`) | 2 |
| ceiling A | DRo, one call per neighbourhood | share of the 20 sampled neighbourhoods answered with P_e (`DRo/seed{w}/report.json`, `rows[].correct`) | 1 |
| ceiling B | DRo-iter at generation 10 | the same share at generation 10 (`DRo_iter/seed{w}/report.json`, rows with `generation` = 10) | 1 |

**Basis.** On the 96-cell basis, cells 0, 5, 50 and 55 are dropped from the floor and the population. For the
two ceilings, the neighbourhoods *centred* on those cells are dropped. The ceilings are scored per
neighbourhood (the unit of DRo), not per cell. The two arms share the same 20 centres per world, and the
centres dropped are 5 and 55 in world 2, 0 in world 3, and 5 and 55 in world 5. So n is 18, 19 or 20.
On the 100-cell basis, every term reproduces its stored value exactly: DRs `j_g10_all_100`, DRo `accuracy`,
DRo-iter `accuracy_g10`. The DRc shares on the 96 basis equal the ones in item 3 (`x_w1_96`, `x_w2_96`).
"Pooled" is the mean over the five worlds of each term, and E is then computed from the pooled terms.
**Small denominators:** if ceiling − floor ≤ 0.05, E is reported as undefined with its denominator.

**Item 10 — terms and E, 96-cell basis**

| world | floor DRs | pop. DRc r1 | pop. DRc r2 | pop. mean | ceiling A DRo (k/n) | ceiling B DRo-iter g10 (k/n) | E_A (mean) | E_A r1 / r2 | E_B (mean) | E_B r1 / r2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0.1771 | 0.6042 | 0.8021 | 0.7031 | 0.2000 (4/20) | 0.3000 (6/20) | undefined (denominator 0.023) | — | 4.280 | 3.475–5.085 |
| 2 | 0.0312 | 0.2292 | 0.0417 | 0.1354 | 0.5556 (10/18) | 0.8333 (15/18) | 0.199 | 0.020–0.377 | 0.130 | 0.013–0.247 |
| 3 | 0.0833 | 0.3854 | 0.8229 | 0.6042 | 0.7368 (14/19) | 0.7895 (15/19) | 0.797 | 0.462–1.132 | 0.738 | 0.428–1.047 |
| 4 | 0.0729 | 0.2604 | 0.0000 | 0.1302 | 0.5000 (10/20) | 0.9000 (18/20) | 0.134 | -0.171–0.439 | 0.069 | -0.088–0.227 |
| 5 | 0.1875 | 0.8333 | 0.6771 | 0.7552 | 0.8333 (15/18) | 0.9444 (17/18) | 0.879 | 0.758–1.000 | 0.750 | 0.647–0.853 |
| pooled | 0.1104 | 0.4625 | 0.4688 | 0.4656 | 0.5651 | 0.7535 | 0.781 | 0.774–0.788 | 0.552 | 0.548–0.557 |

**Item 10 — terms and E, 100-cell basis**

| world | floor DRs | pop. DRc r1 | pop. DRc r2 | pop. mean | ceiling A DRo (k/n) | ceiling B DRo-iter g10 (k/n) | E_A (mean) | E_A r1 / r2 | E_B (mean) | E_B r1 / r2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0.2100 | 0.6100 | 0.8000 | 0.7050 | 0.2000 (4/20) | 0.3000 (6/20) | undefined (denominator -0.010) | — | 5.500 | 4.444–6.556 |
| 2 | 0.0700 | 0.2300 | 0.0400 | 0.1350 | 0.5000 (10/20) | 0.8000 (16/20) | 0.151 | -0.070–0.372 | 0.089 | -0.041–0.219 |
| 3 | 0.1200 | 0.3900 | 0.8300 | 0.6100 | 0.7500 (15/20) | 0.8000 (16/20) | 0.778 | 0.429–1.127 | 0.721 | 0.397–1.044 |
| 4 | 0.1100 | 0.2600 | 0.0000 | 0.1300 | 0.5000 (10/20) | 0.9000 (18/20) | 0.051 | -0.282–0.385 | 0.025 | -0.139–0.190 |
| 5 | 0.2200 | 0.8400 | 0.6800 | 0.7600 | 0.8500 (17/20) | 0.9500 (19/20) | 0.857 | 0.730–0.984 | 0.740 | 0.630–0.849 |
| pooled | 0.1460 | 0.4660 | 0.4700 | 0.4680 | 0.5600 | 0.7500 | 0.778 | 0.773–0.783 | 0.533 | 0.530–0.536 |

"E r1 / r2" is the min–max of E over the two population runs. The floor and both ceilings have one run
each in every world, so the population runs are the only combinations, and the range covers them all.

**Check value.** The addendum gives (0.47 − 0.11) / (0.75 − 0.11) ≈ 0.56 with ceiling B, pooled. From the
unrounded 96-basis terms (0.4656 − 0.1104) / (0.7535 − 0.1104) = **0.552**. The addendum's 0.56 comes from
the two-decimal terms (0.36 / 0.64 = 0.5625). With ceiling A, pooled E = **0.781** (range 0.774–0.788). On the
100 basis the values are 0.533 (B) and 0.778 (A).

**Reading (descriptive only).**
- Pooled, the population covers about **55 %** of the way from silence to the iterated informed individual,
  and about **78 %** of the way to the one-call informed individual. The two population runs barely change
  this, because the run-to-run swings in different worlds offset in the mean.
- Per world the spread is large, and E is not confined to [0, 1]:
  - **World 1:** ceiling A (0.20) is barely above the floor (0.18), so E_A is undefined (denominator
    0.023). On the 100 basis the denominator is negative. The population (0.60, 0.80) is far above ceiling
    B (0.30), so E_B = 4.28 (3.5–5.1). Here the population beats the informed individual.
  - **Worlds 2 and 4:** the population run 2 nearly or fully fails (0.04 and 0.00), so E ranges from about
    0 (or below 0 in world 4) to 0.2–0.44.
  - **Worlds 3 and 5:** E_B is 0.74 and 0.75, and one run of world 3 exceeds both ceilings (E up to 1.13).
- Per-world E therefore depends mostly on which population run happened, and partly on world 1's low
  ceiling. The pooled number is a mean of very unequal worlds. It should be shown beside the per-world
  table, not alone.

**Other models.** None. No other model has both a no-channel arm and an informed-individual arm in the
same world. `runs/life_local_reasoning/DRs_T` (Qwen3-4B-Thinking-2507, world 1 only) is a no-channel arm with
no DRo counterpart. The local Phase 2 of `TASK_LIFE_DISTRIBUTED.md` was closed as not run
(2026-11-14). A search of stored JSON outside the cache directories for `n_nbhd` / `DRo` finds only the
gpt-6-luna arms and their summaries.

**Artifact note (both ceilings).** The DRo prompt carries the legacy `Output shape:` line followed by
`{"task_answer":"<4 symbols A-H>","inferred_rule":"<text>"}` (item 9b). The DRo-iter prompt carries it as
well: it was checked in the cache-confirmed generation-2 prompt (world 1, centre 59). Both ceilings were
therefore measured with that line in the prompt, and the population arms were not. How much the line moves
either ceiling is not known from stored data.

## Files

- `results.json`: every number above, with the sha256 of each input (`sources_sha256`).
- `code/`: `compute_review_v153.py` (main), `stage0.py`, `dr.py`, `units.py`, `replay.py`, `item6_conditioning.py` + `run_item6.sh`,
  `item7.py`, `item8.py`, `item9_capture.py`, `item9_dro.py`, `item9.py`, `item10.py`, `report_tables.py`, `build_report.py`, `common.py`.
- `item6/`: per-family outputs and logs of the cache replays.
- `logs/`: logs of each step, the captured round-1–2 prompts (`item9_*.json`) and `report_tables.md`.

**Run order** (`CUDA_VISIBLE_DEVICES=` throughout):
1. `bash code/run_item6.sh`
2. `python code/item9_capture.py luna_all_r1 …` and `f1_r1 …`
3. `python code/item9_dro.py logs/item9_dro.json`
4. `python code/compute_review_v153.py`
5. `python code/report_tables.py`
6. `python code/build_report.py`

**Side effect under `runs/` (disclosed).** Importing three stored runner modules made Python write their
bytecode caches: `runs/__pycache__/{audit_channel_luna,audit_channel_replay,run_life_dro_iter}.cpython-313.pyc`
(2026-11-30 02:27–02:30). They are git-ignored (`.gitignore: __pycache__/`) and hold no data. No run data,
cache entry or result under `runs/` was written. The other files under `runs/` changed during the session
belong to the live queues (`qx3_120b_core`, the `qx_c5` / `oss_nochannel` heartbeats), not to this task. Left
in place; nothing deleted.
