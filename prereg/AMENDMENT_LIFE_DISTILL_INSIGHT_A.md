# Amendment — distillation arm "insight" (W-SFT / A with insights in context at generation)

**Status:** LOCKED 2026-12-16, after the agent's dry build of v6 (all 60 I1 requests fit; every runner stubbed on the real path; chain and rescue written, not armed) and the reviewer's review. Text = draft v6 plus this status line and one change made before any call: the I2 filter is a fixed rule applied by code instead of a reviewer's reading, so the chain does not wait for a person between I2 and I3. No call of this arm has been made. Written after the W-SFT+R / A battery and initiation set were read (both did not move; RECHECK_LIFE_DISTILL_BATTERY_WSFT_R_A_2026-12-14.md, be6b2b2d…) and after the training-set diagnosis (the target signal was nonzero in 555 of 7,251 examples, the digit was 0.0125 % of the weighted loss tokens, and in all 555 the kept reasoning named 0 as the signal). It adds a new arm; it changes nothing in the locked arms or in their readings. The 50 held-back states, whose base and W-SFT+R / A initiation results were read before this design, stay out of hint writing, hint selection and training. v2 replaced the plug-in distance by an unbiased D̂² and added the control arm; v3 moved I3 selection to the initiation gap with a joint veto and added the teacher replay; v4 restored this disclosure, reports per-turn initiation beside every PI contrast and fixed the replay implementation; v5 follows the dry build of v4: the teacher replay chose k = 4 (pass rate 0.7195, 1,439 / 2,000, Monte Carlo SE 0.010; split-count sha256 8445d87d…), and the I1 request now shows the last 800 tokens of each reasoning, since none of the 60 requests with full reasoning (18,831–46,369 tokens) left the 32,768-token output reserve inside the 40,960-token context; v6: with that cut the 60 requests are 6,085–8,749 tokens, so the I1 output limit is set from the longest request instead of a fixed 8,192-token input cap (outside reviews by ChatGPT via Artem, judged on the merits; scripts rerun by the reviewer).

## Why this arm

In W-SFT+R / A the student was trained on its own answers. Component R replaced the signal digit with the teacher's, while the reasoning above it still concluded 0. The trained student, writing its own reasoning, reached 0 again; nothing moved.

Insight distillation (Nasvytis et al., arXiv 2612.20352) aims to keep reasoning and answer together: the model answers with natural-language insights in its prompt, and is then fine-tuned on those answers with the insights removed, so that it learns to produce without the insights what it produced with them (a form of context distillation). In that work it beats fine-tuning on the model's own accepted samples generated without insights on 12 of 12 model–task pairs. This arm applies the same idea to the Life student. It asks whether behaviour the student shows with a teacher-derived hint in context (we know it follows an established convention: 0.962 against 0.983 for gpt-oss-20b) can be consolidated into its weights, and whether that includes initiating a signal.

## Label

Student Qwen3-4B-Thinking-2507 (revision 768f209d…), teacher gpt-oss-20b. World 1. State set A (the student's own population states, steps 1b/2). One cell per call; nothing passes between agents in the battery and initiation set. Same serving, sampling (temperature 0.6, top_p 0.95, top_k 20) and answer format as steps 2 and 4.

## Splits

The A states keep the splits of the locked arm: the 50 held-back states (`sha256("dtr-val|<state_key>")`, the initiation set) are never shown to the insight writer, never used to test insights and never trained on. The remaining A states are split once more by `sha256("ins|<state_key>")`: the lowest 30 form the **test states** for insights (I3); the next 60 form the **writing pool** (I1); all others are **harvest states** (I4). Each state is in exactly one group.

## Distance between action distributions

An action is (rule is P_e, rule is the prefix, other) × (publish, silent) × (signal 0, nonzero): 12 cells. For one state, with the teacher's parsed answers (n_T of 32) giving frequencies t̂ and a set of student answers (n_S) giving ŝ, the distance is the unbiased estimate of the squared Euclidean distance between the two distributions:

D̂²(s) = Σ_a [ (ŝ_a − t̂_a)² − ŝ_a(1 − ŝ_a)/(n_S − 1) − t̂_a(1 − t̂_a)/(n_T − 1) ],

defined when n_S ≥ 2 and n_T ≥ 2 (otherwise the state is dropped from that comparison and counted). D̂² can be negative for one state; it is averaged over states, not truncated. Its expectation is Σ_a (s_a − t_a)² for any n_S, n_T, so an answer set of 4 and one of 8 are compared without the small-sample bias of the plug-in distance.

## Steps

**I1 — writing insights (60 calls).** The 20 **writing states** are the 20 states of the writing pool with the largest D̂² between the teacher's step-1b answers and the student's step-2 answers. For each writing state, three calls to the student (temperature 0.6), each shown: the cell's prompt; three teacher answers, drawn from the 32 step-1b calls, and three of the student's own step-2 answers, each drawn with Python `random.Random` seeded by the hex string `sha256("ins-w|<state_key>|<j>")`, j = 0, 1, 2, separately for the teacher's and the student's pools (as in the dry build). Each answer is shown as its final JSON answer preceded by the last 800 tokens (student tokenizer) of its reasoning, marked "[earlier reasoning omitted]" when cut; I1 calls use max_tokens = 31,744 (40,960 minus the longest rendered request, 8,749, rounded down to a multiple of 1,024; above the largest step-2 completion, 20,404), and the runner refuses to post unless every rendered request satisfies its length + 31,744 ≤ 40,960. All other steps keep the step-2 output limit. The request (Appendix A) asks for at most three general statements about how to act in this game that would make the student's answers closer to the reference answers, each at most 40 words, with no reference to cell numbers or the specific inbox. Up to 180 candidate statements.

**I2 — one bank of candidates (1 call).** One student call receives all candidate statements and returns at most 12 distinct statements, merging duplicates, without adding new content (Appendix A). A fixed filter, applied by code, removes a statement if it contains (case-insensitive) `swap(2,3)` or `swap(2, 3)` (the true rule's distinguishing step), or the words cell, round or seed followed by a number, or any number with two or more digits (cell and round numbers; signal values 0–7 are single digits and stay); each removal is listed with the reason. No other editing. The reviewer reads the kept statements afterwards and reports them, without changing the bank.

**I3 — testing each statement alone (at most 12 × 30 × k calls).** Each remaining statement is placed alone in the student's prompt (Appendix A, fixed position and wording) on the 30 test states, k calls each (k = 4, or 8 if the teacher replay below requires it). Two quantities, both computed per state from counts and resampled over states together (paired; 2,000 resamples, seed 0, linear percentile bounds):

- **Initiation gap G** (selection). On the test states whose inbox shows no nonzero signal, r = pooled nonzero publications / pooled publications for each source: the student with the statement, the 8 step-2 answers (base) and the teacher's step-1b answers. G = |r(base) − r(teacher)| − |r(statement) − r(teacher)|; positive means the gap to the teacher shrank. The signed change r(statement) − r(base) is reported beside it. A resample with an undefined rate is counted, and the statement's result is marked unresolved if more than 5 % of resamples (more than 100 of 2,000) are undefined for G or J; otherwise bounds use the defined resamples.
- **Joint gain J** (veto). On all 30 test states, the mean of D̂²(base, teacher) − D̂²(statement, teacher), D̂² as defined above, negative values kept.

A statement is **kept** if the lower 95 % bound of G is above 0 and the upper 95 % bound of J is not below 0 (no resolved damage to the joint action distribution). Kept statements are ranked by G; the **bank** is the top 8 at most. Both G and J, and both bounds, are reported for every statement. If no statement is kept, I4–I6 do not run; the arm reports I1–I3 as "no statement qualified under this screen".

**Teacher replay (sensitivity of I3, CPU, before the lock).** On the 30 test states, 2,000 times: draw k of the teacher's step-1b answers per state without replacement as a stand-in "perfect statement", use the remaining answers as the teacher reference and the 8 step-2 answers as base, and apply the I3 rule above. The pass rate estimates how often a statement that reproduces the teacher exactly would be kept on these states. If the pass rate with k = 4 is below 0.5, I3 uses k = 8 (and the replay is repeated with 8 and reported); if it is below 0.5 with k = 8 too, the design is returned to Artem before the lock. The replay uses no held-back state and no model call. It is run with the scorer used for live candidates (`check_life_insight_i3_v3.py`, sha256 868e6e8ac3170937a0983c5952616739af237ba405e156f20febaed4196057be, or a port of it with the same output on its self-test): split seed 42, bootstrap seed 0, 2,000 splits; each teacher answer is on exactly one side of a split, so the reference holds 32 − k slots against 32 for live candidates; the ranking to eight applies only to live candidates. Reported: G passes, vetoes among them, unresolved splits, final passes, pass rate with its Monte Carlo standard error, and the hash of the split counts. The first prespecified run decides, close calls included; its result is written into the lock.

**I4 — harvest with the bank in context (4 calls per harvest state).** The student answers every harvest state 4 times with the whole bank in its prompt (same position as I3). Kept: every parsed answer whose finish_reason is stop (the format gate of step 2 applies). Before training, a descriptive check of the bank on I4: initiation counts on harvest states with no visible nonzero signal, before weighting, after dropping zero-weight rows, and weighted; answers whose reasoning states a contradiction with a statement, or cites the notes, are counted and listed.

**I5 — training (insight arm).** The training prompt is the harvest state's prompt **without** the bank. Loss on the response only, as in W-SFT / A: example weight from the locked W-SFT rule on (rule, publish), with q̂ estimated from the 4 harvested answers of that state and the cap w ≤ n_s. **No component R:** the signal is the student's own, written under the bank. LoRA r = 16, α = 32, dropout 0, the seven projections, learning rate 1e-4 cosine with warm-up ⌈0.03·S⌉, S = ⌈2·n / 64⌉, bf16, the seed fixed before the trainer and the initial LoRA weights hashed. The same trainer code as W-SFT+R / A, with the eval-loss division fixed. S is fixed from this arm's n and used for the control as well; it differs from W-SFT+R / A's S = 227.

**I5c — training (control arm).** The same as I5 in every respect — harvest states, 4 answers per state, the W-SFT weight rule, no R, the same S, seed and trainer — except that the answers are the student's own step-2 answers, generated without the bank (same sampling as I4): for each harvest state, 4 distinct step-2 answer ids drawn by `sha256("ins-c|<state_key>|<j>")` (all 8,000 step-2 rows parsed and finished with stop, per the step-2 recheck), with q̂ recomputed on those 4; the manifest of chosen ids is hashed before training. The control starts from the same initial LoRA weights (same hash) and runs the same number of updates. This isolates the bank: the two arms differ only in whether the training answers were generated with the bank in context.

**I6 — evaluation.** (a) The battery of 2,960 calls and the 400-call initiation set, exactly as for W-SFT+R / A, with the same measures, references, bootstrap and words (AMENDMENT_LIFE_DISTILL_BATTERY.md d37089e5…, addendum f7953fda…). (b) The **in-context reference**: the base student with the bank in its prompt on the 400-call initiation set (400 calls). (c) The **control-trained** student on the 400-call initiation set (400 calls); its battery is not run.

## Predictions and readings (initiation set, 48 states with no nonzero inbox signal)

Rate = nonzero signals among publishing answers; 99 % state bootstrap, 2,000 resamples, seed 0, paired over states; base = step-2 answers (1 / 276), teacher = step-1b (145 / 1,247), W-SFT+R / A = 1 / 290.

- **PI-1 (the bank works in context).** Base + bank exceeds base: interval of the difference above 0. Whether it holds or not, I5, I5c and all of I6 run whenever a bank exists.
- **PI-2 (the trained student moves).** The insight-trained student, with no bank, exceeds base: interval above 0.
- **PI-2c (consolidation of the bank, primary).** The insight-trained student exceeds the control-trained student: interval above 0. This is the comparison the cited work's 12 / 12 result rests on.
- **PI-3 (descriptive).** The insight-trained student against W-SFT+R / A. Not a test: the two differ in R, in the number of updates and in the data size.
- **All three training contrasts are reported** with paired 99 % intervals: insight − base, insight − control, control − base; a resolved decrease is reported as such.
- **Per turn beside per publication.** PI-1, PI-2 and PI-2c are on the share of publications that carry a nonzero signal. For every contrast the paired change in nonzero publications per parsed answer and in the publication rate is reported beside it (as in addendum E). "More initiations" is claimed only when the per-answer contrast supports the same direction; a pass on the share that comes from fewer publications is reported as such.
- **Descriptive.** Total lift relative to in-context lift = (insight − base) / (base + bank − base), with a bootstrap interval, reported only when PI-1 holds. It can equal 1 even when insight = control, since insight − base = (insight − control) + (control − base). The gap to the teacher (Δgap of the addendum).
- The battery measures are read with the locked words of AMENDMENT_LIFE_DISTILL_BATTERY.md; no new prediction is made on them.
- Populations of this student are a later step with their own amendment and their own step-5 prediction, as for W-SFT+R / A.

| reading | meaning |
|---|---|
| PI-1, PI-2 and PI-2c pass | initiation rose with the bank in context and in the trained student evaluated without it; the insight fit exceeded the matched control, supporting transfer for this bank and seed |
| PI-2 passes, PI-2c interval contains 0 | initiation rose after training with the bank removed at evaluation; the incremental effect of the bank is unresolved |
| PI-2c interval wholly below 0 | the matched control exceeded the insight fit |
| PI-2c passes, PI-2 unresolved | the insight fit exceeded the control; the absolute change over base is unresolved |
| PI-1 unresolved | no in-context effect of this bank was established; the training contrasts are reported separately |
| PI-1 passes, PI-2 unresolved | the in-context effect was detected; retention after training is unresolved |
| PI-2 passes, battery measures did not move | initiation rose; the battery did not resolve a change in rule response |

## What the student sees, and what it does not

The insight writer sees the teacher's answers and reasoning on 20 writing states of set A only. It never sees the held-back states, the battery prompts, the teacher's population states (set B) or any population outcome. The bank is in the prompt at I3, I4 and the in-context reference, and nowhere else: not in training prompts, not in the battery, not in the initiation set of the trained student.

## Gates

1. Dry build on CPU before any call: the three state groups (sizes, no overlap with the held-back 50), the 20 writing states and their distances, the request texts of Appendix A rendered on one state, the I3/I4 prompt with a dummy bank, all 60 I1 requests rendered with their token counts and an output reserve within the context length, JSON-list validation for I1 and I2, the teacher replay of I3, the training set builders on a stand-in harvest and on the control manifest, and a stub of every runner on the real path (network refused, urlopen original after setup).
2. Every runner: client timeout 21600 s with the engine's retry, resume by key (append only), and a waiter that removes its server before writing DONE.
3. Format gate of step 2 on I3 and I4 with the game-action parser; I1 and I2 validated as JSON lists of strings; reasoning present in the first min(100, rows) of each step.
4. The bank's text is printed in full and its sha256 recorded before I4 starts.

## Limits

- One bank, one round, one world, one seed of training per arm.
- The insight writer sees only the end of each reasoning (800 tokens).
- I3 uses k = 4 calls per state on 30 states (chosen by the replay; a perfect stand-in qualified in 0.72 of splits on these states); a statement that changes a rare action (initiation is about one publishing answer in nine for the teacher) can still fail the test.
- The insight writer is the student itself; a different writer (the teacher) is a different arm.
- The bank is chosen by a test on 30 states; it may fit those states.
- Statements that describe the signal as arbitrary but required can raise initiation without any link to P_e; the battery's signal measures and the population convention measure decide that, not the initiation rate alone.

## Appendix A — request texts (draft, fixed at the dry build)

I1: "Below is a situation from a game, followed by answers from a reference player and answers from you. Write at most three general statements about how to act in this game that would make your answers closer to the reference answers. Each statement at most 40 words. Do not mention cell numbers, round numbers or the specific messages shown. Return a JSON list of strings."

I2: "Below are statements written about how to act in a game. Merge duplicates and near-duplicates. Return at most 12 distinct statements as a JSON list of strings. Do not add content that is not in the statements."

I3/I4 bank block, placed after the game rules and before the cell's situation: "Notes from earlier play:\n- <statement>\n- <statement>"