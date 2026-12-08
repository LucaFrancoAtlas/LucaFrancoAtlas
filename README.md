# Luca Franco

**AI-Assisted Software Verification | Security Research | Software Quality**

Independent researcher focused on finding complex software failures, producing minimal and reproducible evidence, identifying gaps in tests and validating repairs.

## Security Research & Responsible Disclosure

- **OpenAI Agents SDK (JavaScript):** Security-related finding responsibly disclosed; acknowledged by OpenAI and addressed in [Agents SDK v0.23.1](https://github.com/openai/openai-agents-js/releases/tag/%40openai%2Fagents%400.23.1).
- **OpenAI Agents SDK (Python):** Independent investigation of input-guardrail/session persistence behavior. Under review; details withheld pending responsible handling. This finding is **not currently classified as a security vulnerability**.
- **Gainium:** Security finding associated with the published [GHSA-p9v5-x3f5-cv3f advisory](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-p9v5-x3f5-cv3f). Additional public reports cover authorization, risk handling and input validation.

Confidential details are intentionally excluded. Findings are described according to their current disclosure and verification status.

## Five Selected Research Contributions

### 1. OpenAI — Approval-State Integrity

Reproduced a case where a persistent approval could erase an earlier call-specific rejection. Supplied cross-runner and serialized-state checks; OpenAI confirmed the finding and closed it after fixes landed in upstream follow-ups.

[Original finding #6072](https://github.com/openai/openai-agents-python/issues/6072) · [Fix PR #6237](https://github.com/openai/openai-agents-python/pull/6237) · [Follow-up PR #6293](https://github.com/openai/openai-agents-python/pull/6293)

### 2. OpenAI — Parallel Execution Usage Attribution

Identified incorrect usage attribution across parallel agent/tool spans. The contribution received an approved review after comprehensive static analysis and independent review; hosted CI reported 24 passed and 2 skipped.

[Upstream PR #6323](https://github.com/openai/openai-agents-python/pull/6323)

### 3. CrewAI — Retry Semantics and Duplicate Side Effects

Built reproducible effect-counting tests for timeout/retry behavior, including late writes, partial effects and unknown outcomes. A discussion reviewer explicitly confirmed that the delivered fixture matched the requested cases and that the follow-up held up under review. The issue remains open; this is research evidence, not a claim that CrewAI has merged a fix.

[Finding #9799](https://github.com/crewAIInc/crewAI/issues/9799) · [Reviewer feedback](https://github.com/crewAIInc/crewAI/issues/9799#issuecomment-7202749757)

### 4. ib_async — Order-State and Error-Code Semantics

Compared broker error-code behavior against order lifecycle states. The maintainer confirmed the systematic report and described multiple corrections for ib_async 3.0, while keeping uncertain cases explicitly unresolved.

[Finding #259](https://github.com/ib-api-reloaded/ib_async/issues/259) · [Maintainer response](https://github.com/ib-api-reloaded/ib_async/issues/259#issuecomment-7195794796)

### 5. Google DeepMind — Formal Conjecture Counterexamples

Reported counterexamples for a formal conjecture (including n = 14 and n = 286), contributing to an upstream review and merged change.

[Finding #8191](https://github.com/google-deepmind/formal-conjectures/issues/8191) · [Upstream PR #8225](https://github.com/google-deepmind/formal-conjectures/pull/8225)

## Additional Upstream Contributions

Selected merged OpenAI Agents SDK changes:

- [PR #6271](https://github.com/openai/openai-agents-python/pull/6271) — cancellation regression-test coverage.
- [PR #6276](https://github.com/openai/openai-agents-python/pull/6276) — ineffective graph assertion corrected.
- [PR #6237](https://github.com/openai/openai-agents-python/pull/6237) — call-specific approval/rejection state preserved.
- [PR #5634](https://github.com/openai/openai-agents-python/pull/5634) — completed guardrail results preserved when a tripwire fires.
- [PR #6258](https://github.com/openai/openai-agents-python/pull/6258) — comparative patch review.
- [PR #6288](https://github.com/openai/openai-agents-python/pull/6288) — follow-up fix comparison.
- [PR #6298](https://github.com/openai/openai-agents-python/pull/6298) — saved RunState schema handling.

Upstream patches are authored by the respective maintainers. My contributions are the reports, reproductions, tests, analysis and review evidence linked above.

## Research Across Open-Source Projects

OpenAI · Anthropic · Google DeepMind · CrewAI · CPython · SymPy · LangGraph · TypeORM · SWE-bench · LeanOpenProblems · Gainium · CCXT · ib_async and others.

## Research Activity

September 27 – December 7, 2026

| Metric | Total |
|---|---:|
| Public issues | 53 |
| Issues in external projects | 51 |
| External repositories | 25 |
| Repository owners | 19 |
| External issues closed as completed | 22 |
| Open external issues | 28 |

**[All public findings and issue reports](https://github.com/issues?q=is%3Aissue+author%3ALucaFrancoAtlas)** · **[All pull requests and contributions](https://github.com/pulls?q=is%3Apr+author%3ALucaFrancoAtlas)**

## About Me

Developer of **ATLAS**, an AI-assisted verification methodology built around reproducibility, systematic problem reduction and independent evidence.

Based in Nuremberg, Germany. Open to professional opportunities and research collaborations.

## Technical Focus

- Software verification and quality assurance
- Security research and responsible disclosure
- AI-agent reliability and tool execution
- Root-cause analysis and regression testing
- Benchmark and test-suite correctness
- Mathematical counterexamples
- Formal verification with Lean 4
- Independent repair validation

---

**Evidence over assumptions. Correctness over confidence.**
