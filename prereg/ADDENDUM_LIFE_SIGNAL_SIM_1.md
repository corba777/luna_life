# Addendum 1 to AMENDMENT_LIFE_SIGNAL_SIM.md (v3, 2a74786ce0f217e9954d577247af864cbd4ecf93ae3914da8e92565d66a41cb8)

2026-12-19. Written after a second outside review (ChatGPT via Artem, REVIEW_LIFE_SIGNAL_SIM_v3.md; its ten checks rerun by the reviewer and passed) and before any simulated outcome was seen by the reviewer. It changes no locked definition, criterion or crossing. It states how one locked definition is read, adds diagnostics, and corrects a record line.

## 1. Which publications define v (reading of the locked text)

The locked layer sends a publication to the initiation step whenever no visible message names its rule with a nonzero signal. So v is the distribution of nonzero values among publications whose inbox has no nonzero signal on the published rule: empty inboxes, inboxes whose signals are all 0, and inboxes where nonzero signals appear only on other rules. This is the primary v. The run reports, per model, the selected counts by these three strata and by value, and confirms that no publication with a nonzero signal visible on its own rule is in v (the dry build reported 148 Qwen values while the first two strata hold 23 nonzero publications).

Sensitivity, labelled as such: M3 and the pure Qwen setting are also run with v from the first two strata only (23 Qwen values, weak, so the teacher's distribution is used as the locked fallback states), and with i estimated on the third stratum alone reported beside the locked i.

## 2. Diagnostics added

- Beside G₂₀ in M1 and M2: G₂₀ computed on ordinary (non-marker) cells only, and the number of markers placed on witnesses. G₂₀ as locked is the directional round-20 convention.
- For pure Qwen and M3: the round of first appearance of a nonzero value and the round of its last appearance, so that seeding and persistence are reported apart.
- The single-exposure diagnostic reports Pr(signal = d) for d = 1 and d = 4 separately, with the predicted difference (1 − c(1)) · i · (v₄ − v₁) beside the observed one.
- The run log records the time it received v3, the bin merge order of c(m) (an undersized m = 1 bin merges upward), and whether the bin map is recomputed in each bootstrap draw.

## 3. Correction

In the dry-build record of v3, gpt-oss-20b i₀ is 388 / 1,955 = 0.1985 (0.198 at three decimals), not 0.199.

## 4. Reading

The note in v3's Readings that the pure Qwen check "passes for any c" when i is close to 0 is too strong: Qwen's i₀ on empty inboxes (0.045) is about 124 times its i, so round 1 seeds nonzero values with high probability, and whether they persist depends on copying. The pure Qwen endpoint combines seeding, propagation and extinction; it does not identify the response to a single marker by itself.