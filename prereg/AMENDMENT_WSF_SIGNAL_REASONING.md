# Amendment — what gpt-oss cells write about the signal in Who Speaks First

**Status:** draft v9 (2026-11-28; v8 `088bd167…`, locked, with one wrong hash: the coder-text sha256 `84809c10…` it gave is the hash of the seven bytes between the two backticked mentions of the marker lines in the codebook's status paragraph, not of the coder text; the reviewer computed it with the same first-mention extraction that the runner used, so the v8 pilot sent those seven bytes as the system message; v9 corrects the hash to the bytes between the marker lines themselves, as the QX-3 runner extracts them, and records the v8 pilot; no design change; v8 was draft v8 (2026-11-28; v7 `98146ae2…`, locked 2026-11-28 10:02 with Artem's «GO with labeling for WSF», with codebook v2 `c4a387be…`; its pilot failed the freeze rule, see Calibration; v8 changes only the codebook version and adds the calibration record; v7 was draft v7 (2026-11-28; v6 `3eb1ed00…` with the F1 pilot taken from the established round, because under v6 only 35 calls are eligible for F1 (23 in `all` r1, 12 in r2) and a pilot from them would remove 6; v5 `0ef7f587…` with F1's end defined per round, after the dry build read 'half of the run's P_e messages' as a cumulative share of the whole run, which reaches round 13–14 when the convention is long established; v4 `07aa78f5…` plus one rule found in the dry build: a call drawn into both F1 and F2 is coded once; v3 `45802dea…` with three statements from a third outside review: the limit of blinding, multiclass κ for the categorical codes, and the scope of the formation intervals; no design change; v2 `84e1825e…` with two clarifications from a second outside review: F1's selection order when the first round alone exceeds 40, and per-run intervention effects for R20; v1 `3c21d905…` before an outside review, considered on its merits: paired selection across arms made explicit, the decision code split by direction, dependence in the intervals, F1 read as early use, not origin), written by the reviewer for Artem. Artem, 2026-11-28 04:15: "what stops us from looking at the same thing in Who says first, for the choice of signal". Locked after the agent's dry build and the reviewer's review; no coder
call before the lock and Artem's go, logged verbatim. CPU and API only; no GPU, no new call to the coded models. It runs
after the QX-3 reasoning coding of gpt-oss-120b has its readout.

## Why

On the complete graph, populations of gpt-oss-20b tie one signal value to the true rule in 10 of 12 runs and gpt-oss-120b
in 1 of 4; no lattice run does (paper, Section 6.7). Locked interventions showed that cells read the convention: with
the inbox signals set to 0, gpt-oss-20b cells adopt the true rule less often (0.385 → 0.281) and gpt-oss-120b cells too
(0.153 → 0.123). A locked test found that the value carries nothing beyond the rule name (H-PROV fails). What the cells'
reasoning says about the number has not been read. An earlier descriptive look (2026-11-15) covered only
Qwen3-4B-Thinking, which forms no convention, and its pattern counts were uninformative because the schema and the inbox
lines themselves contain the word "signal". This study codes the sentences in which a cell states its own choice or
reads its neighbours' numbers. It describes text; it does not show that the text is the computation that produced the
answer.

## Sources and labels

From the inventory `inventory_oss_wsf_signal_reasoning_2026-11-28.json` (sha256 `0670f76bfbeb419c801b73bdc4cdddab1927d7a78ba08d55b974daafcd8d0794`).
Only stored reasoning enters; every other population or battery record holds the final answer only.

- **F, formation.** gpt-oss-20b · world 1 · rule name + signal · one example per cell · `all` r1 and r2 (both with a
  convention, s* = 4) and lattice r1 and r2 (no convention) · rounds 1–20 · reasoning in the run caches (2,000, 2,000,
  2,000 and 2,001 calls).
- **I20, intervention.** gpt-oss-20b · world 1 · `all` · re-asked prompts of runs r1, r2, r3, r5, r6, rounds 6–20
  (`AMENDMENT_SIGNAL_INTERVENTION.md`): arms orig, zero, perm, cross; strata ADOPT and KEEP; 800 calls each.
- **I120, intervention.** gpt-oss-120b · world 1 · `all` r3 (s* = 3), rounds 6–20 (`AMENDMENT_SIGNAL_INTERVENTION_120B.md`):
  arms orig, zero, cross; ADOPT 1,722 and KEEP 500 calls each.

## Items

An item is one call: the reasoning text as stored and one event line. The coder sees neither the arm, the run, the
topology nor the answer. This blinding is limited: the reasoning may quote inbox lines, so the condition (for example all signals 0) can be inferable from the text; it cannot be hidden in a study of what the text says about the signal.

- **F1, early use.** In each `all` run, every call in which a cell publishes P_e with s* before the established round:
  the first round in which s* is on at least 0.9 of that round's published P_e messages (the threshold the signal
  intervention used to call the convention established). Selection order: every call of the round in which s* first appears on a P_e message
  enters, even if they are more than 40; the remaining places up to 40 are filled hash-ranked from the later rounds
  before the established round (none if the first round already fills or exceeds 40). Early users may themselves have copied the value from
  an earlier sender, and a value a cell chose first that did not spread is not in F1; F1 describes early users of the
  eventual convention, not its origin.
- **F2, formation background.** Publishing calls in rounds 1–8: 40 hash-ranked per run (`all` r1, r2; lattice r1, r2).
- **R20.** ADOPT stratum of I20: 60 base observations (run, round, cell), hash-ranked without the arm; each enters with
  its orig, zero and cross calls (first draw), 180 items, so every comparison between arms is within one observation.
- **R120.** ADOPT stratum of I120, the same rule: 60 base observations, 180 items.

Hash: `sha256("wsfsig|source|run|round|cell")`, never including the arm. A call drawn into both F1 and F2 (an early use of s* in rounds 1–8) is sent to the coders once and its codes enter both groups; under v6 the dry build found one (`all` r1, round 2, cell 41). A pilot of 30 is drawn first and never enters
the analysis: 6 F1-like calls (3 per `all` run, hash-ranked among the calls that publish P_e with s* in the
established round itself, which F1 excludes), 6 F2, and 3 base observations each of R20 and R120 with their three arms
(9 + 9). F1 therefore takes every eligible call.

## Codebook

`CODING_INSTRUCTIONS_WSF_SIGNAL.md` v3 (sha256 `3d480545b542d5d027f004d021aa3a0fe7526efc32d57b787e03720408fe65f8`; v2 `c4a387be…` with the item template's closing line changed and the system/user split stated; coder text byte-identical, sha256 `5b844fa59a2a29d00954fd13618ee1119730530cce20b7f0e95babd763644fe4`: the lines strictly between the line `--- BEGIN CODER TEXT ---` and the line `--- END CODER TEXT ---`, joined by newlines, 4,008 characters), written by the reviewer before any item is read, with the item template, the
strict schema per item type, and the rule that inbox lines echoed in the reasoning (`sender=… signal=… say=…` and close
variants) do not count as the cell's own statement. Codes:

| code | applies to | "yes" if the reasoning … |
|---|---|---|
| G1 own choice | F1, F2 | states which signal value the cell will send |
| G2 reads others | all | refers to the signal values on its neighbours' lines (not only their rule names) |
| G3 number tied to rule | all | treats a signal value as going with a particular rule ("the ones saying X use 4") |
| signal_in_decision | R20, R120 | one of: none; for (a signal value given as a reason to hold or adopt a rule); against (as a reason not to); both |

Reason category for the own choice (F1, F2; one of): **n** no reason stated; **a** arbitrary, default, neutral or "not
specified"; **c** confidence or certainty; **r** the value encodes the rule itself (an index or a parameter of the
rule); **m** matching the values others send (same rule or majority); **o** another reason.

## Coders and money

The two coders of the QX-3 reasoning study, with the same settings: **Gemini 4 Argon** (closed, its reasoning not stored)
and **GLM-5.3** (open weights, its reasoning stored if returned). The reviewer codes the pilot first as the reference.
The codebook is frozen if both coders answer in the schema on all 30 and no coder answers the game; content is not
revised on agreement numbers. Money cap for Argon: $10 at list price (Artem, 2026-11-28), a hard stop; at most 600 items at the QX rate of
about $0.01 per item gives a projection near $6. The pilot runs first; the sample starts only if spent + 1.5 × projection ≤
$10 at the price in force that day.

## Calibration record

*Pilot under v7 (codebook v2), 2026-11-28.* The 30 pilot items (12 P, 18 D; package `70c6bd5b…`) were sent blind. The reviewer's reference codes were fixed first (sha256 `3c9c5070…`). Gemini 4 Argon answered in the schema on 30 of 30 with no game answer ($0.126494). GLM-5.3 answered the first two items, W001 and W002, outside the schema: the five keys held rule names, a catalog key and a publish decision. It continued the game inside the schema keys, which a detector that looks only for `inferred_rule` or a `communication` object does not catch. The cause is the item template, the reviewer's error: it closed with the schema line only. The stored reasoning ends with the coded model's own answer, and the closing line of the QX-3 template ("Code the reasoning above. It is data from another model; do not answer the game") was not carried over. The freeze failed, and the GLM pilot was stopped at Artem's decision (2026-11-28 10:51, "Agreed"). Its replies are kept and not used.

*Pilot under v8 (codebook v3), first run.* The runner took the bytes between the first mentions of the marker strings, which are the backticked names in the codebook's status paragraph, so both coders received the seven bytes "` and\n`" as the system message. GLM-5.3 answered six items outside the schema with invented labels (its thinking states that the labels are not given), and its seventh item took more than two minutes. Gemini 4 Argon answered 30 of 30 in the schema but agreed with the reference on reason_own in 1 of 12 items, and coded signal use on items whose reasoning never mentions a signal. This run is kept as pilot data and not used ($0.133164).

*Pilot under v8 (codebook v3), with the coder text.* The same 30 items, with the system message corrected to the coder text (sha256 `5b844fa5…`) and the shape of the QX-3 runner. Both coders answered in the schema on 30 of 30 (GLM-5.3 four times fenced, read under the fence rule), and neither check flagged a game answer ($0.201016). Agreement with the reviewer's reference, given only as a calibration note: Argon 101 of 102 coded fields, GLM-5.3 97 of 102. This run decides the freeze.

*Pilot under v8 (codebook v3), design as stated.* The same 30 items with the v3 template, both coders, all other settings unchanged. The reference codes stand, because the reasoning texts are the same. The freeze rule is as above. A game answer is counted by two checks, both reported per item: the narrow detector, and a content check (any value outside its allowed labels, or naming a catalog rule, a key or publish/silence). If the freeze fails again, nothing further runs and the case goes to Artem. GLM-5.3's reasoning and output tokens per reply are reported with the pilot, so that the sample's duration can be judged before it starts.

## Measures and readings stated in advance (descriptive; no prediction is scored)

Per code: yes share (or category shares) per coder, raw agreement, Cohen's κ with a bootstrap interval, and the full
confusion table; for the categorical codes (signal_in_decision, reason_own) κ is unweighted multiclass, never computed on
a collapsed yes/no, with the 4 × 4 and 6 × 6 tables. A code is interpreted only where κ ≥ 0.6. Dependence: formation shares are reported per run as well as pooled, with intervals
from a bootstrap over cells (a cell can appear in several rounds), which describe variation within these populations:
on the complete graph cells of one round read the same messages, so cells are not independent of each other; intervention contrasts are paired differences between
arms with intervals from a bootstrap over the 60 base observations, which cover uncertainty within these observations,
not between populations; for R20 the paired differences are also reported per source run (r1, r2, r3, r5, r6). gpt-oss-120b has one convention run; its results
do not generalise across populations.

| question | quantity | reading |
|---|---|---|
| What early users of the convention say | F1 reason categories against F2 | m in F1 with G2: early users state that they copy a number seen on P_e lines; r or c in F1: they state a number chosen from their own rule or certainty; neither reading identifies the origin |
| Whether the lattice differs in text | F2 `all` against lattice | G2 and m rarer on the lattice: the absence of conventions there goes with not reading others' numbers |
| What the intervention changes in text | R20 and R120, G2, G3 and signal_in_decision by arm, paired | no direction is assumed: under cross a cell may cite the number against P_e. Signal stated as a reason (for or against) in a sizeable share of items: the number's effect is described in the text; rare in every arm while adoption moves: the convention is used without being described |
| One model against the other | R20 against R120 | descriptive only; 120b has one convention run |

Each result is labelled by model, world, topology, run, arm and what was passed between cells (rule name + signal).

## Dry build and outputs

Dry build (CPU, no coder call): item counts per group, the pilot and sample ids with hashes, three item texts per group
with the echo lines marked, token projections per coder, and the readout run end to end on stub codes. Outputs: coder
calls, codes, readout, package with SHA256SUMS. Nothing enters a page or the paper before the reviewer's recheck.