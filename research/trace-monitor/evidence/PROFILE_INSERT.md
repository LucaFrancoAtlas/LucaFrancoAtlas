### ATLAS — Minimal Composable Trace Monitor

Independent research prototype for exact, composable verification of bounded temporal contracts.

- **Mathematical result:** derives exact minimum state counts of `8K + 3` for current verdicts and `12K + 5` for composable monitoring within a defined contract family.
- **Composition:** combines adjacent trace summaries without rereading their source events and supports incremental point updates and interval queries.
- **Reproducible evidence:** 792,607 ordered state products, 7,571,388 contract evaluations, and 3,963,035 generator-associativity checks across seven thresholds. At K = 64, 773 states support 8,580 contracts.

Written proofs, executable checks and Linux/Windows results. Research prototype; formal Lean verification, external review and general performance superiority remain open.

