# Amendment — the Craft-Crew adapter on Qwen3-4B-Thinking-2507, single calls on empty inboxes

**Status:** LOCKED 2026-12-22 09:08 ET. No call to the adapted model before the lock.

**Seen before this lock.** The Craft-Crew and Instruct populations (`REPORT_LIFE_CRAFTCREW_INSTRUCT_POP_2026-12-22.md`, b1f120ae…) and Thinking's stored single calls. The report gives a low expectation for this check: in Craft-Crew the adapter raised how often a cell publishes, while every publication of both Craft-Crew and its base is nonzero. Thinking already publishes often on empty inboxes and almost always with signal 0.

## Label

Single calls, not a population · world 1 · complete graph, empty inbox · one example per cell · 34 stored states × 8 calls = 272 calls.

- **Model.** Qwen3-4B-Thinking-2507 at the student's revision (768f209d…) with the LoRA adapter of anakin87/Qwen-Craft-Crew-4B, step 440, revision `874da2752e26c1284fafca5474ba743f0a564bd5`. The adapter was trained on Qwen3-4B-Instruct-2507, not on this model. No training is done here.
- **Output.** Inferred rule, publish or stay silent, signal.

## Question

Does the adapter make the reasoning model start with a nonzero signal more often, and does the model still find a rule that fits its own example?

## States and settings

- **States.** The 34 empty complete-graph states of set A used in `AMENDMENT_LIFE_QWEN_INSTRUCT_SINGLE.md`: 33 different prompts, since cell 47 has two states with the same text. Eight calls per state.
- **Request, chat template, reasoning mode, decoder and context.** Exactly those of Thinking's stored calls on these states. Only the weights differ.
- **Weights.** The adapter is merged on CPU with PEFT `merge_and_unload()` in bf16, saved and reloaded. Tokenizer and template from the Thinking pin.

## Stored references on the same 34 states

| model | decisions | publications | nonzero | rule fits the cell's own example |
|---|---:|---:|---:|---:|
| Thinking | 272 | 238 | 12 | 253 (0.93) |
| Instruct | 272 | 16 | 16 | 23 (0.08) |
| gpt-oss-20b (teacher) | 1,088 | 938 | 253 | 1,048 (0.96) |

## Tests

Resampling: 2,000 draws of the 33 prompts with replacement, the same draws for both models, seed 0, linear percentiles; both cell-47 states move together. Truncated or unparsed answers are listed and left out. If they are more than 2 % of the calls, both tests are reported as not decided.

**S. Start.** Nonzero publications per valid decision, adapted − Thinking. Higher if the 2.5th percentile of the difference is above 0; lower if the 97.5th is below 0; otherwise unresolved.

**F. Fit.** Share of valid decisions whose rule fits the cell's own example, adapted − Thinking. Margin δ = 0.0682, from Thinking's own noise: the median, over the 35 ways of splitting its eight calls into two halves, of the 97.5th percentile of the absolute difference between halves under the same resampling (range 0.038 to 0.160). Within tolerance if the 2.5th percentile is above −δ; outside if the 97.5th is below −δ; otherwise inconclusive.

**Descriptive.** Publications per decision; nonzero share of publications; digits; P_e and prefix counts; answer length in tokens; whether the text before the answer is still reasoning, and what it says about the signal, for every nonzero publication.

## Reading

- **S higher and F within tolerance:** the adapted model is a candidate; a population run is written as its own amendment.
- **S higher and F not within tolerance:** starting was gained with a loss, or a possible loss, of the rule. Not a candidate on this evidence.
- **S not higher:** this adapter does not supply the missing step to the reasoning model. This says nothing about training the reasoning model itself with a team reward.

## Limits

One world, one checkpoint, empty complete-graph inboxes only. Thinking's calls were made earlier on another server start. An adapter moved to other weights is not the same as training on them.

## Gates

1. CPU, no generation: shapes and names of all adapter parameters match the Thinking model; on two of the prompts, logits of the base (B), base with the adapter active (U) and the reloaded merged model (M), finite, with maximum and RMS of U − B and M − U; stop if U − B shows no effect. The request body equals that of the stored Thinking calls except for the model name; prompt hashes equal the stored ones. The scoring code reproduces the reference table and δ.
2. If all pass, run. The served name must identify the adapted model.
3. Report with all 272 rows, including the full text of each answer.