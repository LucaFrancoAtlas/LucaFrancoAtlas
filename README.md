# Luca Franco

**Software Quality Assurance | Test Reliability | AI-Assisted Verification**

I find failures that passing tests miss.

## Responsible security disclosure

- **OpenAI — Agents SDK (JavaScript):** Security disclosure publicly acknowledged by OpenAI and addressed in v0.23.1. [Official release notes and acknowledgment](https://github.com/openai/openai-agents-js/releases/tag/%40openai%2Fagents%400.23.1)
- **Gainium:** Additional security finding reported privately through responsible disclosure. Technical details remain confidential.

## Selected results

### OpenAI — When 25 passing tests were not enough

Identified a test coverage gap: all 25 existing cancellation tests passed despite an intentionally introduced regression. A replacement regression test was independently validated and merged upstream.

[Original report #6270](https://github.com/openai/openai-agents-python/issues/6270) · [Merged correction #6271](https://github.com/openai/openai-agents-python/pull/6271)

### OpenAI — An assertion that always passed

Identified an ineffective test assertion and demonstrated the difference between the original and corrected test using a controlled mutation.

[Original report #6236](https://github.com/openai/openai-agents-python/issues/6236) · [Merged correction #6276](https://github.com/openai/openai-agents-python/pull/6276)

### OpenAI — Incomplete execution results

Reproduced missing guardrail results under specific execution conditions. The issue was subsequently fixed upstream.

[Original report #5567](https://github.com/openai/openai-agents-python/issues/5567) · [Merged correction #5634](https://github.com/openai/openai-agents-python/pull/5634)

### Google DeepMind — Mathematical counterexamples

Identified two counterexamples to a mathematical conjecture. A formal disproof was subsequently merged into the project.

[Original report #8191](https://github.com/google-deepmind/formal-conjectures/issues/8191) · [Merged correction #8225](https://github.com/google-deepmind/formal-conjectures/pull/8225)

### TypeORM — Timezone-dependent date error

Identified incorrect date retrieval under specific PostgreSQL and timezone configurations through comparative testing.

[Original report #13134 — open issue](https://github.com/typeorm/typeorm/issues/13134)

## How I work

- Exploratory testing and complex failure analysis
- Mutation testing and regression test evaluation
- Reproducible counterexamples
- Expected-versus-actual behavior analysis
- Independent evidence validation and technical reporting

I develop ATLAS, an AI-assisted research and verification workflow. My focus is on investigation strategy, test design, counterexamples and evidence validation, using AI to support technical implementation.

Upstream patches and formal proofs are credited to their respective authors.

## Currently looking for

A part-time opportunity in software quality assurance in Nuremberg or remotely.

I want to contribute my analytical strengths while developing professional test automation skills within an experienced team.

Open to practical assessment tasks.

## Complete research archive

**50 public reports across 24 external repositories as of December 6, 2026**, alongside additional technical contributions and responsible security disclosures. Independent open-source research since September 2026.

### Projects investigated

**AI systems and agent frameworks**

OpenAI Agents SDK (Python and JavaScript), OpenAI Frontier Evals, OpenAI Hallucinations Paper Experiments, Anthropic Python SDK, Anthropic Claude Agent SDK, LangGraph, crewAI, Open Action Record, Agent MCP Gateway, Agent Sudo.

**Software and mathematical verification**

CPython, TypeORM, SymPy, Google DeepMind Formal Conjectures, Epoch AI LeanOpenProblems, SWE-bench Pro, Covering Minimum Modulus research.

**Financial software reliability**

CCXT, ib_async, Gainium Main App, Gainium Exchange Connector, Gainium WebSocket Connector, GMGN Skills, Systematic Trend Following with Managed Futures.

These investigations include confirmed findings, merged corrections, open reports and research contributions. Not every report represents a confirmed defect. The JavaScript security disclosure is additional to the 24 repositories counted in the public issue search.

### All findings and contributions

- [All my public GitHub reports](https://github.com/issues?q=is%3Aissue+author%3ALucaFrancoAtlas)
- [Reports closed as completed](https://github.com/issues?q=is%3Aissue+author%3ALucaFrancoAtlas+is%3Aclosed+reason%3Acompleted)
- [Open investigations](https://github.com/issues?q=is%3Aissue+author%3ALucaFrancoAtlas+is%3Aopen)
- [Additional technical contributions and discussions](https://github.com/issues?q=is%3Aissue+commenter%3ALucaFrancoAtlas+-author%3ALucaFrancoAtlas)
