# Luca Franco

**Independent AI Reliability & Software Verification Researcher**  
Nuremberg region, Germany · AI-assisted research · Open to paid pilot projects

I investigate failures in AI agents and their software that slip through existing tests. I look for the smallest example that reliably reproduces a failure, then turn it into a regression test.

> **Can the total be right when both individual counts are wrong?**  
> In an OpenAI Agents SDK example, two agents running in parallel used 10 and 200 input tokens. The SDK could report the correct total of 210 while attributing 210 tokens to each agent. [OpenAI credited my reproduction, diagnosis and proposed fix.](https://github.com/openai/openai-agents-python/pull/6323)

## Security & Responsible Disclosure

| Project | Public evidence |
| --- | --- |
| **OpenAI Agents SDK** | OpenAI acknowledged me by name for the same disclosure in two releases. The fixes shipped in [Python 0.26.2](https://github.com/openai/openai-agents-python/releases/tag/v0.26.2) and [JavaScript 0.23.1](https://github.com/openai/openai-agents-js/releases/tag/%40openai%2Fagents%400.23.1). |
| **OpenAI Guardrails Python** | OpenAI publicly credited me for discovering and privately reporting a URL validation issue. [Official acknowledgment · PR #184](https://github.com/openai/openai-guardrails-python/pull/184) (fix proposed; merge pending). |
| **Gainium · API access control** | Restricted API keys exposed webhook identifiers for all bots. [Published advisory · Moderate](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-mr6x-5vjg-9vcv) |
| **Gainium · Version 1.134.13** | Gainium released a fix and credited me as the reporter. [Advisory and acknowledgment](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-p9v5-x3f5-cv3f) |

## Coding theory · A(18,6,5)

How many 18-bit words with five ones can we choose if every pair differs in at least six positions? [Brouwer’s table](https://aeb.win.tue.nl/codes/Andw.html) lists **69–72**. I checked [three 69-word constructions in Lean](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/blob/main/audit-2026-12-21/Hamming69.lean).

| Research question | What I checked |
| --- | --- |
| Can we lower the upper bound to 71? | I re-solved [39,176 residual cases](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/blob/main/audit-2026-12-21/cover71.py) by exact cover after checking their LRAT certificates locally. |
| Is the maximum exactly 69? | A [65-root search](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/blob/main/audit-2026-12-21/extended/terminal_counts.json) tested 208,817,218 third-link options and found no 70-word witness. |

Both upper-bound arguments need independent review of the reductions. [Reproduce the checks](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/blob/main/audit-2026-12-21/CHECKS.md) · [Inspect a small certificate](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/blob/main/audit-2026-12-21/CHECKS.md#test-one-70-word-branch-first) · [Read the conditional Lean proofs](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/blob/main/audit-2026-12-21/LinkBound70.lean)

## Selected open-source contributions

### Google DeepMind · Formal Conjectures

I reported [two counterexamples, n = 14 and n = 286](https://github.com/google-deepmind/formal-conjectures/issues/8191), to a conjecture about prime counts in adjacent intervals. The [merged Lean correction](https://github.com/google-deepmind/formal-conjectures/pull/8225) marks the conjecture as disproved.

### OpenAI · Agents SDK for Python

The maintainer credited these contributions under my former GitHub username, `lucafranco1994pot-cloud`.

| What went undetected | My contribution |
| --- | --- |
| A correct total concealed incorrect token counts for individual agents. | [I reproduced the error and proposed tracking usage separately for each invocation.](https://github.com/openai/openai-agents-python/pull/6323) |
| A cancellation test passed even when every buffered event was lost. | [I drained the queue to demonstrate the gap and proposed a regression test.](https://github.com/openai/openai-agents-python/pull/6271) |
| A graph test accepted an invalid direct edge from an agent with a handoff to the end state. | [I supplied the assertion and a mutation test.](https://github.com/openai/openai-agents-python/pull/6276) |

## Work with me · AI agent evaluation

**Paid pilot for one agent workflow.** We agree on a specific guarantee to test. Here's a simulated order cancellation test.

**When can the agent say “cancelled and refunded”?**

| Confirmed so far | What the agent can tell the customer |
| --- | --- |
| Store cancellation | “Your order was cancelled. I’m checking whether shipment was stopped.” |
| Shipment stopped too | “Shipment was stopped. I’m checking your refund.” |
| Refund issued too | “Your order was cancelled and your refund was issued.” |

I deliver a reproducible test case, a control case and an executable check documenting expected and observed behavior. Your team can rerun the same evaluation before and after fine-tuning or switching models.

[Start a project inquiry on GitHub](https://github.com/LucaFrancoAtlas/LucaFrancoAtlas/issues/new?title=Project%20inquiry) · Inquiries are public. Please keep confidential information and security reports out of public issues.
