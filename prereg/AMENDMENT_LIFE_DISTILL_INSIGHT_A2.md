# Amendment — distillation arm "insight A2" (insight writing aimed at the signal)

**Status:** LOCKED 2026-12-18, after the agent's CPU dry build of v3 (zip 08070469191ccc67678ff15c78863c73e4bad22ef0b2e5725199c97ab6a244e4) and the reviewer's check of it (state selection and all 60 excerpt draws reproduced). Text = v3 plus this status line, the dry-build record below, and two rendering fixes found in the dry build, made before any call: the table legend no longer uses internal names, and cut excerpts carry the insight arm's marker. No call of this arm has been made. v3 followed a second outside review (ChatGPT via Artem; its checker rerun by the reviewer and reproduced): the I1 wording on excerpts, m and the reversal count stated exactly, the draw rule for one or no qualifying answer, the I3 mask of Change 6, a within-state diagnostic, and multiple labels per statement. v2 followed an outside review of v1 (ChatGPT via Artem, judged on the merits; its synthetic I3 check was rerun by the reviewer and reproduced): exact integer ranking of writing states, the number of I1 calls tied to the number of states, the writer told how excerpts were selected and to match frequencies, a descriptive signal-by-rule table, reproducibility details, and the attribution limit.

**Disclosure.** Written after reading the I1 and I2 statements of the locked insight arm (AMENDMENT_LIFE_DISTILL_INSIGHT_A.md, 9ca48a8a5770cec1febd1c512e6a0dc88b9ede4658a00b4a2834c4e1b605897b) and the re-rendered I1 requests with the answers they showed (report REPORT_LIFE_DISTILL_INSIGHT_A_I1_I2_2026-12-18.md, 9a5d4d6f…). In that arm, 19 of 180 written statements said to use signal 0 and none named a nonzero signal; in 37 of 60 I1 calls no teacher answer shown carried a nonzero signal; where one did, the teacher's reasoning called the value arbitrary. This arm changes how insights are written (I1) and filtered (I2). Everything from I3 on is the locked text of the insight arm, with one added descriptive table. No I3 result of the insight arm was read before this draft.

## What happens to the insight arm

The insight arm is stopped by the investigator during I3, after its I1 and I2 statements and the I1 requests were read and before any I3 result was read. It is reported as "stopped after I2; I3 incomplete", with I1 and I2 in full and the number of I3 rows written. Its partial I3 rows are not read for this arm and are not used to select, test or tune anything here. This arm writes under its own paths (`runs/distill/insight_a2_*`) and its runners resume only from their own files.

## Label

Student Qwen3-4B-Thinking-2507 (revision 768f209d…), teacher gpt-oss-20b. World 1. State set A (steps 1b/2). One cell per call; nothing passes between agents. Same serving, sampling and answer format as the insight arm.

## Unchanged from the insight arm

The splits (held-back 50, test 30, writing pool 60, harvest 860), the distance D̂², I3 (G, J, k = 4, keep rule, bank of at most 8; the teacher replay result 0.7195 carries over because I3, the test states, the scorer and its settings are the same), I4, I5, I5c, I6, the predictions PI-1, PI-2, PI-2c, PI-3, the per-answer reporting, the readings table, the gates and the limits. Where the insight arm's text says "the bank", this arm's bank is meant.

## Changes

**1. Writing states are chosen by the initiation gap.** From the writing pool, take the states whose inbox shows no nonzero signal (the locked `inbox_nonzero` test). For each, compute the integer gap u = t − 4·b, where t is the number of the teacher's 32 step-1b answers that publish with a nonzero signal and b the number of the student's 8 step-2 answers that do (u / 32 is the per-answer gap). The writing states are the m states with the largest positive u, where m = min(20, number of eligible states with u > 0); ties are ordered by ascending `sha256("ins2|<state_key>")` hex. If m < 10, the design returns to Artem before the lock. The dry build prints, for each chosen state, u and the gap among publications (t / teacher publications − b / student publications; NA when a denominator is 0), and counts, among the chosen states, those with a reversal (both publication counts positive and t × student publications < b × teacher publications), those with equal rates among publications, and those with an undefined rate, separately.

**2. Number of calls.** I1 makes 3m calls (j = 0, 1, 2 per state), giving at most 9m candidate statements.

**3. What the writer is shown.** Each I1 call shows, in this order:

- the cell's prompt;
- a comparison table computed by code over all 32 teacher answers and all 8 student answers of that state: the share of answers naming P_e, the prefix, or another rule (columns labelled "rule 1", "rule 2", "other", with the legend line "rule 1 and rule 2 are two fixed rules of the catalog, the same in every situation; other = any other rule."); the share that publish; and, among publishing answers, the share with a nonzero signal; with counts beside shares;
- every teacher answer and every student answer as its final JSON only, in ascending order of answer id;
- the last 800 tokens of reasoning (student tokenizer) of up to two teacher answers that publish with a nonzero signal and up to two student answers that publish with signal 0. One Python `random.Random` per call is seeded by the hex string `sha256("ins2-w|<state_key>|<j>")`; it draws `rng.sample(sorted(ids), min(2, len(ids)))` first over the qualifying teacher ids and then over the qualifying student ids, always calling `sample`, also for one or no qualifying answer. A reasoning of 800 tokens or fewer is shown whole; a longer one is shown as its last 800 tokens preceded by the line "[earlier reasoning omitted]", as in the insight arm; an empty reasoning is shown as "[no reasoning]". The dry build logs, per call, the ids shown, their reuse across the three calls of a state, each excerpt's length, and the Python version.

max_tokens for I1 is set at the dry build as in the insight arm: 40,960 minus the longest rendered request, rounded down to a multiple of 1,024; the dry build checks it is positive and above the largest step-2 completion, and the runner refuses to post unless every request fits.

**4. Request text (Appendix A2).** The ban on mentioning "the specific messages shown" is removed, since a convention is described in terms of what other cells' messages show. The request names the three fields to compare, says that the excerpts were selected by outcome and that frequencies come from the table, asks to match how often each action is taken over repeated plays, and forbids rule and operation names and references to the table, its labels or example positions (such statements lose meaning outside the writer's prompt).

**5. I2 filter.** As in the insight arm, plus: a statement is removed if it contains, case-insensitively and as a whole token (not preceded or followed by a letter, digit or underscore), any operation name from the game's rule catalog, or the strings "rule 1" or "rule 2". The operation list is fixed at the dry build and printed in the lock. Each removal is listed with its reason. The I2 request text is unchanged.

**6. Signal by rule (descriptive, added to I6 and I3).** On the 48 initiation states with no nonzero inbox signal, nonzero publications / publications are reported separately for answers naming P_e, the prefix and other rules, for the teacher, base, base with the bank, the insight-trained and the control-trained students, as counts and rates (NA for an empty denominator), with the P_e rate minus the prefix rate. The same table is given for each I3 candidate on the test states whose inbox shows no nonzero signal (the mask of G; J keeps its own set), for diagnosis only. Beside each pooled table: the number of states in which both P_e and the prefix are published, and the mean over those states of the within-state difference (P_e rate − prefix rate), NA when there are none; the pooled and within-state differences can have opposite signs when the rules are published in different states. No selection, ranking, threshold or prediction uses it. These pooled rates can differ because each rule is published in different states.

## Reviewer's reading of the statements (descriptive)

The reviewer labels each I1 statement, each I2 statement and the bank as: advice to use a nonzero signal when no one has signalled (initiation); advice to match signals already visible (copying); advice to use signal 0; other remarks on the signal; or no signal content. A statement may carry more than one label (for example copying and initiation) and is counted once in each step's denominator. "The value is arbitrary" is read as a remark on the digit, separate from advice on whether to initiate. The labels are reported with each step's counts and are not used for selection.

## What the student sees, and what it does not

As in the insight arm. The writer sees teacher answers and reasoning on at most 20 writing-pool states only. The comparison table is computed from those same answers.

## Limits (added)

- The request tells the writer which fields to compare and that frequencies matter. This arm tests whether the student can state a rule of behaviour when pointed at the fields, not whether it finds the signal unaided.
- The design was chosen after reading the insight arm's statements and requests.
- A2 differs from the insight arm in several changes at once and the insight arm's screen is incomplete. A difference between the arms is not attributed to any single change, and no claim is made that A2 outperforms the insight arm.
- The excerpts are selected by outcome and the writing states by a large gap; the table describes those states, not the game as a whole.
- I3 can keep a statement that raises initiation only together with the prefix (a synthetic case with k = 4 passes both G and J; review check `check_life_insight_a2_v1.py`). Whether initiation goes with P_e is read from the signal-by-rule table of Change 6; whether a convention forms is a population question, outside this arm.

## Dry-build record (v3, before the two rendering fixes)

Python 3.12.14. Writing pool 60; inbox with no nonzero signal 56; u > 0: 41; m = 20; among the chosen states, reversal 0, equal 0, undefined 0; in all 20 chosen states b = 0. Ordered chosen keys sha256 747fc0f511c55584d334571083bb7b02aaa4e7ddd4daa13c91b1bd9e2bd45f46. 60 requests, 5,880–8,287 tokens; max_tokens = 31,744 (above the largest step-2 completion, 20,404). I2 operation list: reverse, rotate_left, shift_symbols, swap. Extended filter, descriptive: 0 of the insight arm's 12 kept statements removed; 3 of its 180 I1 statements removed. After the two fixes the requests are re-rendered; the chosen keys and the excerpt ids must be unchanged, and I1 keeps max_tokens = 31,744 (the runner refuses to post if any request leaves less).

## Gates (added to the insight arm's)

1. Dry build on CPU: the number of writing-pool states with no visible nonzero signal and with u > 0; m; the chosen states with u, the gap among publications and the count of sign reversals; the sha256 of the ordered list of chosen keys; all 3m requests rendered with token counts and the output limit; one rendered request in full; the per-call log of Change 3; the operation list of the I2 filter; and the I2 filter run on the insight arm's 12 kept statements and 180 I1 statements (descriptive).
2. The chain of this arm starts only after the insight arm's chain and its rescue are stopped and its server removed.

## Appendix A2 — request texts

I1: "Below is a situation from a game. After it: a table comparing the reference player's answers with yours in this situation, field by field; every answer in short form; and the end of the reasoning of a few answers. When available, the excerpts come from answers that published a nonzero signal for the reference player or signal 0 for you. Use the full table, not the excerpts, to judge how often each action occurs. Write at most three general statements about how to act in this game that would make your answers closer to the reference answers over repeated plays, in how often each action is taken. Compare each field separately: which rule to name, whether to publish, and which signal to use. Describe actions using only what a player can see in its own situation. Each statement at most 40 words. Do not mention cell numbers, round numbers, names of rules or operations, the table, its labels, or the positions of examples. Return a JSON list of strings."

I2: as in the insight arm.

I3/I4 bank block: as in the insight arm.