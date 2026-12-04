# Luca Franco

**Independent AI Reliability & Software Verification**

Research since **September 27, 2026**.

I investigate software failures through reproducible tests, minimal counterexamples and AI-assisted verification.

## Five selected findings

| Project | Finding | Verified outcome |
| --- | --- | --- |
| OpenAI | Agent SDK approval-state reliability | [Public acknowledgment and fix in v0.23.1](https://github.com/openai/openai-agents-js/releases/tag/%40openai%2Fagents%400.23.1) |
| Google DeepMind | Counterexamples to OEIS A238281, at n = 14 and n = 286 | [Lean 4 correction merged](https://github.com/google-deepmind/formal-conjectures/pull/8225) |
| Gainium | Incorrect funding reservation handling | [Confirmed and fixed in v1.123.3](https://github.com/Gainium/main-app-sh/issues/19#issuecomment-6502248783) |
| CCXT | Incorrect order-book updates | [Independently reproduced](https://github.com/ccxt/ccxt/issues/31033#issuecomment-6477598775) · [Fix merged](https://github.com/ccxt/ccxt/pull/31145) |
| ib_async | Incorrect order state transitions | [Maintainer confirmed fixes for v3.0](https://github.com/ib-api-reloaded/ib_async/issues/259#issuecomment-7181880422) |

## Projects with documented external feedback

**Confirmed or corrected:** OpenAI · Google DeepMind · Gainium · CCXT · ib_async · [LangGraph](https://github.com/langchain-ai/langgraph/issues/9546#issuecomment-6694053005) · [crewAI](https://github.com/crewAIInc/crewAI/issues/9839#issuecomment-7194030784).

**Technical discussion, not a confirmed fix:** [Anthropic](https://github.com/anthropics/claude-agent-sdk-python/issues/1554#issuecomment-6978438212) · [CPython](https://github.com/python/cpython/issues/162757#issuecomment-7310693421).

I report and reproduce findings; upstream patches are credited to their respective authors. Open reports without substantive external feedback are not included.
