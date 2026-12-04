# Luca Franco

Independent AI Reliability & Software Verification  
Nuremberg, Germany · Active since late September 2026

I find failures that passing tests miss. My work focuses on reproducible failure analysis, adversarial testing, AI evaluation and mathematical verification.

## Security Research

- [OpenAI — Agents SDK for JavaScript · AI security disclosure, fixed in release 0.23.1 · publicly acknowledged by OpenAI under “Special thanks” · Dec 1, 2026](https://github.com/openai/openai-agents-js/releases/tag/%40openai%2Fagents%400.23.1)
- [Gainium — Restricted API key could change global variables used by other bots · Published advisory GHSA-p9v5-x3f5-cv3f, credited as reporter · patched in 1.134.13 · Nov 26, 2026](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-p9v5-x3f5-cv3f)

## Strongest Week · Nov 29 – Dec 2, 2026

6 OpenAI merges + 1 Google DeepMind merge in four days.

| Project | My part | Merged change |
| --- | --- | --- |
| OpenAI | Report [#6270](https://github.com/openai/openai-agents-python/issues/6270) — credited in the commit | [#6271](https://github.com/openai/openai-agents-python/pull/6271) — Cancellation test reliability |
| OpenAI | Report [#6236](https://github.com/openai/openai-agents-python/issues/6236) | [#6276](https://github.com/openai/openai-agents-python/pull/6276) — Ineffective test assertion |
| OpenAI | Report [#6072](https://github.com/openai/openai-agents-python/issues/6072) | [#6237](https://github.com/openai/openai-agents-python/pull/6237) — Explicit rejections preserved |
| OpenAI | Report [#6314](https://github.com/openai/openai-agents-python/issues/6314) | [#6323](https://github.com/openai/openai-agents-python/pull/6323) — Parallel token attribution |
| OpenAI | Reproduction / fix review | [#6258](https://github.com/openai/openai-agents-python/pull/6258) — Response state handling |
| OpenAI | Reproduction / fix review | [#6288](https://github.com/openai/openai-agents-python/pull/6288) — Session history consistency |
| Google DeepMind | Report [#8191](https://github.com/google-deepmind/formal-conjectures/issues/8191) — counterexamples n = 14 and n = 286 | [#8225](https://github.com/google-deepmind/formal-conjectures/pull/8225) — Conjecture marked as disproved in Lean 4 |

## Earlier merged fixes from my reports

| Project | My report | Merged change |
| --- | --- | --- |
| OpenAI | [#5567](https://github.com/openai/openai-agents-python/issues/5567) | [#5634](https://github.com/openai/openai-agents-python/pull/5634) · Nov 9, 2026 |
| CCXT | [#31078](https://github.com/ccxt/ccxt/issues/31078) | [#31138](https://github.com/ccxt/ccxt/pull/31138) · Nov 7, 2026 |
| CCXT | [#31033](https://github.com/ccxt/ccxt/issues/31033) | [#31145](https://github.com/ccxt/ccxt/pull/31145) · Nov 15, 2026 |

Project contributors authored and merged the patches; my part was the report, the reproduction and, where noted, a proposed regression test.

## Research Portfolio

### AI systems & agents
OpenAI · Anthropic · crewAI · LangGraph

### AI evaluation & mathematics
Google DeepMind · Epoch AI · Scale AI · SymPy · gr-mk

### Software & financial infrastructure
CPython · TypeORM · CCXT · Gainium · ib_async · GMGN · engineerinvestor

### Additional agent infrastructure
OpenActionRecord · Kisyntra · Agent MCP Gateway

[Complete research record (earlier version of this page, section "Full portfolio")](https://github.com/LucaFrancoAtlas/LucaFrancoAtlas/blob/5b5bdee2f7cb2926e0e32bdcdf141fdc5a081304/README.md)

## About Me

Independent, self-directed researcher focused on finding hidden failure modes, building minimal counterexamples and producing verifiable evidence.

Open to junior and part-time opportunities in AI reliability, software verification, evaluation and research engineering.

Nuremberg · Hybrid · Remote

Earlier upstream acknowledgments appear under my former GitHub handle, `lucafranco1994pot-cloud`.
