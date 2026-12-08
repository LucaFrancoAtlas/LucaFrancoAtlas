# ATLAS — Minimal Composable Trace Monitor

Research prototype for exact summaries of a restricted family of finite-word temporal contracts. One summary supports an entire parameterized family of verdicts and can be combined with summaries of adjacent intervals without reading their source events again.

## Mathematical result

For an integer threshold K >= 1, the written argument in [PROOF.md](PROOF.md) derives:

| Task | Exact minimum distinguishable classes |
|---|---:|
| Current verdicts only | 8K + 3 |
| Composable monitor | 12K + 5 |

The contract family has 2(K+1)(K+2) members. At K=64, 773 composable states support 8,580 contracts. The state bound implies a theoretical 10-bit fixed-width encoding; it is not the memory footprint of this Python implementation. The ordered operation satisfies S(uv) = S(u) * S(v), and any two distinct states can be distinguished by a contract with at most one appended symbol.

The alphabet is P (prepare), E (effect), S (stop), C (observed close), N (neutral). C is a sticky model flag, not proof of actual completeness. The monitor has three model-relative verdicts: VERIFIED, VIOLATION, UNKNOWN.

## Reproduce

Python 3.10+; standard library only. From the repository directory:

```sh
python demo.py
python audit_results.py
python final_test.py --quick --out new_quick.json
python final_test.py --out new_full.json
```

The full benchmark may take substantially longer than the quick test. It executes only local finite-word mathematics; no external service or accounts are involved.

## Evidence available now

| Check | Result |
|---|---:|
| Ordered state products, seven thresholds | 792,607 |
| Pairwise distinguishability, seven thresholds | 395,530 |
| Contract evaluations at representatives | 7,571,388 |
| Generator associativity checks, stricter Linux quick run | 3,963,035 |
| State triples covered by the written induction, not separately executed | 524,326,403 |

The previous composition test completed on Windows (12.30 s total) and Linux. The stricter Linux quick test completed with PASS_LOCAL_MATH; its four source hashes match this package. The subsequent full Linux attempt passed the algebra stage but timed out during the larger performance benchmark, so it is not a completed full run. The new Windows full run remains pending.

### Historical performance, not a superiority claim

Windows composition test, one million events, dense overflow-prone distribution, 100 edits, median of three runs including index construction:

| Method | Time |
|---|---:|
| Native rescan | 151.8744 ms |
| Incremental position index | 73.7219 ms |
| ATLAS block tree | 10.4375 ms |

The 7.06x factor versus the position index is limited to this earlier workload. The new quick test with a stronger generic block-tree baseline and non-overflow cases does not show general superiority. Raw reports are in `evidence/`. `audit_results.py` checks the report arithmetic and source binding, not the authenticity of the machine that produced the reports.

## Boundaries

This is not a live MCP integration, security scanner, authenticated evidence system, or production-ready verifier. The code retains raw input bytes. It supports point substitutions and interval queries, not arbitrary insertion/deletion. The proof is written mathematics; Lean has not been run. Automata minimization and dynamic regular-language evaluation are established; priority and independent external review remain open. No external performance or novelty claim is made.

See [PREVIOUS_PROOF.md](PREVIOUS_PROOF.md), [PROOF.md](PROOF.md) and [EVIDENCE.md](EVIDENCE.md).
