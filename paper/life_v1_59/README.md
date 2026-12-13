# Paper v1.58: the record behind the appendices

This folder holds the texts that the arXiv version v1.58 of the Life paper cites by sha256 instead of
quoting them. Every file is listed with its sha256 in `SHA256SUMS`.

- `locked/`: the locked prediction files of Appendix E (E.1–E.31), byte-identical to `prereg/`.
  E.25 is the H-PROV entry of the paper change log (`PAPER_LIFE_CHANGELOG_H-PROV_excerpt.md`: its heading, lock line and
  clarification, as quoted in Appendix E.25).
- `prompts/`: the full text of every prompt of Appendix B, one file per condition. Appendix B gives
  B.1 (`B1.txt`) in full and lists what every other prompt changes.
- `tables/`: tables moved out of Appendix F.
  - `F11abc_v1_54_full.md`: Tables F.11a–F.11c of v1.54 in full (all rows by world); v1.57 keeps the pooled rows and world 1 of Responses, medium.
  - `F14b_100cell.md`: Table F.14b of v1.54 (terms and E on the 100-cell basis); v1.57 gives its pooled values in one sentence.
  - `F15b_ITER_I3.md`: Table F.15b of v1.54 (ITER-I3: switch rate and stickiness by generation).
  - `F15d_Part_I.md`: Table F.15d of v1.54 (Part I: the 2 × 6 table) with the paragraph that followed it.
- `data/review_v153_data_2026-11-30/REPORT.md`: the data report cited in Appendix F.11; Items 1 and 2
  hold the rows by world that v1.57 drops from Tables F.11a–F.11c.
- `data/dro_clean/answers.jsonl`: the clean informed-individual answers and token counts (the Output shape
  block removed). No reasoning text is included.
- `data/oss20_continue80/`: gpt-oss-20b, world 1, lattice and complete graph, r1 and r2, rounds 1–80.
  Each run has `cell_states.jsonl` and `rule_history.json`.
- `data/nc120/`: gpt-oss-120b, world 1, no channel, r1–r4. Each run has `cell_states.jsonl`.
- `data/nc20/`: gpt-oss-20b, world 1, no channel, r1–r4, rounds 1–20. Each run has
  `cell_states.jsonl` and `rule_history.json`.

Every file in this folder except this README, `SHA256SUMS` and `data/nc20/` is the same bytes as in
`paper/life_v1_57/`. The draft cites `paper/life_v1_58/`.
Appendix E prints the first 16 characters of each sha256; the full hash is in `SHA256SUMS`.
