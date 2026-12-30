# Amendment — do the digits speed up the spread of the true rule in a population?

**Status:** LOCKED, 2026-12-27, before any call described here. The CPU dry build was made on DRAFT v1 (6885c36c…). Since then: the arms of a pair alternate round by round instead of running at the same moment, the rule for marked pairs is given in full, and three checks are named. Boards, copies, arms, measures and thresholds are those of v1.

## Label

gpt-oss-20b, reasoning effort medium · world 1 · 100 cells, complete graph (each cell sees every message of the previous round but its own) · rule name + signal 0–7 · populations continued for 6 rounds from boards of the stored runs r1–r6 · two arms: messages shown as sent, or all shown with signal 0 · 3 copies per board and arm · 36 continuations, 21,600 calls. No training, no scripted cells.

## Why

In populations of gpt-oss-20b the true rule P_e = `shift_symbols(1);swap(2,3)` comes to travel with one digit v, its prefix `shift_symbols(1)` with 0. Two results do not fit together yet:

- **One decision.** With all digits at 0, and the same messages otherwise, cells took P_e less often: 0.253 against 0.316 (REPORT_LIFE_OSS_SIGNAL_MASS_2026-12-27.md), 0.281 against 0.385 in November.
- **Whole runs.** The rule spread about as far in the two runs that had no convention, or only a late one, as in the six that had one. But these are only eight runs, and they differ much for other reasons.

A small loss per decision should add up: fewer cells take the rule, so fewer messages name it, so still fewer take it. **Question: does the rule spread more slowly when the cells cannot see the digits?**

## Design

**Start.** For each of r1 to r6 the board of the first round in which at least 0.9 of the messages naming P_e carry v. These are the six runs with a convention; r7 has a late one and r8 none.

| run | v | start round | cells on P_e | messages | naming P_e | of these with v | naming the prefix | of these with 0 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| r1 | 4 | 5 | 26 | 88 | 25 | 25 | 62 | 62 |
| r2 | 4 | 4 | 25 | 78 | 21 | 21 | 55 | 52 |
| r3 | 4 | 5 | 14 | 76 | 12 | 11 | 57 | 55 |
| r4 | 2 | 6 | 28 | 85 | 25 | 25 | 57 | 56 |
| r5 | 3 | 3 | 26 | 85 | 19 | 19 | 60 | 57 |
| r6 | 4 | 5 | 29 | 90 | 27 | 27 | 62 | 61 |

**Continuation.** The cells take up the whole stored state of the start round, rebuilt from the stored answers: own rule, whether it was published, the messages, and the place in the sequence of examples and queries. Six further rounds follow under the rules of the stored runs: same examples and queries for the round, publication, inbox order, memory line, decoder. A cell's memory line gives its last rule and whether it was published, not its signal, so the inbox is the only place where a cell can see a digit.

| arm | what a cell sees |
|---|---|
| **shown** | every message with the signal its sender chose |
| **zero** | the same kind of population, but every message is shown with signal 0 |

In both arms the cells may choose any signal from 0 to 7, and it is stored as chosen. In `zero` only the display changes: `signal_zero.py`, applied to every prompt after it is built.

**Both arms run anew.** The stored continuations are not the comparison; they are printed beside it. The two arms of a pair (board, copy) go forward together on the same server: one round of the one arm, the same round of the other, then the next round. Which arm goes first changes from round to round: `shown` if copy number plus continuation round (1 to 6) is even, `zero` otherwise. The stored code cannot build prompts for two populations at the same moment; alternation keeps server and time shared without changing it.

**Why not whole runs from round 1.** Eight new runs with zeros against the eight stored ones would find the expected loss in only 0.3 to 0.4 of cases, since whole runs differ too much. Continuations from the same board remove most of this.

## Calls

6 boards × 3 copies × 2 arms × 6 rounds × 100 cells = 21,600. As in `AMENDMENT_LIFE_OSS_SIGNAL_MASS.md`: model revision `6cee5e81…`, image `223b675f…`, context 40,960, memory fraction 0.70, 16 requests at a time, temperature 1.0, top_p 1.0, max_tokens 32,768, stored schema with signals 0–7, no seed. The rendered date is that of the stored run; one server start per date, dates ascending. Within a date: copy 1 of its boards in ascending order, then copy 2, then copy 3. An answer that cannot be parsed is asked once more; one that reached the token limit is not. What a cell without a valid answer carries into the next round follows the stored code.

## Measure

x is the share of the 100 cells whose rule is P_e in a round; a cell without a valid answer counts as not on P_e.

**Main.** For each pair: the mean of x over the six rounds in `zero` less the same in `shown`. The estimate is the mean of the 18 differences, three for each board. Its standard error is √(s²/18), where s² is the mean over the six boards of the variance of the three differences of a board (divisor 2). 95 % interval with t on 12 degrees of freedom, 2.179. The interval holds for these six boards.

**Second.** The same for x in the sixth round alone. It is read only together with the main measure.

## Readings

| main interval | reading |
|---|---|
| below 0 | **Hiding the digits slowed the spread of the rule in these populations.** |
| contains 0, lower end above −0.07 | **No slowing was found, and the loss expected from single decisions lies outside the interval.** The effect on one decision does not build up as the model below assumes. |
| contains 0, lower end at or below −0.07 | **Open.** |
| above 0 | **Hiding the digits sped up the spread.** |

If the main interval lies below 0, the second measure says whether the gap is still there in the sixth round: below 0, yes; otherwise not shown.

"Slowed" speaks of six rounds. Whether populations without digits end at a lower level needs longer runs.

## What to expect

A simple model of a population was fitted to the eight stored runs: the chance that a cell names P_e next depends on whether it names it now, on being a witness, and on the share of messages naming P_e. Hiding the digits lowers the logit of taking the rule by d for cells that are not witnesses and do not hold it. The 300 situations of 27 December give d = 0.38, 95 % interval 0.18 to 0.59.

| d | expected main difference | detected, runs alike except for chance | detected, each continuation with a shift of its own (0.2 on the logit) |
|---:|---:|---:|---:|
| 0 | 0.00 | 0.02 | 0.03 |
| 0.18 | −0.04 | 0.55 | 0.35 |
| 0.38 | −0.07 | 0.99 | 0.86 |

The shift of 0.2 is the size with which the model meets the spread between the stored runs. The half width of the interval is about 0.035 to 0.05. An effect at the lower end of today's interval can therefore stay open.

## Descriptive

- x by round in both arms, for each pair and board; the stored continuation beside them.
- The main difference by board. r3 is of special interest: its digit was settled in round 5 and its rule began to spread only after round 14.
- **The first round alone.** Here both arms answer the stored prompt of the next round, in `zero` with the digits hidden. This repeats the single decision on 6 × 100 cells.
- Taking and keeping apart: cells that did not hold P_e and now name it; cells that held it and still do; witnesses and others apart, by the share of messages naming P_e.
- **The digits the cells send without seeing any:** share of 0 on P_e and on the prefix, share of v on P_e, and the largest difference between the two rules over the digits. In `shown` the same, to see that the convention goes on.
- In `shown`: whether the digit sent with P_e equals that of the first or of the last message naming P_e, on the rounds in which these two differ.
- Publishing, other rules, invalid answers, completion tokens.

## What follows

- **Slowed:** the digits matter for the population and not only for the single cell. A next step would be the scattered digits as a third arm: is the common digit needed, or only a difference from the prefix?
- **Not found:** the digits can be described as something a cell uses but the population does not need. For the student this lowers the value of teaching a convention.

## Limits

- One model, one world, one topology, six boards from runs that formed a convention. Nothing is said about how a convention arises.
- Hiding the digits takes away the common digit and the difference from the prefix together.
- Messages with 0 are not neutral: in these populations 0 goes with the prefix.
- Six rounds. The expected sizes rest on a model that leaves out everything but the counts.

## Files

| file | sha256 without / with a final newline |
|---|---|
| `signal_zero.py` | 34d489de9abd060345f327a48d397aef89003fc696f7221e25037a5c4b5d734b / 8d78bec3819f94e657c83bd9dce38e1a721c48e6258ace26c6825e3a06e55a1e |

On the 300 inboxes of the last amendment it gives the same prompts as the version `zero` of `signal_mass.py`. The simulations are `zero_population_power_2026-12-27.py` and `zero_fork_power_2026-12-27.py`, kept with the review files.

## Gates

1. CPU, no model call: the six boards equal the table; the first prompts of `shown`, 100 per board, equal the stored prompts of the round after the start (`prompt_sha256`); those of `zero` equal them after `signal_zero.py`; the request body equals the stored one but for the prompt; the longest possible prompt plus 32,768 fits 40,960; the stored date of each run.
2. CPU, stub server, one whole pair with made-up answers through the live path: cells send digits other than 0; they are stored as sent in both arms, shown as sent in `shown` and as 0 in `zero`, in every round; the arms never read each other's messages; copies of a board have separate caches and answers; normal, unparsable once and twice, truncated and empty answers; restart in the middle of a round repeats no saved call and gives the same boards; a server that dies stops the queue. The scorer returns known values for each of the four readings.
3. Stored answers serve only to rebuild the start boards. None is used as an answer of a continuation, and no cache is shared with a stored run, between arms or between copies. After copy 2 of the first board the first round of copies 1 and 2, which has the same prompts, is compared: if all 100 texts of an arm are equal, the queue stops, since the copies would not be independent.
4. More than 2 % invalid answers in a continuation, that is more than 12 of its 600 decisions in either arm: its pair is marked. The reading uses all pairs. The main measure is also given without the marked ones: the mean of the six board means, with the standard error s·√(Σ 1/n_b)/6, where n_b is the number of pairs left for a board, s² = Σ (n_b − 1)·s_b² / Σ (n_b − 1), and t on Σ (n_b − 1) degrees of freedom. With three pairs everywhere this is the main formula. If a board has no pair left, it is not given.
5. No decision depends on earlier pairs, and no differences are reported before all 18 are done. Progress reports and logs give counts and errors only, no x.
6. Calls are saved one by one with reasoning, model path, revision and rendered date; any failed step stops the server, writes an error file and ends the queue without a done mark. The token count of the prompt made beforehand and that of the server are both saved; differences are counted and reported. After the run: all rows with full reasoning, boards by round with rule, publication and signal sent for the viewer, scores, server removed.