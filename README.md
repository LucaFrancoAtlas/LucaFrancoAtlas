# Five reports. Five fixes. One OpenAI release.

On 23 December 2026, I reported [five bugs](https://github.com/openai/openai-agents-python/issues?q=is%3Aissue%20author%3ALucaFrancoAtlas%20created%3A2026-12-23) in the OpenAI Agents SDK for Python. Maintainers merged all five fixes **within 24 hours of my first report**. They shipped together in [v0.30.0](https://github.com/openai/openai-agents-python/releases/tag/v0.30.0).

> **The retry succeeded. My mock payment tool ran twice.**
>
> In two offline tests, I forced the same save to fail. The payment tool ran once on its own. When an email also needed approval, the model could no longer see the first payment on retry, so it requested a second one.
>
> [Read my report](https://github.com/openai/openai-agents-python/issues/6974) · [See the fix](https://github.com/openai/openai-agents-python/pull/6976)

<details>
<summary><strong>All five reports and the fixes that shipped</strong></summary>

| What went wrong | Report → fix |
| --- | --- |
| A failed restart could replace the last good workspace snapshot with an empty one. | [#6968](https://github.com/openai/openai-agents-python/issues/6968) → [#6969](https://github.com/openai/openai-agents-python/pull/6969) |
| A timeout blocked a retry the app had explicitly approved. | [#6970](https://github.com/openai/openai-agents-python/issues/6970) → [#6973](https://github.com/openai/openai-agents-python/pull/6973) |
| Retrying after a failed save could repeat a completed tool call. | [#6974](https://github.com/openai/openai-agents-python/issues/6974) → [#6976](https://github.com/openai/openai-agents-python/pull/6976) |
| Compacting a session could silently drop new messages. | [#6977](https://github.com/openai/openai-agents-python/issues/6977) → [#6980](https://github.com/openai/openai-agents-python/pull/6980) · [Follow-up #6984](https://github.com/openai/openai-agents-python/pull/6984) (outside the 24-hour window) |
| A large terminal paste could freeze the entire event loop. | [#6981](https://github.com/openai/openai-agents-python/issues/6981) → [#6983](https://github.com/openai/openai-agents-python/pull/6983) |

First report 23 Dec 2026 at 05:41:07 UTC · Last merge 24 Dec 2026 at 05:04:57 UTC

</details>

## Luca Franco · Independent software verification

I use **ATLAS**, my AI-assisted verification framework, to build two tests that differ in one detail and show why only one fails.

Nuremberg region, Germany · **Open to jobs and paid pilots** · [Work with me](#work-with-me)

[15 merged OpenAI pull requests](https://github.com/search?q=org%3Aopenai+is%3Apr+is%3Amerged+mentions%3ALucaFrancoAtlas&type=pullrequests) credit my work across code, tests and documentation. [One maintainer](https://github.com/openai/openai-agents-python/pull/6616) thanked me for “the reproducer, patch and tests”.

### OpenAI · Reliability fixes

**Codex Security · Recovering interrupted scans**  
When a scan stopped, recovery could silently drop distinct findings that looked alike. Across 223 simulated scan interruptions, recovery missed **17 findings before my patch and none afterward**. OpenAI merged [my fix and two regression tests](https://github.com/openai/codex-security/pull/4318).

**Guardrails · Measuring detection across conversation turns**  
I ran the same four simulated conversations twice. Adding a second check cut the first check’s measured recall **from 2/2 to 1/2** because the evaluator stopped both checks as soon as either triggered. OpenAI [fixed the evaluator](https://github.com/openai/openai-guardrails-python/pull/190) after [my report](https://github.com/openai/openai-guardrails-python/issues/168).

### Security reports

**OpenAI Agents SDK · Python and JavaScript**  
I rejected a tool call, then chose “always approve” for a different call to the same tool. **The rejected call ran when the agent resumed.** OpenAI credited [my report](https://github.com/openai/openai-agents-python/issues/6072) in the release notes for [Python 0.26.2](https://github.com/openai/openai-agents-python/releases/tag/v0.26.2) and [JavaScript 0.23.1](https://github.com/openai/openai-agents-js/releases/tag/%40openai%2Fagents%400.23.1).

**OpenAI Guardrails · URL validation**  
The filter could approve a URL that another parser read as a different destination. OpenAI [credited my private report in the merged fix](https://github.com/openai/openai-guardrails-python/pull/184), which checks both the original and normalized URL.

**Gainium · Critical · Unauthorized container control**  
After a password reset in my local test, Gainium’s main API rejected the old session, but its admin service still accepted it. Self-hosted installations using the old sample secret also allowed container control without an account. Gainium [credited me as the reporter](https://github.com/Gainium/admin-sh/security/advisories/GHSA-wp4p-m9mw-hj3x) and fixed both cases in `admin-sh` 1.4.6 and the updated Docker configuration.

**Gainium · High · Cross-account access**  
In a local test with three fictional accounts, **I signed in as Alice and could read Bob’s and Carol’s hedge deals.** Gainium fixed the issue in 1.159.22 and [credited me as the reporter](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-xmj2-6j58-3fhp).

### Google DeepMind · `research open` → `research solved`

I reported [`n = 14` and `n = 286`](https://github.com/google-deepmind/formal-conjectures/issues/8191) as counterexamples to a prime-counting conjecture in *Formal Conjectures*. A reviewer [checked all eight cases at `n = 14` independently](https://github.com/google-deepmind/formal-conjectures/pull/8225#pullrequestreview-6042882912). [WorldianAI’s merged Lean proof](https://github.com/google-deepmind/formal-conjectures/pull/8225) used that single counterexample to [disprove the conjecture](https://github.com/google-deepmind/formal-conjectures/pull/8225/files).

## [A(18,6,5) · Can 70 codewords coexist?](https://github.com/LucaFrancoAtlas/a18-6-5-beweis)

How many 18-bit strings with exactly five ones can we choose if every pair differs in at least six positions? [Brouwer’s table](https://aeb.win.tue.nl/codes/Andw.html) lists **69 to 72**. [Three Lean-checked examples](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/blob/main/audit-2026-12-21/Hamming69.lean) show that 69 is possible.

### [70 · Is 69 the maximum?](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/issues/1)

My search found **no 70-word code** across [65 starting cases](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/blob/main/audit-2026-12-21/extended/terminal_counts.json) and 208,817,218 candidate extensions. If the search covers every possibility, 69 is optimal. [Check one branch and its certificate](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/blob/main/audit-2026-12-21/CHECKS.md#test-one-70-word-branch-first).

### [71 · Proposed upper bound](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/issues/2)

To rule out 72 codewords, I reduced the problem to [39,176 cases](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/blob/main/audit-2026-12-21/expected71.json). A [second implementation](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/blob/main/audit-2026-12-21/cover71.py) checked all of them by exact cover and found **zero completions**.

Both claims still need independent review of the reductions and search coverage. [Reproduce both checks](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/blob/main/audit-2026-12-21/CHECKS.md) · [See what Lean proves](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/blob/main/audit-2026-12-21/LinkBound70.lean)

**[Other research](https://github.com/LucaFrancoAtlas/mathematical-research)** · [Erdős 64 · Cube lifts](https://github.com/LucaFrancoAtlas/mathematical-research/issues/1) · [Erdős 86 · Hypercubes](https://github.com/LucaFrancoAtlas/mathematical-research/issues/2) · [Gaps after squares · 73 and 158](https://github.com/LucaFrancoAtlas/mathematical-research/issues/3)

<details>
<summary><strong>More fixes and security advisories</strong></summary>

**Gainium** · Two earlier advisories cover [restricted keys changing other bots’ settings](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-p9v5-x3f5-cv3f) and [read-only keys exposing webhook identifiers](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-mr6x-5vjg-9vcv). Both are rated Moderate.

| Project | Failure | Report → fix |
| --- | --- | --- |
| Agents SDK | A blocked tool kept asking for approval. | [#6572](https://github.com/openai/openai-agents-python/issues/6572) → [#6616](https://github.com/openai/openai-agents-python/pull/6616) |
| Agents SDK | One null entry hid earlier session history. | [#6423](https://github.com/openai/openai-agents-python/issues/6423) → [#6449](https://github.com/openai/openai-agents-python/pull/6449) |
| Agents SDK | Two agents used 10 and 200 tokens. Each showed 210. | [#6314](https://github.com/openai/openai-agents-python/issues/6314) → [#6323](https://github.com/openai/openai-agents-python/pull/6323) |
| Agents SDK | A failed safety check hid other completed results. | [#5567](https://github.com/openai/openai-agents-python/issues/5567) → [#5634](https://github.com/openai/openai-agents-python/pull/5634) |
| CCXT | Kraken Futures fills were counted twice. | [#31363](https://github.com/ccxt/ccxt/issues/31363) → [#31364](https://github.com/ccxt/ccxt/pull/31364) → [#31479](https://github.com/ccxt/ccxt/pull/31479) |
| ib_async | A live order appeared cancelled. | [#259](https://github.com/ib-api-reloaded/ib_async/issues/259) → [e095e9b](https://github.com/ib-api-reloaded/ib_async/commit/e095e9b9f24f041ecf56a1aac73a6d5e1d233623) |
| Gainium | A bot could stop with its position still open. | [#21](https://github.com/Gainium/main-app-sh/issues/21) → [89570d8](https://github.com/Gainium/main-app-sh/commit/89570d8754c1d76a0271ab166c39e5d59c313c63) |

Some credits use my former handle, `lucafranco1994pot-cloud`. Maintainers wrote the final fixes unless otherwise credited.

</details>

## Work with me

**What must your agent never do, even on a retry?** I’ll test one workflow against one rule and give you a check you can rerun. If it fails, you’ll get a minimal example alongside a passing control.

[Start a project inquiry](https://github.com/LucaFrancoAtlas/LucaFrancoAtlas/issues/new?title=Project%20inquiry) · This opens a public issue. Please leave out confidential details.
