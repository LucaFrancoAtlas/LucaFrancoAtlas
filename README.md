# Luca Franco

Independent AI Reliability & Software Verification · Nuremberg, Germany

I find failures that passing tests miss. I turn them into reproducible reports and regression checks for agent runtimes, evaluation pipelines, and test suites.

## Selected upstream work

9 merged upstream changes supported at OpenAI and Google DeepMind: 6 linked to my own reports, 3 supported through reproduction or fix review. Project contributors authored and merged the patches.

- OpenAI Agents SDK — A cancellation test passed even when buffered events were discarded. I demonstrated the gap with a mutation and proposed a regression test. [Report #6270](https://github.com/openai/openai-agents-python/issues/6270) → [merged #6271](https://github.com/openai/openai-agents-python/pull/6271).
- OpenAI Agents SDK — Parallel agent-tool spans counted tokens from sibling calls. I reproduced and diagnosed the attribution error. [Report #6314](https://github.com/openai/openai-agents-python/issues/6314) → [merged #6323](https://github.com/openai/openai-agents-python/pull/6323).
- Google DeepMind formal-conjectures — I reported counterexamples at `n = 14` and `n = 286` to an OEIS A238281 conjecture. The merged Lean 4 disproof at `n = 14` was authored by [WorldianAI](https://github.com/WorldianAI). [Report #8191](https://github.com/google-deepmind/formal-conjectures/issues/8191) → [merged #8225](https://github.com/google-deepmind/formal-conjectures/pull/8225).

<details>
<summary>Six more merged changes and my role</summary>

| Project | Evidence | My role |
| --- | --- | --- |
| OpenAI Agents SDK | [#6236](https://github.com/openai/openai-agents-python/issues/6236) → [#6276](https://github.com/openai/openai-agents-python/pull/6276) | Reported a graph assertion that passed regardless of the graph; supplied a mutation test. |
| OpenAI Agents SDK | [#6072](https://github.com/openai/openai-agents-python/issues/6072) → [#6237](https://github.com/openai/openai-agents-python/pull/6237) | Reported a session-resume defect involving explicit tool-call rejections; credited in follow-up [#6298](https://github.com/openai/openai-agents-python/pull/6298), not counted separately. |
| OpenAI Agents SDK | [#5567](https://github.com/openai/openai-agents-python/issues/5567) → [#5634](https://github.com/openai/openai-agents-python/pull/5634) | Reported missing completed guardrail results in tripwire details. |
| OpenAI Agents SDK | [#5469 discussion](https://github.com/openai/openai-agents-python/issues/5469#issuecomment-6734056709) → [#5644](https://github.com/openai/openai-agents-python/pull/5644) | Identified a retry boundary case during fix review. |
| OpenAI Agents SDK | [#5451](https://github.com/openai/openai-agents-python/issues/5451) → [#6258](https://github.com/openai/openai-agents-python/pull/6258) | Reproduced an existing defect and compared candidate patches. |
| OpenAI Agents SDK | [#6007](https://github.com/openai/openai-agents-python/issues/6007) → [#6288](https://github.com/openai/openai-agents-python/pull/6288) | Compared candidate fixes across edge cases. |

</details>

## Public research

[46 public reports, 27 Sep–2 Dec 2026](https://github.com/issues?q=is%3Aissue+is%3Apublic+author%3ALucaFrancoAtlas+-user%3ALucaFrancoAtlas+created%3A2026-09-27..2026-12-02) · [Archived report index](https://github.com/LucaFrancoAtlas/LucaFrancoAtlas/blob/5b5bdee2f7cb2926e0e32bdcdf141fdc5a081304/README.md#full-portfolio-all-46-public-reports)

[Reproducible experiment: market-data repair](https://github.com/LucaFrancoAtlas/Kipp-Bericht-) — I froze the rule before the first run, tested it against six deliberately broken variants, and documented the null result: no signal changes among 21 comparable stocks; 9 could not be compared.

Earlier upstream acknowledgments use my former handle, `lucafranco1994pot-cloud`. Confidential security work is not included in the public research count.

## Work with me

- Roles: Open to junior and part-time opportunities in AI reliability, evaluation, software verification, and research engineering. Nuremberg or remote.
- Independent audits: Scoped reviews of agent runtimes, test suites, and evaluation pipelines. Deliverables: reproducible findings, regression checks, and a prioritized remediation summary.
