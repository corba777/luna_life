# Addendum — distillation step 1a: resume the teacher labels at 64 concurrent requests

**Status:** written by the reviewer on 2026-12-06, after 471 of 31,200 new calls and before any label of the run was computed. Only the call counter, the rate and the format and reasoning gates had been read. It changes execution only. The locked amendment `AMENDMENT_LIFE_DISTILL_LABELS_GRID.md` (sha256 `f856285a022d0835d70e17206341c6a05ad64245a5f3daeccbad840553225fc3`) is not edited. This file is read beside it.

**Why.** At 16 concurrent requests the 31,200 calls take about 30 hours (about 1,030 calls per hour, GPU at 96 %, about 300 decoded tokens per second). gpt-oss-20b's answers are short (median 834 completion tokens), so the server is limited by the batch size, not by the KV cache. A larger batch is expected to raise the rate.

## Changes

1. **Pause.** The running labels run (runner `run_distill_labels_grid.py` `bb7c3478…`, waiter v3 `53d83899…`) is stopped. The rows written so far are kept as they are. A call in flight at the stop is lost, and its job is posted again on resume.
2. **Resume.** A new runner version resumes the run. It keeps every complete row already written and skips each (condition, cell, i) that has a row. It posts only the missing jobs, in the same order (sha256 of "dlg|<prompt_sha256>|<i>"). Every kept row must match its job's prompt sha256. A line that does not parse is moved to quarantine with a log line, and its job is posted again.
3. **Concurrency 64.** The resumed part runs at 64 concurrent requests, with the server's `--max-running-requests 64`. Every other launch field equals the stored gpt-oss-20b battery's launch, and the spec check verifies each of them: revision, image, context 36,864, mem fraction, reasoning parser, no chat template. Every request body is a pure function of (condition, cell, i) and does not depend on the concurrency.
4. **Row marker.** Each new row carries `"concurrency": 64`. Rows written before the pause carry no such field and were written at 16.

Nothing else changes: prompts, request bodies, K, the states, the gates (format, 2 % per condition, checked early; empty reasoning in the first 100 new rows of the resumed part), and the measures.

## Report

The labels recheck states the split: the rows written at 16 before the pause and the rows written at 64 after it. As a descriptive check, it compares their parse rate, median completion tokens and the rate of naming P_e in the conditions where both parts have rows.