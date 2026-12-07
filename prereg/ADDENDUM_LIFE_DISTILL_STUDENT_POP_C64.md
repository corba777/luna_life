# Addendum — distillation step 2: concurrency 64

**Status:** written by the reviewer on 2026-12-07, after the dry build and before any call. It changes execution only. The locked amendment `AMENDMENT_LIFE_DISTILL_STUDENT_POP.md` (sha256 `36cc3260d0ec1299c7a251b4c6edfc0203b6db6a943b53689babd13a7d70199d`) is not edited; this file is read beside it.

**What is corrected.** The amendment says the student server runs "at the concurrency of its v2 runner". That wording is the reviewer's error. In the T10 battery, runner v2 (`e1efa67b…`) is the runner before the pause, at 16 concurrent requests (114 and 120 rows per arm). The resumed part (`ADDENDUM_LIFE_QWEN_BATTERY_T10_RESUME.md`) ran at 64 concurrent requests, with the server's `--max-running-requests 64`, and wrote 2,846 and 2,840 rows per arm. The intended setting is the one under which the T06 arm was mostly produced.

## Change

1. **Concurrency 64.** The step-2 server is the stored Qwen3-4B-Thinking T06 launch with `--max-running-requests 64`, unchanged, and the client pool has 64 workers. This is the stored launch with no exception.
2. **Why it does not change the student.** Every request body is a pure function of (state, i) and does not depend on the concurrency. The T10 recheck found no difference between the rows at 16 and at 64 in parse rate (1.00 and 1.00) or median completion tokens (6,342 and 6,371 at T06; 6,429 and 6,499 at T10).
3. **Rate.** At 16 concurrent requests the T10 battery ran at about 102 calls per hour, so 8,000 calls would take about 78 hours. The runner logs the first hour's rate at 64.

**Reuse, confirmed as in the dry build.** The stored population answers do not count toward N = 8, because the stored request body is not byte-equal to the new one (`min_p` and `presence_penalty` are written `0.0` there and `0` here), and the stored population server ran at context 36,864, not the T06 launch's 40,960. Step 2 is 8,000 new calls, i = 0–7.

Nothing else changes: states, N, sampling, gates, measures and output paths.