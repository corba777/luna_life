# Amendment — distillation step 4: the battery of a trained student

**Status:** LOCKED 2026-12-08 by the reviewer. Locked text = draft v3 (`36127d6b…`) with this status line. Drafts: v1 `f0c0f20b…`; v2 `dba3ae4a…` (points from an external review, judged on the merits); v3 (the initiation set, after the v2 dry build found nonzero signals in every battery inbox). The agent's v3 dry build (CPU, no call; report sha256 `50aec4d9e991046cfaf2393da72e5222114ea139efdf41db7676e07549a2e6b4`) found:
- 2,960 battery prompts matched; the request body differs from the T06 control arm only in the model name;
- a zero adapter merged into the base leaves every tensor equal (sha256); the serving launch differs from T06 only in the model path;
- all 58 battery conditions show nonzero signals in the inbox;
- in the 50 initiation states, 2 inboxes show a nonzero signal; on those states the base student published a nonzero signal in 0 of 71 publishing answers and the teacher in 149 of 1,300 (0.115), with agreement 146 of 149;
- reasoning–answer agreement on stored rows: the T06 control 755 of 755, the step-1a teacher 18,345 of 18,524.
No call has been made. It runs once per stage-1 arm of `AMENDMENT_LIFE_DISTILL_TRAIN.md`, right after that arm's training; the first arm is W-SFT+R / A, before the B blocks.

**Plan.** `PLAN_DISTILL_LIFE_2026-11-30.md`, draft v2, step 4: the distilled battery. Predictions for the populations (step 5) are written from these batteries, through the simulator, after they are measured. This step makes none.

**Label.** Qwen3-4B-Thinking-2507 + the arm's adapter (merged), on the Life battery · world 1 · the 20 class-A cells · 58 conditions (29 layouts × adopt/abandon) · one cell per call, nothing passes between agents · temperature 0.6, top_p 0.95, top_k 20 · 2,960 calls per arm; plus the initiation set: the 50 held-back step-1b states × 8 calls = 400 calls per arm.

## References

- **Base student.** The fresh T06 control arm of the T10 battery (`AMENDMENT_LIFE_QWEN_BATTERY_T10.md`). It used the same prompts, the same body and temperature 0.6, with 2,960 calls.
- **Teacher.** The step-1a labels (`RECHECK_LIFE_DISTILL_LABELS_GRID_2026-12-06.md`): 31,200 new gpt-oss-20b calls on the same grid. They reproduced the paper's gpt-oss-20b battery in all five measures. The stored gpt-oss-20b battery is reported beside them.
- None of the 1,160 grid states is in any arm's training data (step-3 gate).

## Calls

- **Prompts.** The battery's 2,960 prompts, the same as the T10 arms: 50 conditions with 2 calls per cell and 8 conditions with 6 calls per cell, over the 20 cells. Prompt sha256 must match `part_a_prompts.json` (`007f4c66…`).
- **Body.** The T06 control arm's request body: temperature 0.6, top_p 0.95, top_k 20, max_tokens 32,768, no seed. The model name is the only difference, and the dry build prints it.
- **Server.**
  - The arm's adapter is merged into the base weights (revision `768f209d…`) in bf16 and saved. The merged weights' sha256 is recorded.
  - They are served with the stored T06 launch (image `223b675f…`, context 40,960, qwen3 reasoning parser, no chat template) at 64 concurrent requests. Only the model path differs.
  - The spec check compares the live server with that launch field by field.
- **Order.** `sha256("dtb|<arm>|<prompt_sha256>|<i>")`. Reasoning is stored for every call.
- **Output.** `runs/distill/battery_<arm>/`, which must not exist at launch.

## Initiation set

- **States.** The 50 step-1b states held back by the step-3 amendment (`sha256("dtr-val|<state_key>")`). They are states from Qwen3-4B-Thinking's own populations, and no arm trains on them. The dry build quotes how many of their inboxes show a nonzero signal.
- **Calls.** 8 per state with the same server and body as the battery, in the order `sha256("dti|<arm>|<state_key>|<i>")`. Output beside the battery's.
- **References on the same states.** The teacher's 32 step-1b calls and the base student's 8 step-2 answers.
- **Measure.** The share of publishing answers with a nonzero signal; and, among them, the share whose reasoning names the value as a signal (the agreement pattern below). The trained − base and trained − teacher differences come with a 99 % bootstrap over the 50 states (2,000 resamples, seed 0). The same four reading words are used, with the "already at the teacher" rule.
- **Why.** Every battery condition shows nonzero signals in the inbox (v2 dry build), so the battery's nonzero share measures copying. The initiation set is where the student's own first nonzero signal can be seen.

## Measures (as in the paper's Section 6.1; all fixed before data)

For each arm, three batteries are set side by side: the trained student, the base student and the teacher.
- **Rule response:**
  - S88 = α(0.60) − α(0.40);
  - M88 = the mean α over shares 0.10–0.30;
  - R88 = β at share 0.30;
  - E8 = a(1, 0) − a(1, 7);
  - the lattice mean of a.
- **Class,** by the locked HL1 rule, quoted by the dry build.
- **Signal** (descriptive):
  - the share of publishing answers with a nonzero signal;
  - the signal by rule (the share carrying 0 or another value, for P_e and for the prefix);
  - the publish rate;
  - **reasoning–answer agreement:** among publishing answers with a nonzero signal v, the share whose reasoning names v as a signal. "Names" means the case-insensitive pattern `signal\D{0,40}\bv\b` or `\bv\b\D{0,40}signal` in the reasoning text. The same share is reported for the base and the teacher. It separates a trained student whose reasoning arrives at the value it writes from one that writes a value its reasoning never mentions.
- **What the battery inboxes carry.** Every condition of `part_a_prompts.json` has inbox lines with nonzero signals (v2 dry build, quoted). The battery's nonzero-signal share is therefore read as copying, not as initiation. Initiation is read on the initiation set.
- **Differences.** Trained − base and trained − teacher for every measure, each with a 99 % paired cell-bootstrap interval (2,000 resamples of the 20 cells, seed 0), as in the step-1a recheck.

**Reading (descriptive, fixed now).** First, for each rule measure, the base − teacher interval is read. If it contains 0, the measure is **already at the teacher**; then only two words apply: **stayed** (the trained − base interval contains 0) or **moved**, with its direction and the trained − teacher interval reported. Otherwise, for each rule measure:
- **moved toward the teacher:** the trained − base interval excludes 0, on the teacher's side of the base;
- **reached the teacher:** additionally, the trained − teacher interval contains 0;
- **did not move:** the trained − base interval contains 0;
- **moved away:** the trained − base interval excludes 0 on the other side.

The same four words are used for the nonzero-signal share, against the teacher's step-1a share. No threshold beyond the intervals is used.

## Gates

- **Format.** Stop when unparsed or truncated answers exceed 2 % of a gate block's calls. The gate blocks are the T10 battery's, quoted by the dry build.
- **Reasoning.** Stop if any of the first 100 rows has empty reasoning.
- **Prompt identity.** All 2,960 prompts match.
- **Model identity.**
  - The merged weights' sha256 equals the one recorded at the merge.
  - The adapter's sha256 equals the one recorded by its training run.
  - The live server equals the T06 launch apart from the model path.
- **Dry build** (CPU, no call):
  1. Match the prompts and print the body difference from the T06 control arm.
  2. Quote the class rule.
  3. Run the merge on a stub adapter (a zero adapter must give weights equal to the base, checked by sha256 per tensor).
  4. Pass a stub through the exact waiter command with the network refused.
  5. Check that the output paths are free.

## Limits

- One world. The battery measures single cells on constructed inboxes. What the populations do is steps 5 and 6.
- The base reference is one fresh run of 2,960 calls. Its run-to-run variation is not measured here; the intervals cover cells, not repeated batteries.
- Several measures on several arms, each with a 99 % interval and no correction for multiplicity. The reading is descriptive. An isolated "moved" among many "stayed" is reported as it falls, not as a finding.
- A trained student's battery says which answers follow which prompts after training. It says nothing about how the model computes them.