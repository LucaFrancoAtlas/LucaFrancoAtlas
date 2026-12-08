# Luca Franco

**Independent AI Reliability & Software Verification Research**

I investigate failures in AI-agent frameworks and complex software systems.

I build minimal reproductions, trace root causes, test corrective changes and independently check results.

**Publicly documented findings across OpenAI Agents SDK and Google DeepMind; six of nine maintainer-authored upstream changes are linked to my findings.**

**Evidence over assumptions. Correctness over confidence.**

## Selected Research

### OpenAI — Approval-State Integrity
Found an ordering-dependent approval-state bug: a later sticky approval could erase an earlier call-specific rejection.

- [Finding #6072](https://github.com/openai/openai-agents-python/issues/6072)
- [Merged upstream fix #6237](https://github.com/openai/openai-agents-python/pull/6237)

### OpenAI — Parallel Agent Usage Attribution
Identified incorrect usage attribution across parallel nested agent/tool spans.

- [Finding #6314](https://github.com/openai/openai-agents-python/issues/6314)
- [Merged upstream fix #6323](https://github.com/openai/openai-agents-python/pull/6323)

### OpenAI — Input Guardrail Result Preservation
Found that a completed sibling guardrail result could be omitted from tripwire exception data.

- [Finding #5567](https://github.com/openai/openai-agents-python/issues/5567)
- [Merged upstream fix #5634](https://github.com/openai/openai-agents-python/pull/5634)

### Google DeepMind — Mathematical Counterexamples
Reported finite counterexamples at n = 14 and n = 286 to a strengthened mathematical conjecture. The correction was merged upstream.

- [Finding #8191](https://github.com/google-deepmind/formal-conjectures/issues/8191)
- [Merged correction #8225](https://github.com/google-deepmind/formal-conjectures/pull/8225)

### CrewAI — Retry Semantics and Duplicate Side Effects
Built reproducible effect-counting tests for retries after timeouts, including partial writes, late writes and unknown outcomes. Reviewers checked the delivered fixtures against the reported cases and provided substantive technical feedback.

- [Finding #9799 and technical discussion](https://github.com/crewAIInc/crewAI/issues/9799)

The issue remains open. This is research evidence, not a claim of a merged fix.

## Security & Responsible Disclosure

- **OpenAI Agents SDK (JavaScript):** A security-related finding was responsibly disclosed, acknowledged by OpenAI and addressed in [Agents SDK v0.23.1](https://github.com/openai/openai-agents-js/releases/tag/%40openai%2Fagents%400.23.1). Further technical details are intentionally limited.
- **OpenAI Agents SDK (Python):** Separately investigating whether rejected input remains in SDK-managed session history after an input-guardrail tripwire ([#6567](https://github.com/openai/openai-agents-python/issues/6567)). This is a question about intended session semantics, **not a security report or a vulnerability claim**.

Confidential details are excluded. Each finding is described according to its public verification and disclosure status.

## Additional Upstream Contributions

Nine maintainer-authored upstream changes are associated with my work: six fixes or corrections linked to my own findings, plus three supporting test, review or follow-up contributions. The maintainers authored and merged the patches; the links below identify the exact changes.

**OpenAI Agents SDK**
- [#6237](https://github.com/openai/openai-agents-python/pull/6237) — preserve explicit call-specific rejections.
- [#6271](https://github.com/openai/openai-agents-python/pull/6271) — strengthened after-turn cancellation test to verify a buffered agent update is preserved; the PR credits my reproducer and proposed regression test.
- [#6276](https://github.com/openai/openai-agents-python/pull/6276) — added a meaningful assertion that a handoff agent has no direct end edge; the PR credits my assertion and mutation test.
- [#5634](https://github.com/openai/openai-agents-python/pull/5634) — preserve completed guardrail results.
- [#6323](https://github.com/openai/openai-agents-python/pull/6323) — correct parallel usage attribution.
- [#6258](https://github.com/openai/openai-agents-python/pull/6258) — placeholder response IDs excluded from continuation and compaction (supporting patch comparison).
- [#6288](https://github.com/openai/openai-agents-python/pull/6288) — unmatched tool outputs handled when a compaction wrapper hides the store limit (supporting patch comparison).
- [#6298](https://github.com/openai/openai-agents-python/pull/6298) — consistently write the current RunState schema.

**Google DeepMind**
- [#8225](https://github.com/google-deepmind/formal-conjectures/pull/8225) — mark a false strengthened conjecture as disproved.

The upstream patches were authored by their respective maintainers. My contributions were the findings, reproductions, tests, analysis and review evidence.

## Independent Verification Projects

### ATLAS MCP Audit
[Repository: atlas-mcp-audit](https://github.com/LucaFrancoAtlas/atlas-mcp-audit)

A local MCP retry/idempotency audit that measures actual persisted effects through read-back instead of trusting a model response. The published suite records 12 expected verdicts: 9 PASS, 2 FAIL and 1 INVALID.

The report distinguishes duplicate-effect behaviour from broken server contracts and from cases where no reliable verdict is possible. Its stated limits include local testing, three runs per row and a single fault family.

### Mathematical Verification
[Repository: a18-6-5-beweis](https://github.com/LucaFrancoAtlas/a18-6-5-beweis)

Computer-assisted result: **A(18,6,5) ≤ 71**.

The repository documents the reduction, exhaustive computational certificates and independent re-check. Status: computational certificates are included; an independent re-run is documented, but its raw log is pending upload. Not peer-reviewed; no formal Lean proof.

### ATLAS
An AI-assisted verification methodology built around reproducible failure isolation, minimal counterexamples, independent repair checks and explicit uncertainty boundaries.

## Research Activity

**September 27 – December 8, 2026**  
GitHub issue-search snapshot checked on December 8, 2026; counts may change as issues are opened or closed.

| Metric | Count |
|---|---:|
| Public issues | 56 |
| Issues in external projects | 54 |
| External repositories | 26 |
| External repository owners | 19 |
| Issues closed as completed | 24 |
| Open issues | 31 |
| Closed as not planned | 1 |
| Merged upstream changes | 9 |

[Public findings and issue reports](https://github.com/issues?q=is%3Aissue+author%3ALucaFrancoAtlas) · [Pull requests and contributions](https://github.com/pulls?q=is%3Apr+author%3ALucaFrancoAtlas)

## Technical Focus

- AI-agent reliability and evaluation
- Software verification and quality engineering
- Security research and responsible disclosure
- Root-cause analysis and regression testing
- Retry, cancellation and session semantics
- Benchmark and test-suite correctness
- Mathematical counterexamples
- Formal verification with Lean 4

## About

Independent researcher and developer of ATLAS.

Open to research collaborations and suitable opportunities in AI reliability, software quality, verification and evaluation.

---

**Evidence over assumptions. Correctness over confidence.**
