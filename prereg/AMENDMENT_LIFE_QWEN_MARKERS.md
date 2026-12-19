# Amendment — Qwen population with eight scripted marker cells (complete graph)

**Status:** LOCKED 2026-12-19 16:45 ET as v2, after the agent's CPU dry build of v2 (zip 0f1e660cad550ce1f968e185fe8039b565a04b50904d34ff402f1960ca1b38d3; marker draws, schedule, round-2 prompt, 92/92 round-1 prompt identity, release and pure-run readouts checked by the reviewer). No model call before the lock. Execution fixes before the first run (readout-6 bins aligned to the stored table, parse-failure and retry logging, request and server parity) change no definition here. v2 follows an outside review of v1 (ChatGPT via Artem, judged on the merits; its 13 synthetic checks rerun by the reviewer and passed). v1 is kept as `AMENDMENT_LIFE_QWEN_MARKERS.v1_4e1d1142.md`.

## Label

Qwen3-4B-Thinking-2507 population, world 1, 100 cells on the complete graph (every cell sees every message published in the previous round by the other cells), 20 rounds. What passes between cells: a published message naming a rule and carrying a signal 0–7, as in the same-design runs. In rounds 1–10, eight cells are scripted markers that make no model call and publish `shift_symbols(1)` with signal 4. From round 11 they are ordinary Qwen cells. Two runs.

## Why

The student and the teacher start from the same single-call data but end in different populations. On the complete graph, gpt-oss-20b forms a convention in 7 of 8 runs. In both live Qwen runs, no nonzero signal is left after round 4. The recheck of the signal simulator (RECHECK_LIFE_SIGNAL_SIM_v3_2026-12-19.md) found, in the stored single calls on complete-graph states, candidate mechanisms at three stages:

- **Start.** On an empty inbox, the teacher publishes a nonzero signal on 253/938 = 0.27 of its publications and Qwen on 12/238 = 0.05.
- **Growth.** Take publications of the prefix where 8 or 9 prefix messages carry signal 4, 4 is the most common nonzero value on the prefix, and those messages are under a fifth of the prefix messages. The cell publishes 4 at these rates: Qwen 59/285 = 0.207 [0.160, 0.257] (51 states), the teacher 739/1,244 = 0.594 [0.558, 0.628] (63 states). Bootstrap over states, 2,000 draws, seed 0; all of these states are from set B.
- **Keeping.** When 20 or more same-rule messages carry the value and they are over 0.8 of the rule's messages, the rates are 0.99 (5,648) and 0.98 (897).

Single calls cannot say what a Qwen population does once it is past the start. From round 3 on, the expected states (for example 19 marks among 59 prefix messages) have no stored Qwen observation. This run supplies marks by construction and observes the population's response, both while marks are supplied and after.

The simulator was not validated (`AMENDMENT_LIFE_SIGNAL_SIM.md` v3, 2a74786c…), so it plays no part in this design.

## Design

- **Population and prompts.** The same as the two live Qwen complete-graph runs (`runs/life_dr_qwen/all/r1`, `r2`): same runner, prompts, server settings, witnesses (the 25 cells holding examples that separate P_e from the prefix), round count, publication rules and exclusion of a cell's own message from its inbox. Ordinary cells' prompts must differ from that runner's only in the messages their inboxes contain.
- **Markers.** Eight cells are drawn without replacement from the 75 non-witness cells. The draw uses its own seed per run, independent of the generation seeds, and positions are logged. A marker takes the place of that cell; it is not an extra sender. In rounds 1–10 each marker publishes every round, with no model call, a message naming `shift_symbols(1)` (the prefix, which 71–75 of 75 non-witness cells hold in every round of the live Qwen runs) and signal 4. Its message carries its own sender ID and the round's generation field, in the same format as any other message. From round 11 a marker is an ordinary Qwen cell; its one-step memory shows the prefix as published in round 10.
- **Exposure schedule.** Decisions in round 11 still see the markers' round-10 messages (8 scripted lines for ordinary cells, 7 for each former marker). Round 12 is the first round with no scripted message in any inbox.
- **Why eight.** Live round 1 has 59–62 prefix publications. With eight of those cells replaced by markers, a round-2 prefix publisher sees about 60–65 prefix messages. Of these, 8 carry 4 from the markers, plus X from ordinary cells that initiated a 4 in round 1. The stored support for Qwen is at 8–9 marks (9: 54/255; 8: 5/30; no observation at 7 or at 10–19 under a share of 0.2). In the live runs, round 1 had 1–4 nonzero signals of about 82 publications, and the stored initiation rate is 0.045 with value 4 at 0.55. So X is expected to be about 1, and X ≤ 1 (round-2 count 8 or 9) is the most likely outcome. With nine markers only X = 0 would be supported.
- **Why signal 4 and the prefix.** 4 is the value in the stored growth cell. The prefix is the rule most cells hold, so the mark reaches the largest audience, and the markers barely change the rule layer (checked by readout 2).
- **Runs.** Two runs, in sequence. Where the runner allows, examples and queries use the seeds of r1 and r2, so each run is paired with a pure run without markers. Otherwise new seeds are used, the comparison is labelled unpaired, and one stored seed is replayed separately to check prompts are identical. Per run: 1,920 model decisions (92 × 10 + 100 × 10) and 80 scripted sends.

## Readouts (locked before any model call)

"Ordinary cells" means the 92 non-marker cells in every round, including rounds 11–20. The prefix is written E. Each readout is reported per run first, then pooled, with numerators and denominators. Parse failures and retries are logged with their effect on denominators. A zero denominator gives NA.

1. **Growth, round 2.**
   - The share of ordinary cells' round-2 prefix publications that carry 4. All of them are kept in the denominator, with a Wilson 95 % interval computed from exact counts and shown rounded.
   - For each publication, the inbox it saw: number of E messages, number of E messages with 4, their share, and whether 4 is the unique most common nonzero value on E, tied, below another value, or absent.
   - **Supported subset:** publications whose inbox had 4 as the unique mode on E, 8 or 9 such messages, and a share strictly below 0.2. Report its numerator, denominator and coverage of the full denominator.
   - Locked comparison, on the supported subset: its Wilson interval contains 59/285 → "compatible with the student's single calls"; it contains 739/1,244 → "compatible with the teacher's"; both or neither is reported as such. On the full denominator, the same comparison is reported with the label "extrapolation" for the part outside the supported subset. If coverage is zero, the full result is still reported, labelled extrapolation.
   - Wilson intervals are descriptive here: cells share a board, publication is selective, and the references carry their own sampling error.
2. **Uptake, rounds 1–20.** For each round:
   - K_t = ordinary E publications with 4, N_t = ordinary E publications, K_t / N_t and K_t / 92;
   - the publication rate N_t / 92 beside the pure runs' rate over the same 92 cell IDs;
   - the same shares for P_e and other rules;
   - from round 11, the former markers' publications, shown separately.
3. **Round-10 majority** (in a run): K_10 / N_10 ≥ 0.5 (the dominance threshold of the earlier amendments).
4. **Round-20 majority after release** (in a run): K_20 / N_20 ≥ 0.5. Also reported: the last unbroken run of rounds with K_t / N_t ≥ 0.5 within rounds 12–20, and any round in 12–20 in which no publication of the 100 cells carries 4 on E. A late majority (only at round 20) is reported as such.
5. **Rule specificity, rounds 2, 10, 12 and 20.**
   - G_t as defined in `AMENDMENT_LIFE_SIGNAL_SIM.md` v3, kept for comparability.
   - Δ₄,t = Pr(4 | E, published) − Pr(4 | P_e, published), with both denominators, over all publications and over ordinary cells (NA if either rule has no publication). Δ₄ separates a 4 tied to E from a 4 on every rule, which G_t does not.
   - Dominance, the P_e share of the leading value's messages, and nonzero share.
6. **Exposure and one-step response.** For rounds 11 and 12, the distribution of ordinary E publishers' inboxes over the cells of the stored count × share table, with the response (share publishing 4) in each cell.
7. **Baseline.** Readouts 2, 5 and 6 for the live pure runs r1 and r2 over the same 92 cell IDs. Their known values are the nonzero counts per round in the Life overview: 1–4 at round 1, 0 from round 4.

## Prospective hypotheses (not derived predictions)

These are triggered by the round-10 board: all round-10 E messages, markers included.

- If at least 20 carry 4 and their share is at least 0.8 (exactly 0.8 counts as high; the stored high cell is share ≥ 0.8), the stored one-step rate is 0.98. Hypothesis: round-20 majority after release.
- If their share is below 0.4: hypothesis, no round-20 majority after release. Most such boards lie in count × share cells with no stored Qwen observation, so this is not a derived prediction.
- Otherwise, including a missing denominator: no hypothesis.

## Readings fixed in advance

- **No round-10 majority, round-2 rate compatible with 0.207:** under supplied marks the student does not grow them. Distillation would have to teach repeating a mark carried by a small cluster, not only starting one.
- **Round-10 majority, no round-20 majority after release:** the student grows a mark while it is supplied but does not keep it without the supply.
- **Both majorities:** with ten rounds of supplied marks, a Qwen population grows the mark and keeps it after withdrawal. The supply helps both start and growth, so this does not show that teaching initiation alone would suffice. A later contrast with markers active in round 1 only would test that.

A convention on the prefix is a convention on the wrong rule. It answers the signal question only. The rule question (Qwen cells do not adopt P_e on the complete graph) is separate and is not addressed here.

## Limits

- The stored single calls answer states from gpt-oss-20b runs, with inboxes unlike a Qwen population's in other ways. Readout 1 tests this transfer only where it is supported.
- Eight cells and ten rounds is one setting. Nothing is said about smaller seeds, a single pulse, or markers on P_e.
- Two runs. A split outcome (one run reaches a majority, one does not) is reported as split.

## Gates

1. **Dry build, no model call, on the real code path with a stub server.** This includes server start, and server removal before DONE. Show:
   - marker draws and positions for both runs, with the draw seed;
   - per run, 1,920 scheduled model decisions, 80 scripted sends and no model call for a marker in rounds 1–10;
   - one round-2 prompt of an ordinary prefix publisher with the eight marker messages visible. Sender IDs and generation fields must be correct, each message's rule and signal must come from the same previous-round publication, and the cell's own message must be absent;
   - for matched seeds, a byte comparison of all 92 ordinary cells' round-1 prompts with the stored pure run;
   - the release: a former marker's round-11 memory line, scripted lines visible in round 11, none in round 12;
   - the readout code run on the stored pure runs r1 and r2 over the 92-ID mask, reproducing their nonzero counts for rounds 1–5.
2. Lock: this file gets status LOCKED; the runner, readout code, marker-draw seeds and generation seeds are pinned.
3. Runs 1 and 2 in sequence; readouts as above, whatever the outcome.