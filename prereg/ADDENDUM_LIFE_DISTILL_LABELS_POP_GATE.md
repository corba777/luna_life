# Addendum — distillation step 1b: format-gate blocks and row fields

**Status:** written by the reviewer on 2026-12-06, after the lock of `AMENDMENT_LIFE_DISTILL_LABELS_POP.md` (sha256 `d123acab3398f2fbd4bb3b86dcd97c3060cfd605f2c98658818ab67acdf0e0d2`) and before any call. It changes execution and record fields only. The amendment and `ADDENDUM_LIFE_DISTILL_LABELS_POP_MEASURES.md` (`7f814e48…`) are not edited; this file is read beside them.

1. **Gate blocks.** The amendment applies the 2 % format gate per stratum. The draw has strata of 1–3 states, which means 32–96 calls, where a single unparsed answer exceeds 2 %. The stored gpt-oss-20b battery had 1 unparsed answer in 2,960. Step 1a applied the same gate to blocks of 400–560 calls.
   - Here the gate is applied per block of topology × cell class: four blocks of 3,904 to 12,064 calls.
   - Rule: stop as soon as unparsed or truncated answers in a block exceed 0.02 × the block's expected calls, counting rows already kept.
   - Per-stratum counts of unparsed and truncated answers are reported.
2. **Row fields.** A row records:
   - `is_pe`: the teacher's rule is P_e, `shift_symbols(1);swap(2,3)` in world 1;
   - `is_prefix`: the teacher's rule is the prefix, `shift_symbols(1)`;
   - `matches_qwen`: the teacher's rule equals the stored Qwen rule of that state.

   The field name `matches_target` is not used in step 1b, because in step 1a it meant the adopt or abandon event.