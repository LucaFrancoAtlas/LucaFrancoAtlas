# Luca Franco

**Independent Software Reliability & Verification Researcher**

Finding failures that existing tests and verification methods miss.

Independent research since September 2026 ([first documented report](https://github.com/GMGNAI/gmgn-skills/issues/236)).

## Featured research

### When passing tests fail to detect broken behavior

I demonstrated that all 25 existing cancellation tests in the OpenAI Agents SDK still passed after an intentional regression. The suite failed to detect the loss of buffered events — a gap in its ability to verify the behavior it was designed to protect.

A replacement regression test detected the mutation and was merged upstream.

[Research & reproduction](https://github.com/openai/openai-agents-python/issues/6270) · [Merged regression test](https://github.com/openai/openai-agents-python/pull/6271)

## Responsible security disclosure

**OpenAI Agents SDK (JavaScript):** Security disclosure publicly acknowledged by OpenAI and addressed in v0.23.1. [Official release notes](https://github.com/openai/openai-agents-js/releases/tag/%40openai%2Fagents%400.23.1).

## Five selected findings

| Project | Finding | Verified outcome |
| --- | --- | --- |
| OpenAI | Cancellation tests missed an intentionally introduced regression | [Report](https://github.com/openai/openai-agents-python/issues/6270) · [Regression test merged](https://github.com/openai/openai-agents-python/pull/6271) |
| Google DeepMind | Two counterexamples to a mathematical conjecture, at n = 14 and n = 286 | [Report](https://github.com/google-deepmind/formal-conjectures/issues/8191) · [Lean 4 correction merged](https://github.com/google-deepmind/formal-conjectures/pull/8225) |
| crewAI | Retry behavior can produce duplicate effects when execution outcomes are unknown | [Report](https://github.com/crewAIInc/crewAI/issues/9799) · [Independent reproduction](https://github.com/crewAIInc/crewAI/issues/9799#issuecomment-7175705907) · [Technical review](https://github.com/crewAIInc/crewAI/issues/9799#issuecomment-7197907040) · Open as of Dec 2026 |
| ib_async | Incorrect order state transitions under API error conditions | [Report](https://github.com/ib-api-reloaded/ib_async/issues/259) · [Maintainer-confirmed corrections](https://github.com/ib-api-reloaded/ib_async/issues/259#issuecomment-7195794796) |
| Gainium | Incorrect accounting of order executions during cancellation | [Report](https://github.com/Gainium/exchange-connector-sh/issues/7) · [Confirmed and fixed in v1.27.22](https://github.com/Gainium/exchange-connector-sh/issues/7#issuecomment-6486327493) |

**Research archive:** [Original reports](https://github.com/issues?q=is%3Aissue+author%3ALucaFrancoAtlas) · [Additional investigations and technical discussions](https://github.com/issues?q=is%3Aissue+commenter%3ALucaFrancoAtlas+-author%3ALucaFrancoAtlas)

Beyond the five selected findings, independent reproductions are documented at [LangGraph](https://github.com/langchain-ai/langgraph/issues/9546#issuecomment-6694053005) and [CCXT](https://github.com/ccxt/ccxt/issues/31033#issuecomment-6477598775). Further technical discussions, not confirmed fixes: [Anthropic](https://github.com/anthropics/claude-agent-sdk-python/issues/1554#issuecomment-6978438212) and [CPython](https://github.com/python/cpython/issues/162757#issuecomment-7310693421).

## How I work

- Reduce complex failures to reproducible cases.
- Challenge assumptions through counterexamples and mutation testing.
- Compare expected and actual behavior using executable evidence.
- Evaluate corrections through regression tests and independent review.

My work combines AI-assisted investigation, software testing and formal reasoning.

Research, reproduction and validation are my contributions. Upstream patches and formal proofs are credited to their respective authors.
