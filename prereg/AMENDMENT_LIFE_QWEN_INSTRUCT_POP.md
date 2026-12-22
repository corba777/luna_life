# Amendment — Qwen3-4B-Instruct-2507 populations in world 1 (the base of Qwen-Craft-Crew-4B)

**Status:** LOCKED 2026-12-21 20:25 ET. No Instruct population call before the lock. The design is that of `AMENDMENT_LIFE_QWEN_CRAFTCREW_POP.md` (LOCKED v6, 7a04c810…) with the model replaced.

**Seen before this lock.** Craft-Crew `all` r1, rounds 1–20 (23 of 100 cells publish in round 1, all with a nonzero signal; no publication with signal 0 in 20 rounds; P_e named by no cell in rounds 1–19 and by one in round 20). Instruct single calls on stored states (`REPORT_LIFE_QWEN_INSTRUCT_SINGLE_2026-12-21.md`). The other three Craft-Crew runs were not seen.

## Label

Qwen3-4B-Instruct-2507 population · world 1 · rule name + signal passed · one example per cell · complete graph (`all`) and lattice (eight neighbours) · r1 and r2 of each · 80 rounds · 4 × 80 × 100 = 32,000 calls.

## Why

Craft-Crew is Instruct plus a LoRA adapter trained with a team reward in a crafting game. Craft-Crew's first run opens with nonzero signals, but in single calls on empty inboxes Instruct's 16 publications in 272 decisions were all nonzero too. Without populations of the base, nothing in the Craft-Crew runs can be credited to the adapter.

A difference between the two measures everything that training changed: game, prompts, length and reward together. It does not isolate the shared reward.

## Runs

- **As in the Craft-Crew amendment:** builder, prompts, examples, witnesses, inbox rules, response schema, decoder (temperature 0.7, top_p 0.8, top_k 20, min_p 0), context 36,864, max_tokens = min(32768, 36864 − prompt tokens − 16), EPOCH_LENGTH 81, retry rule, format stop, storage, interruptions, run order, server image and chat template.
- **Different:** the weights are Qwen3-4B-Instruct-2507 at revision `cdbee75f17c01a7cc42f958dc650907174af0554`, unmodified; the served name is `Qwen/Qwen3-4B-Instruct-2507`; the server seeds are `all` r1 2026122201, lattice r1 2026122202, `all` r2 2026122203, lattice r2 2026122204.
- **Start:** after the fourth Craft-Crew run has written DONE. If the Craft-Crew queue is paused or stopped, this queue does not start.

## Readouts

Inboxes for `all` are taken from all 100 cells minus the receiver; for the lattice, from the eight neighbours. Every readout is given per run, then pooled within topology, beside the same readout for Craft-Crew.

**T1. Start at round 1 (test).** Nonzero publications per round-1 decision, pooled over four runs: Craft-Crew − Instruct, 400 decisions each. Two-sided 95 % Newcombe interval (method 10, no continuity correction, unrounded bounds). Higher if the lower bound is above 0, lower if the upper bound is below 0, otherwise unresolved. Missing decisions are handled as in the Craft-Crew R1, with both models' missing slots completed separately. The interval covers calls on one fixed world, not other worlds or populations.

**T2. Publishing at round 1 (descriptive).** Publications per decision, and the share of publications that are nonzero. This separates speaking more often from choosing a nonzero signal.

**T3. Signal and the number in the rule (descriptive).** In Craft-Crew `all` r1, rounds 1–20, the signal often equals k in the `shift_symbols(k)` part of the sender's own rule. That was found after seeing the data. It is defined here before the other three Craft-Crew runs and all Instruct runs are seen.
- Measure: among publications whose rule contains `shift_symbols(k)`, the share with signal = k. Per run, for round 1 and for rounds 1–20 and 21–80.
- Reference: the same share when signals are shuffled among those publications within each round (1,000 shuffles, seed 0). It removes agreement that comes only from everyone using the same rule and digit.
- Craft-Crew `all` r1, rounds 1–20, is reported apart, as the run in which it was found.

**T4. Craft-Crew readouts R2–R5, for Instruct.** Signals over time by inbox type; convention under the pinned scorer over rounds 1–20, 1–80 and ten-round windows; x and witnesses on P_e at rounds 20 and 80, with the round-1 own-example fit; signal and rule.

**T5. Agreement on any rule (descriptive).** Per round, the most common inferred rule and the number of cells holding it; among publications naming it, the most common digit and its share. The pinned scorer compares only P_e and the prefix and cannot see agreement on another rule.

## Reading

- **T1 higher:** Craft-Crew opens more often than its base on the same prompts.
- **T1 unresolved or lower:** the opening seen in Craft-Crew is not shown to come from the adapter.
- T3 and T5 describe what the signals are tied to and what the population settles on. Neither shows that a convention helps the cells find P_e.

## Limits

One world; two replicates per topology; one decoder; one checkpoint of one adapter on the Craft-Crew side.

## Gates

1. Before the first model call, the launcher is run on the stub with this model's settings. All 200 round-1 prompts equal those of the Craft-Crew runs, and the request body differs from Craft-Crew's only in the model name. The sha256 of the weight files, code and this file go into a pins file.
2. Run; round-20 readouts per run; full report with Craft-Crew after the last run. The runs go into the viewer for their full length.