# Amendment — TASK_LIFE_DR_TOPOLOGY: budget, second

Parents: `TASK_LIFE_DR_TOPOLOGY.md`, `AMENDMENT_DR_TOPOLOGY_BUDGET.md`.

## Cap


The launch already running took its stop from a constant in the runner that was committed before that launch. That constant is not re-read from a file or from the environment.

A resume runner, committed before it is used, continues after that stop. Completed series are skipped. The interrupted series replays from its own cache through the last completed round: no live request, and any cache miss aborts. The rules of all 100 cells at that round must match the saved history. Later rounds are live. The cumulative cost includes everything already spent. The other gates are unchanged: epoch length 21, the true rule and the example hash checked every round, and a separate cache for each replicate.
