# Addendum — distillation step 1b: wording of the descriptive measures

**Status:** written by the reviewer on 2026-12-06, after the lock of `AMENDMENT_LIFE_DISTILL_LABELS_POP.md` (sha256 `d123acab3398f2fbd4bb3b86dcd97c3060cfd605f2c98658818ab67acdf0e0d2`) and before any call. It changes no state, call, gate or label. It states exactly what three descriptive measures of that amendment can and cannot say. The amendment is not edited; this file is read beside it.

1. **Teacher against Qwen.** The stored populations hold one Qwen answer per state. So Qwen's action distribution in a single state is not estimated here. The comparison is between aggregate action rates over the same drawn states within a stratum (or reweighted across strata): the teacher's rate from 32 calls per state against the share of those states in which Qwen's one stored answer took the action. Per-state student distributions come from step 2.
2. **Intervals.** The bootstrap over states within strata describes variation over the drawn states. It does not describe uncertainty about new population runs:
   - neighbouring cells and successive rounds of one run are dependent;
   - the states come from four runs in one world.
3. **Coverage preview.** It is a preliminary measure of observed action overlap: the share of teacher probability on actions that Qwen's stored answers never took in the stratum. It is not the support gap of the student's policy. That gap needs repeated student answers per state, and it is measured in step 2.