# Amendment — must the cells agree on one digit, or is it enough that some messages carry a mark and others 0?

**Status:** LOCKED, 2026-12-28, before any call described here. It follows `AMENDMENT_LIFE_OSS_ZERO_FORK.md` (LOCKED 62ce2867…), whose result is known. An earlier plan for this question, `AMENDMENT_LIFE_OSS_SCATTER_FORK.md` (fd6b782c…), was withdrawn before any call: it gave a mark to every message naming the true rule, also to those sent with 0, so the display itself would have carried the right answer. Here the display never looks at the rule. The two arms were proposed by the outside review of the first result.

## Label

gpt-oss-20b, reasoning effort medium · world 1 · 100 cells, complete graph (each cell sees every message of the previous round but its own) · rule name + signal 0–7 · populations continued for 6 rounds from boards of the stored runs r1–r6 · two arms: digits 1–7 recoded in the same way for all messages of a round, or for every message on its own · 3 copies per board and arm · 36 continuations, 21,600 calls · a check of the server with the two finished arms, 1,200 calls. No training, no scripted cells.

## Why

In these populations the true rule P_e = `shift_symbols(1);swap(2,3)` travels with one digit, for example 4, and its prefix `shift_symbols(1)` mostly with 0. When every message was shown with 0, the rule spread more slowly: 0.328 of the cells named it over six rounds, against 0.528 with the digits as sent.

Showing only zeros takes away two things at once: that the messages for P_e **agree on one digit**, and that they carry **a mark at all** where the prefix carries 0. **Question: does agreement on one digit matter, once the marks are there?**

## Design

Boards, start rounds, continuation and number of rounds are those of the first amendment. Its table of boards holds here without change.

| arm | a message sent with 0 | a message sent with a digit from 1 to 7 |
|---|---|---|
| **common** | shown with 0 | shown with another digit, by one permutation of 1–7 drawn anew each round for the whole board |
| **apart** | shown with 0 | shown with another digit, by a permutation of 1–7 drawn for this message alone |

Example: 25 messages name P_e and all were sent with 4. In `common` all 25 may appear with 6, in the next round all with 2. In `apart` they appear with 1 to 7, mixed.

- **What is the same in both:** which messages carry a mark and which carry 0; and the chance of each digit for a single marked message. **What differs:** whether marked messages that were sent with the same digit are shown with the same digit.
- All readers of a message see the same digit. The permutation follows from arm, run, copy and generation of the message, in `apart` also from its sender (`signal_recode.py`). The rule named in the message is not used.
- The cells may choose any signal from 0 to 7, and it is stored as chosen. A cell's memory line does not contain its signal, so it cannot notice that its digit was changed.
- In both arms the marks are the cells' own. If they stop marking P_e, or begin to mark the prefix, the display follows.

**Side by side.** The two arms of a pair (board, copy) go forward together on the same server, one round of the one, the same round of the other. `common` goes first if copy number plus continuation round (1 to 6) is even, `apart` otherwise.

**Finished arms.** `shown` (digits as sent) and `zero` (all 0) have three copies per board from 27 and 28 December. To see whether the setting is still the same, the first round after the start is asked once more in both, on all six boards: 2 × 600 calls, as copy 4.

## Calls

6 boards × 3 copies × 2 arms × 6 rounds × 100 cells = 21,600, and 1,200 for the check, 22,800 in all. Model revision, image, context, memory fraction, 16 requests at a time, temperature, token limit, schema, pinned dates, retries and the rule for unreadable answers are those of the first amendment. One server start per date, dates ascending. Within a date: first the check on its boards in ascending order, then copy 1 of its boards in ascending order, copy 2, copy 3.

## Measure

x is the share of the 100 cells whose rule is P_e in a round; a cell without a valid answer counts as not on P_e.

**Main.** For each pair the mean of x over the six rounds in `apart` less the same in `common`. The estimate is the mean of the 18 differences. Its standard error is √(s²/18), where s² is the mean over the six boards of the variance of the three differences of a board (divisor 2). 95 % interval with t on 12 degrees of freedom, 2.179. The interval holds for these six boards.

**Against the finished arms.** `apart` less `zero`, and `common` less `shown`: differences of two means over 18 continuations, not paired. Standard error √((s₁² + s₂²)/18), where s² of an arm is the mean over the six boards of the variance of its three copies. Same multiplier, 2.179.

**Second.** The main difference in the sixth round alone. It is read only together with the main measure.

## Readings

| main interval, apart less common | reading |
|---|---|
| below 0 | **Agreement on one digit speeds up the spread, beyond the marks themselves.** |
| contains 0, lower end above −0.10 | **No gain from agreement was found, and one as large as half the effect of the digits is excluded.** |
| contains 0, lower end at or below −0.10 | **Open.** |
| above 0 | **The rule spreads faster when the marks do not agree.** |

0.10 is half of the difference between `shown` and `zero`, 0.200.

| apart less zero | reading |
|---|---|
| above 0 | **Marks that do not agree still speed up the spread, compared with none.** |
| contains 0 | **A gain from marks that do not agree was not found;** one above the upper end is excluded. |
| below 0 | **Marks that do not agree slow the spread more than zeros do.** |

| common less shown | reading |
|---|---|
| contains 0 | **A loss from changing the digit every round was not found;** one below the lower end is excluded. |
| below 0 | **It matters that the digit stays the same from round to round.** |
| above 0 | **The rule spreads faster when the digit changes every round.** |

**The check decides whether the last two tables are read.** The share of P_e in the new first round, `shown` and `zero` together, less the same in the three old copies. Its 95 % interval is the difference ± 1.96 · √(v · (1/1200 + 1/3600)), where v is the mean variance of the three old answers of a cell in an arm, 0.0772; half width 0.018. If it contains 0, they are read. If not, their numbers are reported without a reading. The main measure does not depend on the check.

## What to expect

The 18 differences between `zero` and `shown` had s² = 0.0069, which gives a half width of 0.043. With the same spread a true difference of 0.045 is found in about half of the cases, one of 0.07 in about nine of ten.

- `apart` against `zero`: above, from the single decisions, where scattered digits did better than zeros by 0.054.
- `common` against `shown`: no difference expected, since a cell has no way to know that a digit was changed.
- `apart` against `common`: no direction is predicted. In single decisions no loss from scattering was found. But a cell that sees many digits may stop sending a mark, and then the marks would fade over the rounds.

## Descriptive

- x by round for all four arms, by board; the main differences by board; the 25 witnesses and the other 75 cells apart.
- **The first round alone.** Here both arms show the same start board with the same zeros and marks. What differs is agreement only.
- **Do the marks last?** Share of marked messages on P_e and on the prefix, by round, in both arms. If they fade in `apart` and not in `common`, part of the difference goes through that.
- Taking and keeping apart, also at equal share of messages naming P_e.
- Whether the digit sent with P_e equals that of the first, second, third or last message naming P_e; the share of the most frequent digit sent.
- Publishing, other rules, invalid answers, completion tokens.

## What follows

- **Agreement speeds up:** the convention, one digit for one rule, does work of its own.
- **No gain from agreement, and `apart` above `zero`:** what these populations use is that some messages are marked and others not.
- For the student: in the first case the common digit is worth teaching, in the second it is enough to mark the rule that the own example does not separate from its prefix.

## Limits

- One model, one world, one topology, six boards from runs that formed a convention. Nothing is said about how marks arise.
- On these boards nearly all messages for P_e are marked and nearly all for the prefix carry 0. The marks therefore tell the two rules apart in both arms; that was removed only in `zero`.
- A mark on a rule other than P_e and the prefix is recoded in the same way. Such messages are about 2 %.
- `shown` and `zero` ran earlier. The check covers the first round only.
- Six rounds.

## Files

| file | sha256 without / with a final newline |
|---|---|
| `signal_recode.py` | a8a8bcedc88ea299aab800bf833f3ec939ec8d9a33a6e4344297d26037b9001f / 55eca8b7e43248ec063af0e2d39ff6b68ced27f5e5ba72d1d7984aef912691f7 |

## Gates

1. CPU, no model call. The six boards equal the table of the first amendment. The first prompts before recoding equal the stored ones, 100 per board. After `signal_recode.py` the sha256 of the 600 first prompts of an arm and copy, in the order r1 cell 0 to 99, then r2 to r6, joined by a line feed without one at the end, give this sha256:

| arm | copy | sha256 |
|---|---|---|
| common | 1 | 83dad3b750ad73b2b9e13b71fe5c98fddd8d05ded7192ee78a0c4f953b745f76 |
| common | 2 | f8ea75a1225ed5f4447c346c7e5a68377445762629f89d39a5174a6f66743e46 |
| common | 3 | 34bc7bdf9ff827b806e9215056e143dff9664614cc447eb5b2591b17fbc6fb60 |
| apart | 1 | e607f4d3a94227b4ca7a35f6412739b526ac9e8491389555d23cfdb97e8e9b42 |
| apart | 2 | 4f67ac5ad3a39a1913b21f2ab6dd12bdb1bebe6b1521328a7187ff489e80c06b |
| apart | 3 | f23dc969c6cc4fb48d465dea43413f4f16f4fc0bff1c3981aa4c58c4d8fe7bb3 |

   The first prompts of the check equal those of the old copies in both arms. The request body equals the stored one but for the prompt. The longest possible prompt plus 32,768 fits 40,960.
2. CPU, stub server, through the live path: one whole pair and one check, with made-up answers in which cells send all digits from 0 to 7 with every kind of rule, also 0 with P_e. In every round each prompt is built from the answers of the same arm and copy in the round before; a 0 is shown as 0, every other digit as `signal_recode.py` gives it; signals are stored as sent; the arms never read each other's messages. A restart in the middle of a round repeats no saved call and gives the same boards. A server that dies stops the queue with an error file.
3. A new work directory with caches of its own. The directories, caches and exports of the finished arms are read by nothing in this queue and stay as they are. Stored answers serve only to rebuild the start boards.
4. More than 12 invalid answers among the 600 decisions of a continuation: its pair is marked. The readings use all; the numbers without the marked ones are given beside them.
5. Progress reports and logs give counts and errors only, no x and no share of a rule.
6. Calls are saved one by one with reasoning, model path, revision, rendered date, time of sending, and the sha256 of the prompt before and after recoding. Any failed step stops the server, writes an error file and ends the queue without a done mark. The export holds all rows with full reasoning and the time of sending, and the boards for the viewer written during the run. The scores are computed from the raw rows after the end.
7. If all gates pass without a change to this text, the queue starts. If any gate fails for a reason that lies in this text or in `signal_recode.py`, nothing starts.