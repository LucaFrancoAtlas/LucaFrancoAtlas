# Luca Franco · Software verification

I test how AI agents handle retries, crashes and approvals. In mathematics, I look for counterexamples and use Lean to check proofs. I use **LLAtlas**, my AI-assisted verification framework, to make both kinds of work reproducible.

### How I work

I’m a self-taught researcher working at the intersection of AI, software verification and mathematics. I began my independent research in September 2026.

I develop LLAtlas in natural language and direct AI systems to translate my ideas into executable code and run tests. I design the verification methods, challenge the results and decide which findings are ready to submit.

Nuremberg region, Germany · **Open to roles in AI red teaming, agent testing and conversational AI design, as well as paid pilot projects** · [Work with me](#work-with-me)

[Software](#software) · [Security reports](#security-reports) · [Mathematics](#mathematics)

## Five reports. Five fixes. One OpenAI release.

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

## Software

**OpenAI Codex Security · Recovering interrupted scans**  
When a scan stopped, recovery could silently drop distinct findings that looked alike. Across 223 simulated scan interruptions, recovery missed **17 findings before my patch and none afterward**. OpenAI merged [my fix and two regression tests](https://github.com/openai/codex-security/pull/4318).

**LangChain · When a default value skips human review**  
In my Python test, the model omitted `recursive`. The approval check saw a missing key and let the call through. The tool used its default, `True`. I tested two ways to trigger review and [documented both in the merged guide update](https://github.com/langchain-ai/docs/pull/9375).

**At least 23 merged PRs across OpenAI repositories** · [1 I authored](https://github.com/openai/codex-security/pull/4318), [15 that credit my work](https://github.com/search?q=org%3Aopenai+is%3Apr+is%3Amerged+mentions%3ALucaFrancoAtlas&type=pullrequests) and 7 more that fixed issues I reported. [One maintainer](https://github.com/openai/openai-agents-python/pull/6616) thanked me for “the reproducer, patch and tests”.

<details>
<summary><strong>More reliability work · SaveSlot, Guardrails, trading systems and ongoing contributions</strong></summary>

**SaveSlot · Retrying a refused confirmation**  
SaveSlot refused a confirmation because the item had changed. **Repeating the same request could approve content the person had never seen.** The maintainers cited [my report](https://github.com/fluxvita/saveslot/discussions/1547) in their [design decision](https://github.com/fluxvita/saveslot/pull/1550) and [merged the fix with regression tests](https://github.com/fluxvita/saveslot/pull/1611).

**Guardrails · Measuring detection across conversation turns**  
I ran the same four simulated conversations twice. Adding a second check cut the first check’s measured recall **from 2/2 to 1/2** because the evaluator stopped both checks as soon as either triggered. OpenAI [fixed the evaluator](https://github.com/openai/openai-guardrails-python/pull/190) after [my report](https://github.com/openai/openai-guardrails-python/issues/168).

| Project | Failure | Report → fix |
| --- | --- | --- |
| Agents SDK | A blocked tool kept asking for approval. | [#6572](https://github.com/openai/openai-agents-python/issues/6572) → [#6616](https://github.com/openai/openai-agents-python/pull/6616) |
| Agents SDK | One null entry hid earlier session history. | [#6423](https://github.com/openai/openai-agents-python/issues/6423) → [#6449](https://github.com/openai/openai-agents-python/pull/6449) |
| Agents SDK | Two agents used 10 and 200 tokens. Each showed 210. | [#6314](https://github.com/openai/openai-agents-python/issues/6314) → [#6323](https://github.com/openai/openai-agents-python/pull/6323) |
| Agents SDK | A failed safety check hid other completed results. | [#5567](https://github.com/openai/openai-agents-python/issues/5567) → [#5634](https://github.com/openai/openai-agents-python/pull/5634) |
| CCXT | Kraken Futures fills were counted twice. | [#31363](https://github.com/ccxt/ccxt/issues/31363) → [#31364](https://github.com/ccxt/ccxt/pull/31364) → [#31479](https://github.com/ccxt/ccxt/pull/31479) |
| ib_async | A live order appeared cancelled. | [#259](https://github.com/ib-api-reloaded/ib_async/issues/259) → [e095e9b](https://github.com/ib-api-reloaded/ib_async/commit/e095e9b9f24f041ecf56a1aac73a6d5e1d233623) |
| Gainium | A bot could stop with its position still open. | [#21](https://github.com/Gainium/main-app-sh/issues/21) → [89570d8](https://github.com/Gainium/main-app-sh/commit/89570d8754c1d76a0271ab166c39e5d59c313c63) |

**Submitted patches** · [crewAI memory updates](https://github.com/crewAIInc/crewAI/pull/11748) · [Redis async retries](https://github.com/redis/redis-py/pull/4888) · [Lark parser crash](https://github.com/lark-parser/lark/pull/1793) · [Narwhals Arrow conversion](https://github.com/narwhals-dev/narwhals/pull/4328)

Some credits use my former handle, `lucafranco1994pot-cloud`. Maintainers wrote the final fixes unless otherwise credited.

</details>

## Security reports

**Gainium** credited me in four published advisories, including [Critical · unauthorized container control](https://github.com/Gainium/admin-sh/security/advisories/GHSA-wp4p-m9mw-hj3x) and [High · cross-account access](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-xmj2-6j58-3fhp).

**OpenAI Agents SDK · Python and JavaScript**  
I rejected a tool call, then chose “always approve” for a different call to the same tool. **The rejected call ran when the agent resumed.** OpenAI credited [my report](https://github.com/openai/openai-agents-python/issues/6072) in the release notes for [Python 0.26.2](https://github.com/openai/openai-agents-python/releases/tag/v0.26.2) and [JavaScript 0.23.1](https://github.com/openai/openai-agents-js/releases/tag/%40openai%2Fagents%400.23.1).

<details>
<summary><strong>OpenAI Guardrails and the four Gainium advisories</strong></summary>

**OpenAI Guardrails · URL validation**  
The filter could approve a URL that another parser read as a different destination. OpenAI [credited my private report in the merged fix](https://github.com/openai/openai-guardrails-python/pull/184), which checks both the original and normalized URL.

**Gainium · Critical · Unauthorized container control**  
After a password reset in my local test, Gainium’s main API rejected the old session, but its admin service still accepted it. Self-hosted installations using the old sample secret also allowed container control without an account. Gainium [credited me as the reporter](https://github.com/Gainium/admin-sh/security/advisories/GHSA-wp4p-m9mw-hj3x) and fixed both cases in `admin-sh` 1.4.6 and the updated Docker configuration.

**Gainium · High · Cross-account access**  
In a local test with three fictional accounts, **I signed in as Alice and could read Bob’s and Carol’s hedge deals.** Gainium fixed the issue in 1.159.22 and [credited me as the reporter](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-xmj2-6j58-3fhp).

**Gainium** · Two earlier advisories cover [restricted keys changing other bots’ settings](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-p9v5-x3f5-cv3f) and [read-only keys exposing webhook identifiers](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-mr6x-5vjg-9vcv). Both are rated Moderate.

</details>

## Mathematics

### Can 70 codewords coexist?

I verified [three codes with 69 words each](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/blob/6cce676feeed5dfdbc2700aa84098d166953c10b/audit-2026-12-21/Hamming69.lean) in Lean. Each word has 18 bits and exactly five ones. Within each code, every pair differs in at least six positions.

My [proposed exact value is A(18,6,5) = 69](https://github.com/LucaFrancoAtlas/a18-6-5-beweis). I reduced the search for a 70-word code to **23 types and 65 starting cases**. None of the 65 searches found a solution. [PRSadmin published an independent implementation](https://github.com/PRSadmin/a18-6-5-verification) of the finite checks. The [full argument remains open for review](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/issues/1).

<details>
<summary><strong>Why the three examples are different · Related bounds</strong></summary>

Could these be the same code with the bits rearranged? I used Python to count pairs that differ in exactly six positions. The three counts were **1,253, 1,264 and 1,258**. Rearranging the coordinates preserves that count, so no two of the codes are equivalent under a coordinate permutation.

[Review packages for three more proposed bounds](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/tree/main/related-bounds) cover A(19,6,5) ≤ 80, A(21,6,5) ≤ 117 and A(27,8,6) ≤ 133.

</details>

### Google DeepMind · `research open` → `research solved`

I reported [`n = 14` and `n = 286`](https://github.com/google-deepmind/formal-conjectures/issues/8191) as counterexamples to a prime-counting conjecture in *Formal Conjectures*. A reviewer [checked all eight cases at `n = 14` independently](https://github.com/google-deepmind/formal-conjectures/pull/8225#pullrequestreview-6042882912). [WorldianAI’s merged Lean proof](https://github.com/google-deepmind/formal-conjectures/pull/8225) used that single counterexample to [disprove the conjecture](https://github.com/google-deepmind/formal-conjectures/pull/8225/files).

### Leaps in Bounds · A Lean proof of H(50) ≥ 246

Every admissible set of 50 integers spans at least 246 from smallest to largest. I contributed a [formal proof of this known bound](https://github.com/daniel-munro/leaps-in-bounds/pull/947). A Claude agent working within ATLAS (now LLAtlas) wrote the proof, and the Lean kernel checked all 12,423 branches of the search. The project merged the [certificate](https://github.com/daniel-munro/leaps-in-bounds/blob/main/certificates/admissible-tuple/admissible-tuple-50-lower-246.yml) on 27 December 2026.

### Conway’s 99-graph · Partial result

In a hypothetical 99-graph, call two disjoint triangles partners if three edges connect them. I showed that if every triangle in a nonempty group has at least nine partners in that group, the group contains **at least 49 triangles**. [The project merged the argument](https://github.com/1337isnot1337/solved-conjectures/pull/2918). Whether the graph exists remains open.

### Fair division · Research draft

How many questions does it take to divide goods fairly if each person values all goods at their personal maximum with at most two exceptions? My [EFX draft and reproducible checks](https://github.com/LucaFrancoAtlas/efx-few-queries) give a proposed minimum of **2n − 2 yes/no questions** in one round for 2n + 1 goods and n ≥ 4 people. The draft has not been peer reviewed.

[More research notes and checks](https://github.com/LucaFrancoAtlas/mathematical-research) · Cycles in cubes, hypercube density and prime divisors after squares

## Work with me

**What must your agent never do, even on a retry?** I’ll test one workflow against one rule and give you a check you can rerun. If it fails, you’ll get a minimal example alongside a passing control.

**Private or job-related?** Email me at the address in my profile sidebar.

[Start a public project inquiry](https://github.com/LucaFrancoAtlas/LucaFrancoAtlas/issues/new?title=Project%20inquiry) · Please leave out confidential details.
