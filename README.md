# Luca Franco

**Independent AI Reliability & Software Verification Researcher**

I use minimal reproductions, regression tests and mathematical counterexamples to check software guarantees. My work is AI-assisted. Based in the Nuremberg region, Germany.

## Security & Responsible Disclosure

| Project | Status | Public evidence |
| --- | --- | --- |
| OpenAI · Agents SDK (Python) | Fix released; named acknowledgment | [v0.26.2](https://github.com/openai/openai-agents-python/releases/tag/v0.26.2) |
| OpenAI · Agents SDK (JavaScript) | Fix released; named acknowledgment | [v0.23.1](https://github.com/openai/openai-agents-js/releases/tag/%40openai%2Fagents%400.23.1) |
| Gainium · API access control | Published advisory (Moderate) — restricted API keys exposed webhook identifiers for all bots | [GHSA-mr6x-5vjg-9vcv](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-mr6x-5vjg-9vcv) |
| Gainium | Advisory published; fix released (1.134.13); credited as reporter | [GHSA-p9v5-x3f5-cv3f](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-p9v5-x3f5-cv3f) |

The two OpenAI releases acknowledge the same disclosure across both SDKs.

## A(18,6,5) and Brouwer’s table

[Brouwer’s table of bounds for binary constant-weight codes](https://aeb.win.tue.nl/codes/Andw.html) lists **69 ≤ A(18,6,5) ≤ 72**. My [computational study](https://github.com/LucaFrancoAtlas/a18-6-5-beweis) asks how many 18-bit words of weight 5 can coexist if every pair differs in at least 6 positions.

| Research question | Computational evidence | Review status |
| --- | --- | --- |
| [Can 72 codewords coexist?](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/issues/2) | The re-check log records 39,176 verified UNSAT cases, supporting **A(18,6,5) ≤ 71**. | The reduction and encoding await external review. |
| [Can 70 codewords coexist?](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/issues/1) | The search found no example across 65 starting cases. Excluding 70 would establish **A(18,6,5) = 69**. | Independent reproduction of the full search is pending. |

## Selected open-source contributions

**Google DeepMind · Formal Conjectures**  
I reported [counterexamples at n = 14 and n = 286](https://github.com/google-deepmind/formal-conjectures/issues/8191) to a conjecture about prime counts in adjacent intervals. The [merged Lean correction](https://github.com/google-deepmind/formal-conjectures/pull/8225) marks the conjecture as disproved.

**OpenAI · Agents SDK for Python**  
These merged changes credit my contributions under my former GitHub username, `lucafranco1994pot-cloud`.

| My contribution | Maintainer acknowledgment |
| --- | --- |
| I reproduced incorrect token attribution in parallel agent traces and proposed separating each invocation’s usage from the run total. | [Diagnosis and proposed fix · #6323](https://github.com/openai/openai-agents-python/pull/6323) |
| I drained the event queue to show that a cancellation test still passed after losing every buffered event. I proposed a regression test. | [Reproduction and test design · #6271](https://github.com/openai/openai-agents-python/pull/6271) |
| I supplied a graph assertion and a mutation test to catch an incorrect edge after an agent handoff. | [Assertion and mutation test · #6276](https://github.com/openai/openai-agents-python/pull/6276) |

---

Open to research collaborations and paid work in AI reliability and software verification.
