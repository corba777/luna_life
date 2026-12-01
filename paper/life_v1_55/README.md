# Paper v1.55: the record behind the appendices

This folder holds the texts that the arXiv version v1.55 of the Life paper cites by sha256 instead of
quoting them. Every file is listed with its sha256 in `SHA256SUMS`.

- `locked/`: the locked prediction files of Appendix E (E.1–E.28), byte-identical to `prereg/`.
  E.25 is the H-PROV entry of the paper change log (`PAPER_LIFE_CHANGELOG_H-PROV_excerpt.md`: its heading, lock line and
  clarification, as quoted in Appendix E.25 of v1.54).
- `prompts/`: the full text of every prompt of Appendix B, one file per condition. Appendix B gives
  B.1 (`B1.txt`) in full and lists what every other prompt changes.
- `tables/`: tables moved out of Appendix F.
  - `F11abc_v1_54_full.md`: Tables F.11a–F.11c of v1.54 in full (all rows by world); v1.55 keeps the pooled rows and world 1 of Responses, medium.
  - `F14b_100cell.md`: Table F.14b of v1.54 (terms and E on the 100-cell basis); v1.55 gives its pooled values in one sentence.
  - `F15b_ITER_I3.md`: Table F.15b of v1.54 (ITER-I3: switch rate and stickiness by generation).
  - `F15d_Part_I.md`: Table F.15d of v1.54 (Part I: the 2 × 6 table) with the paragraph that followed it.
- `data/review_v153_data_2026-11-30/REPORT.md`: the data report cited in Appendix F.11; Items 1 and 2
  hold the rows by world that v1.55 drops from Tables F.11a–F.11c.
