# Luca Franco

Independent AI Reliability & Software Verification

Independent software verification, AI reliability, and reproducible failure analysis. Focused on measurable results and independently verifiable evidence.

## Research record

| Public research | Public reports | Third-party repositories | Project owners | Merged upstream changes supported | Private security disclosures |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **9 weeks** | **46** | **23** | **19** | **9** | **2** |

9 weeks of public research (27 September – 2 December 2026). Of the 9 merged changes, 6 originate from my own reports and 3 are additional contributions to existing reports.

2 security findings reported privately to OpenAI and Gainium (details withheld).

## Merged upstream changes

| # | Merged change | Report | Contribution | Acknowledgment |
|---|---|---|---|---|
| 1 | [openai-agents-python #6323](https://github.com/openai/openai-agents-python/pull/6323) · 2 Dec | [#6314](https://github.com/openai/openai-agents-python/issues/6314) | Parallel agent-tool spans included siblings' token usage | Named in PR |
| 2 | [openai-agents-python #6237](https://github.com/openai/openai-agents-python/pull/6237) · 30 Nov | [#6072](https://github.com/openai/openai-agents-python/issues/6072) | A rejected tool call still ran after resume | Named for this report in [#6298](https://github.com/openai/openai-agents-python/pull/6298) |
| 3 | [openai-agents-python #5634](https://github.com/openai/openai-agents-python/pull/5634) · 9 Nov | [#5567](https://github.com/openai/openai-agents-python/issues/5567) | Completed guardrail results missing from tripwire details | PR closes report |
| 4 | [openai-agents-python #6271](https://github.com/openai/openai-agents-python/pull/6271) · 30 Nov | [#6270](https://github.com/openai/openai-agents-python/issues/6270) | Soft-cancel test could not detect dropped events; gap shown by mutation | Named in PR |
| 5 | [openai-agents-python #6276](https://github.com/openai/openai-agents-python/pull/6276) · 30 Nov | [#6236](https://github.com/openai/openai-agents-python/issues/6236) | Graph test assertion that was always true | Named in PR |
| 6 | [formal-conjectures #8225](https://github.com/google-deepmind/formal-conjectures/pull/8225) · 29 Nov | [#8191](https://github.com/google-deepmind/formal-conjectures/issues/8191) | Counterexamples (n = 14, 286) to an OEIS A238281 conjecture; disproof written in Lean by another contributor | PR closes report |
| 7 | [openai-agents-python #5644](https://github.com/openai/openai-agents-python/pull/5644) · 9 Nov | [#5469](https://github.com/openai/openai-agents-python/issues/5469) (existing report) | Additional retry-boundary case during fix review | Acknowledged in [issue thread](https://github.com/openai/openai-agents-python/issues/5469#issuecomment-6734056709) |
| 8 | [openai-agents-python #6258](https://github.com/openai/openai-agents-python/pull/6258) · 30 Nov | [#5451](https://github.com/openai/openai-agents-python/issues/5451) (existing report) | Bug reproduction and comparison of candidate patches | Named in PR |
| 9 | [openai-agents-python #6288](https://github.com/openai/openai-agents-python/pull/6288) · 30 Nov | [#6007](https://github.com/openai/openai-agents-python/issues/6007) (existing report) | Comparison of candidate fixes across edge cases | Named in PR |

Rows 1–6 originate from my own reports; rows 7–9 are contributions to existing reports. I provided investigation, reproducible evidence, and regression-test proposals; project contributors implemented and merged the changes. Acknowledged in upstream PRs under my former username `lucafranco1994pot-cloud`.

<details>
<summary><b>Full portfolio: all 46 public reports</b></summary>

(closed) = closed as completed; all others are open. Closed does not necessarily mean a defect was confirmed.

| Project | Reports |
|---|---|
| OpenAI Agents SDK | [#5567](https://github.com/openai/openai-agents-python/issues/5567) (closed), [#6072](https://github.com/openai/openai-agents-python/issues/6072) (closed), [#6236](https://github.com/openai/openai-agents-python/issues/6236) (closed), [#6270](https://github.com/openai/openai-agents-python/issues/6270) (closed), [#6314](https://github.com/openai/openai-agents-python/issues/6314) (closed) |
| OpenAI frontier-evals | [#185](https://github.com/openai/frontier-evals/issues/185), [#186](https://github.com/openai/frontier-evals/issues/186) |
| OpenAI hallucinations-paper-experiments | [#2](https://github.com/openai/hallucinations-paper-experiments/issues/2) |
| Google DeepMind formal-conjectures | [#8191](https://github.com/google-deepmind/formal-conjectures/issues/8191) (closed), [#8196](https://github.com/google-deepmind/formal-conjectures/issues/8196), [#8198](https://github.com/google-deepmind/formal-conjectures/issues/8198), [#8199](https://github.com/google-deepmind/formal-conjectures/issues/8199) |
| Epoch AI LeanOpenProblems-results | [#1](https://github.com/epoch-research/LeanOpenProblems-results/issues/1), [#2](https://github.com/epoch-research/LeanOpenProblems-results/issues/2) |
| Scale AI SWE-bench_Pro-os | [#135](https://github.com/scaleapi/SWE-bench_Pro-os/issues/135) |
| Anthropic claude-agent-sdk-python | [#1554](https://github.com/anthropics/claude-agent-sdk-python/issues/1554), [#1560](https://github.com/anthropics/claude-agent-sdk-python/issues/1560) |
| crewAI | [#9799](https://github.com/crewAIInc/crewAI/issues/9799), [#9839](https://github.com/crewAIInc/crewAI/issues/9839), [#9840](https://github.com/crewAIInc/crewAI/issues/9840) |
| LangGraph | [#9546](https://github.com/langchain-ai/langgraph/issues/9546) |
| CPython | [#162757](https://github.com/python/cpython/issues/162757) |
| TypeORM | [#13134](https://github.com/typeorm/typeorm/issues/13134) |
| SymPy | [#31341](https://github.com/sympy/sympy/issues/31341) |
| CCXT | [#31033](https://github.com/ccxt/ccxt/issues/31033) (closed), [#31078](https://github.com/ccxt/ccxt/issues/31078) (closed), [#31080](https://github.com/ccxt/ccxt/issues/31080) (closed), [#31363](https://github.com/ccxt/ccxt/issues/31363), [#31365](https://github.com/ccxt/ccxt/issues/31365) |
| Gainium exchange-connector-sh | [#7](https://github.com/Gainium/exchange-connector-sh/issues/7) (closed), [#8](https://github.com/Gainium/exchange-connector-sh/issues/8) (closed) |
| Gainium websocket-connector-sh | [#9](https://github.com/Gainium/websocket-connector-sh/issues/9) (closed) |
| Gainium main-app-sh | [#19](https://github.com/Gainium/main-app-sh/issues/19) (closed), [#20](https://github.com/Gainium/main-app-sh/issues/20) (closed), [#21](https://github.com/Gainium/main-app-sh/issues/21) (closed), [#22](https://github.com/Gainium/main-app-sh/issues/22) |
| ib_async | [#258](https://github.com/ib-api-reloaded/ib_async/issues/258) (closed), [#259](https://github.com/ib-api-reloaded/ib_async/issues/259) (closed), [#260](https://github.com/ib-api-reloaded/ib_async/issues/260) (closed) |
| GMGN gmgn-skills | [#236](https://github.com/GMGNAI/gmgn-skills/issues/236), [#237](https://github.com/GMGNAI/gmgn-skills/issues/237) |
| engineerinvestor systematic-trend-following-with-managed-futures | [#1](https://github.com/engineerinvestor/systematic-trend-following-with-managed-futures/issues/1) (closed) |
| roddutra agent-mcp-gateway | [#4](https://github.com/roddutra/agent-mcp-gateway/issues/4) |
| OpenActionRecord oar | [#7](https://github.com/openactionrecord/oar/issues/7) |
| Kisyntra Agent_Sudo | [#125](https://github.com/Kisyntra/Agent_Sudo/issues/125) (details shared privately) |
| gr-mk covering-minimum-modulus-44 | [#1](https://github.com/gr-mk/covering-minimum-modulus-44/issues/1) |

Live list: [all issues by LucaFrancoAtlas](https://github.com/issues?q=author%3ALucaFrancoAtlas)

</details>

## Open to opportunities

Open to junior and part-time opportunities in AI Reliability, Software Verification, Evaluation, and Research Engineering.

Nuremberg, Germany · On-site, hybrid or remote.
