# Luca Franco

**Independent AI Reliability & Software Verification Researcher**

I investigate where software behavior diverges from its intended guarantees, develop minimal reproductions and mathematical counterexamples, and evaluate whether proposed fixes address the underlying problem.

AI-assisted research · Reproducible testing · Mathematical reasoning · Evidence-based verification

*Evidence over assumptions. Correctness over confidence.*

Based in the Nuremberg region, Germany. Open to research collaborations and opportunities in AI reliability and verification.

## Start here — Research & Working Examples

| Project | What it demonstrates | Evidence |
| --- | --- | --- |
| [ATLAS — Minimal Composable Trace Monitor](research/trace-monitor/README.md) | Mathematical modeling, exact state minimization and composable monitoring | Written proof, Python implementation, executable checks |
| [Mathematical Verification](https://github.com/LucaFrancoAtlas/a18-6-5-beweis) | Computer-assisted combinatorial reasoning and certificate-based verification | Proof outline, scripts and computational results |
| [Selected upstream findings](#selected-upstream-findings) | Root-cause analysis, regression testing and technical communication | Public issues and linked maintainer fixes |

### ATLAS — Minimal Composable Trace Monitor

An AI-assisted research prototype for a restricted family of finite-word temporal contracts. The written mathematical argument derives exact minimum state counts: $8K + 3$ for current verdicts and $12K + 5$ for composable monitoring. At $K = 64$, 773 composable states support 8,580 contracts.

Try the [Python demo and reproducibility instructions](research/trace-monitor/README.md) (Python 3.10+, standard library only).

**Status:** Written proof and executable checks; Lean verification and independent external review remain open. No general performance-superiority claim.

### Mathematical Verification — A(18,6,5)

Computer-assisted result $A(18,6,5) \le 71$, with 39,176 computationally checked classes and a documented independent re-check.

[Inspect the proof chain, scripts and verification instructions](https://github.com/LucaFrancoAtlas/a18-6-5-beweis).

**Status:** Not peer-reviewed or Lean-verified. The original full independent re-check log is not yet available in the repository.

## Selected Upstream Findings

Public reports at OpenAI, Google DeepMind and CrewAI.

| Project | Finding | Evidence |
| --- | --- | --- |
| OpenAI | Parallel usage attribution | [#6314](https://github.com/openai/openai-agents-python/issues/6314) → [#6323](https://github.com/openai/openai-agents-python/pull/6323) |
| OpenAI | SQLite session-history integrity | [#6423](https://github.com/openai/openai-agents-python/issues/6423) → [#6449](https://github.com/openai/openai-agents-python/pull/6449) |
| Google DeepMind | Mathematical counterexamples ($n = 14, 286$) | [#8191](https://github.com/google-deepmind/formal-conjectures/issues/8191) → [#8225](https://github.com/google-deepmind/formal-conjectures/pull/8225) |
| OpenAI | Approval-state integrity | [#6072](https://github.com/openai/openai-agents-python/issues/6072) → [#6237](https://github.com/openai/openai-agents-python/pull/6237) |
| OpenAI | Guardrail result preservation | [#5567](https://github.com/openai/openai-agents-python/issues/5567) → [#5634](https://github.com/openai/openai-agents-python/pull/5634) |
| CrewAI | Retry semantics and side-effect tests | [#9799](https://github.com/crewAIInc/crewAI/issues/9799) (open) |

**Attribution:** Linked fixes were authored by maintainers; #6449 credits my report and rollback example and adapts MansurPro's patch.

**Further merged OpenAI contributions:** Tests [#6271](https://github.com/openai/openai-agents-python/pull/6271), [#6276](https://github.com/openai/openai-agents-python/pull/6276) · Supporting analysis [#6258](https://github.com/openai/openai-agents-python/pull/6258), [#6288](https://github.com/openai/openai-agents-python/pull/6288), [#6298](https://github.com/openai/openai-agents-python/pull/6298) · Docs [#6489](https://github.com/openai/openai-agents-python/pull/6489), [#6490](https://github.com/openai/openai-agents-python/pull/6490), [#6516](https://github.com/openai/openai-agents-python/pull/6516).

## Research Practice

My research is AI-assisted. I distinguish reported findings, maintainer-authored fixes, written proofs, executable checks and independent external validation. A passing test is evidence for its stated scope, not a guarantee of general correctness.

## Responsible Disclosure

**OpenAI Agents SDK (JS):** Responsibly disclosed finding acknowledged and addressed in [v0.23.1](https://github.com/openai/openai-agents-js/releases/tag/%40openai%2Fagents%400.23.1). Details limited.

**OpenAI Agents SDK (Python):** Separate session-semantics discussion: [#6567](https://github.com/openai/openai-agents-python/issues/6567) (not a security claim).
