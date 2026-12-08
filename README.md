# Luca Franco

**Independent AI Reliability & Software Verification Research**

Minimal reproductions, root-cause analysis and evidence-based verification. Public findings at OpenAI, Google DeepMind and CrewAI.

*Evidence over assumptions. Correctness over confidence.*

Open to research collaborations and opportunities in AI reliability and verification.

## Selected Findings

| Project | Finding | Evidence |
| --- | --- | --- |
| OpenAI | Approval-state integrity | [#6072](https://github.com/openai/openai-agents-python/issues/6072) → [#6237](https://github.com/openai/openai-agents-python/pull/6237) |
| OpenAI | Parallel usage attribution | [#6314](https://github.com/openai/openai-agents-python/issues/6314) → [#6323](https://github.com/openai/openai-agents-python/pull/6323) |
| OpenAI | Guardrail result preservation | [#5567](https://github.com/openai/openai-agents-python/issues/5567) → [#5634](https://github.com/openai/openai-agents-python/pull/5634) |
| OpenAI | SQLite session-history integrity | [#6423](https://github.com/openai/openai-agents-python/issues/6423) → [#6449](https://github.com/openai/openai-agents-python/pull/6449) |
| Google DeepMind | Mathematical counterexamples ($n = 14, 286$) | [#8191](https://github.com/google-deepmind/formal-conjectures/issues/8191) → [#8225](https://github.com/google-deepmind/formal-conjectures/pull/8225) |
| CrewAI | Retry semantics and side-effect tests | [#9799](https://github.com/crewAIInc/crewAI/issues/9799) (open) |

Linked fixes were authored by maintainers; #6449 credits my report and rollback example and adapts MansurPro's patch.

**Further merged OpenAI contributions:** Tests [#6271](https://github.com/openai/openai-agents-python/pull/6271), [#6276](https://github.com/openai/openai-agents-python/pull/6276) · Supporting analysis [#6258](https://github.com/openai/openai-agents-python/pull/6258), [#6288](https://github.com/openai/openai-agents-python/pull/6288), [#6298](https://github.com/openai/openai-agents-python/pull/6298) · Docs [#6489](https://github.com/openai/openai-agents-python/pull/6489), [#6490](https://github.com/openai/openai-agents-python/pull/6490), [#6516](https://github.com/openai/openai-agents-python/pull/6516).

## Responsible Disclosure

**OpenAI Agents SDK (JS):** Responsibly disclosed finding acknowledged and addressed in [v0.23.1](https://github.com/openai/openai-agents-js/releases/tag/%40openai%2Fagents%400.23.1). Details limited.

**OpenAI Agents SDK (Python):** Separate open session-semantics discussion: [#6567](https://github.com/openai/openai-agents-python/issues/6567) (not a security claim).

## Independent Research

- **[ATLAS — Minimal Composable Trace Monitor](research/trace-monitor/README.md):** AI-assisted prototype deriving exact minimum state counts for bounded trace contracts: $8K + 3$ for current verdicts, $12K + 5$ for composable monitoring. At $K = 64$: 773 states, 8,580 contracts. Written proofs, executable checks and Linux/Windows results; Lean verification and external review open.
- **[Mathematical Verification (`a18-6-5-beweis`)](https://github.com/LucaFrancoAtlas/a18-6-5-beweis):** Computer-assisted result $A(18,6,5) \le 71$, with computational certificates and a documented independent re-check; not peer-reviewed or Lean-verified.
