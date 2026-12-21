# Luca Franco

**Independent AI Reliability & Software Verification Researcher**

I investigate where software behavior diverges from its intended guarantees, develop minimal reproductions and mathematical counterexamples, and evaluate whether proposed fixes address the underlying problem.

*Evidence over assumptions. Correctness over confidence.*

Based in the Nuremberg region, Germany.

## A(18,6,5) and Brouwer’s table

[Brouwer’s table of bounds for binary constant-weight codes](https://aeb.win.tue.nl/codes/Andw.html) lists **69 ≤ A(18,6,5) ≤ 72**. My [computational study](https://github.com/LucaFrancoAtlas/a18-6-5-beweis) asks how many 18-bit words of weight 5 can coexist if every pair differs in at least 6 positions.

| Research question | Computational evidence | Review status |
| --- | --- | --- |
| [Can 72 codewords coexist?](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/issues/2) | The re-check log records 39,176 verified UNSAT cases, supporting **A(18,6,5) ≤ 71**. | The reduction and encoding await external review. |
| [Can 70 codewords coexist?](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/issues/1) | The search found no example across 65 starting cases. Excluding 70 would establish **A(18,6,5) = 69**. | Independent reproduction of the full search is pending. |

## Security & Responsible Disclosure

| Project | Status | Public evidence |
| --- | --- | --- |
| OpenAI · Agents SDK (Python) | Fix released; named acknowledgment | [v0.26.2](https://github.com/openai/openai-agents-python/releases/tag/v0.26.2) |
| OpenAI · Agents SDK (JavaScript) | Fix released; named acknowledgment | [v0.23.1](https://github.com/openai/openai-agents-js/releases/tag/%40openai%2Fagents%400.23.1) |
| Gainium · API access control | Published advisory (Moderate) — restricted API keys exposed webhook identifiers for all bots | [GHSA-mr6x-5vjg-9vcv](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-mr6x-5vjg-9vcv) |
| Gainium | Advisory published; fix released (1.134.13); credited as reporter | [GHSA-p9v5-x3f5-cv3f](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-p9v5-x3f5-cv3f) |

The two OpenAI releases acknowledge the same disclosure across both SDKs. Technical details are withheld.

## Selected Merged Upstream Findings

| Reported (UTC) | Repository | Finding | Report → Fix |
| --- | --- | --- | --- |
| Dec 01, 2026 | OpenAI · agents-python | Parallel usage attribution | [#6314](https://github.com/openai/openai-agents-python/issues/6314) → [#6323](https://github.com/openai/openai-agents-python/pull/6323) |
| Dec 04, 2026 | OpenAI · agents-python | SQLite session-history integrity | [#6423](https://github.com/openai/openai-agents-python/issues/6423) → [#6449](https://github.com/openai/openai-agents-python/pull/6449) |
| Nov 18, 2026 | OpenAI · agents-python | Approval-state integrity | [#6072](https://github.com/openai/openai-agents-python/issues/6072) → [#6237](https://github.com/openai/openai-agents-python/pull/6237) |
| Nov 06, 2026 | OpenAI · agents-python | Guardrail result preservation | [#5567](https://github.com/openai/openai-agents-python/issues/5567) → [#5634](https://github.com/openai/openai-agents-python/pull/5634) |
| Nov 22, 2026 | Google DeepMind · formal-conjectures | Mathematical counterexamples ($n = 14, 286$) | [#8191](https://github.com/google-deepmind/formal-conjectures/issues/8191) → [#8225](https://github.com/google-deepmind/formal-conjectures/pull/8225) |

Linked fixes were authored by maintainers; #6449 credits my report and rollback example and adapts MansurPro's patch.

<details>
<summary>Further merged OpenAI contributions</summary>

Tests: [#6271](https://github.com/openai/openai-agents-python/pull/6271), [#6276](https://github.com/openai/openai-agents-python/pull/6276)  
Supporting analysis: [#6258](https://github.com/openai/openai-agents-python/pull/6258), [#6288](https://github.com/openai/openai-agents-python/pull/6288), [#6298](https://github.com/openai/openai-agents-python/pull/6298)  
Documentation: [#6489](https://github.com/openai/openai-agents-python/pull/6489), [#6490](https://github.com/openai/openai-agents-python/pull/6490), [#6516](https://github.com/openai/openai-agents-python/pull/6516)

</details>

## Selected Research

**[ATLAS — Minimal Composable Trace Monitor](research/trace-monitor/README.md)**  
Research prototype for finite-word temporal contracts. Exact minimum state counts derived in a written proof: $8K + 3$ for current verdicts and $12K + 5$ for composable monitoring. At $K = 64$, 773 composable states support 8,580 contracts.  
[Python demo, proof and reproducibility instructions](research/trace-monitor/README.md)

## Methodology & Disclosure

**Approach:** AI-assisted research, minimal reproductions, regression testing, mathematical reasoning and certificate-based verification. I distinguish my reports from maintainer-authored fixes and distinguish executable checks from formal proofs and external validation.

**Tooling used in the published research:** Python, CP-SAT, SAT solving (CaDiCaL, Kissat), DRAT certificates and drat-trim.

**Open verification work:** Lean verification and independent external review of the trace monitor; external review and Lean formalization of the coding theory results. Performance findings are workload-specific.

Separate Python SDK session-semantics discussion: [#6567](https://github.com/openai/openai-agents-python/issues/6567) (not a security claim).

---

**Collaboration:** Open to research collaborations and opportunities in AI reliability and software verification.

*Previously known on GitHub as `lucafranco1994pot-cloud`.*
