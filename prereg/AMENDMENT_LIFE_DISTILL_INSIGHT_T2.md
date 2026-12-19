# Amendment — distillation arm "insight T2" (the teacher's frequency advice)

**Status:** LOCKED 2026-12-19, after the agent's CPU dry build of v1 (zip 730b2cec460fcda60ab63da516b7517412f2c04bb3de7ff1515886eea5c3146a) and the reviewer's check of it. Dry-build record: three candidates, exactly the three percentage statements (stored bytes use U+202F narrow no-break spaces and U+2013 en dashes); T's "Rule 1 / Rule 2" statement still removed; A2's kept list unchanged under the filter; filter tests R064, cell 36, round 12 removed and 50 %, 10–30 %, 10-30% kept; I3 jobs 3 × 30 × 4 = 360. Text = v1 plus this status line. No call of this arm has been made.

**Disclosure.** Written after insight T (AMENDMENT_LIFE_DISTILL_INSIGHT_T.md, 0d4411cc98b5709828ca845a70322105150b6dee3a85a7c73592b80d3bab34a4) ended with "no statement qualified under this screen" (agent report; the reviewer's recheck of the I3 scores of A2 and T is pending and is not used here), and after reading T's raw I2 list. In T, the I2 code filter removed three of the teacher's eight statements only because each contains a number with two or more digits; all three state a frequency as a percentage. Two of them are the only statements in A, A2 or T that give a rate for nonzero signals. The two-digit rule was meant to keep cell, round and seed numbers and rule keys out of the statements; it was not meant to remove percentages. This arm tests those statements.

## Label

Student Qwen3-4B-Thinking-2507 (revision 768f209d…), as in T. Statements: taken from the single I2 call of insight T (writer and merger gpt-oss-20b); no new writing call. World 1. State set A. One cell per call; nothing passes between agents. Paths: `runs/distill/insight_t2_*`.

## Statements tested

The candidate set is defined by code: the statements of T's raw I2 list (byte-identical, from `runs/distill/insight_t_i2/calls.jsonl`) that pass the filter below and are not in the list T's I3 tested (`runs/distill/insight_t_review_fix/kept_statements.json`). On the I2 list as reported, these are three:

1. "Publish in roughly 80–90 % of the cases; otherwise remain silent about 10–20 % of the time."
2. "When publishing, use signal 0 most of the time and a nonzero signal about 10–30 % of the publications."
3. "Use a small nonzero signal (e.g., 1 or 5) about 10 % of publishes, sometimes one in 4–7."

(The quoted text above may differ from the stored bytes in spaces and dashes; the stored bytes are used.)

## Filter

The A2 filter with the fix used in T's restart (every Unicode whitespace character read as an ASCII space before the "rule 1" / "rule 2" check), with one change: a number with two or more digits removes a statement unless it is a percentage, that is, unless it is followed, after optional whitespace, by "%", or by a dash (hyphen, en dash or em dash), optional whitespace, a number, optional whitespace and "%". Every other rule is unchanged: `swap(2,3)` / `swap(2, 3)`; "cell", "round" or "seed" followed by a number; catalog operation names as whole tokens; "rule 1" / "rule 2". A rule key such as "R064" is still removed (its digits are not a percentage).

## Unchanged from insight T

I3 (one statement at a time in the student's prompt on the 30 test states, k = 4, G and J, keep if lower95(G) > 0 and upper95(J) ≥ 0, bank of at most 8 ranked by G), I4, I5, I5c, I6 with the signal-by-rule table, the predictions PI-1, PI-2, PI-2c, PI-3, the per-answer reporting, the readings table, the statement labels and tracing, and the limits of T and A2. The bank is chosen among the candidates of this arm only.

## Readings (added)

- For each statement that states a rate, the observed rate in I3 (nonzero publications / publications for statements 2 and 3; publications / answers for statement 1) is reported beside the rate the statement gives, as a description.
- The arm's I3 outcome is reported together with A2 (8 statements tested) and T (4 tested): 15 statements across three arms, each screened by the same per-statement rule. A statement that passes here is reported with that count; the in-context reference of I6 on the 50 held-back states is the out-of-sample check of the bank.

## Limits (added)

- The candidate set was chosen after seeing T's I2 list and T's outcome. The filter change is made for these statements.
- Statement 1 is about publishing, not the signal; it is tested because the definition by code includes it.
- The percentages are the teacher's own description; whether they match its behaviour on the test states is reported, not assumed.

## Gates

1. Dry build on CPU: the candidate set computed by code, printed with each statement's code points for spaces and dashes; the new filter run on T's raw I2 list (expected: the three statements pass the number rule; T's "Rule 1 / Rule 2" statement is still removed) and on A2's raw I2 list (A2's kept list unchanged); the I3 job count (number of candidates × 30 × 4); stubs of every runner on the real path, including student server start, spec check and server removal before the done marker.
2. The chain starts after T's chain has written its DONE marker with `no_statement` and an empty bank, and the GPU is free.