# Luca Franco · Software verification

I test how AI agents handle retries, crashes and approvals. In mathematics, I look for counterexamples and check proofs in Lean.

I develop LLAtlas in natural language and direct AI systems to translate my ideas into executable code and run tests. I design the verification methods, challenge the results and decide which findings are ready to submit.

Self-taught · Independent research since September 2026 · Nuremberg region, Germany  
**I’d love to contribute to more projects.** I’m also open to **entry-level roles** in software testing, AI evaluation, technical support or documentation.

[Software](#software) · [Security reports](#security-reports) · [Mathematics](#mathematics) · [Work with me](#work-with-me)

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

**OpenAI Codex Security** · In 223 simulated scan interruptions, [my merged patch](https://github.com/openai/codex-security/pull/4318) reduced missed findings from **17 to zero**.

**LiteLLM** · Adding a description to a nested field could make OpenAI and Azure OpenAI reject the request. [LiteLLM adopted my design](https://github.com/BerriAI/litellm/pull/63010) to keep strict validation and limit the change to affected providers. I’m a [co-author of the merged commit](https://github.com/BerriAI/litellm/commit/c36c0671d0dac6c8ed4f8d2de7f6ffd0f490644e).

**Dask** · In my test, Dask silently reused the result of `d + x` for `d + x.T`. [My merged patch](https://github.com/dask/dask/pull/13036) accounts for memory order so Dask can tell the array and its transpose apart.

**OpenAI Agents SDK** · In [my test](https://github.com/openai/openai-agents-python/issues/7128), the reviewer saw `dryRun=true` but the Python function received `dry_run=False`. OpenAI [added a preview](https://github.com/openai/openai-agents-python/pull/7133) so reviewers can compare both values before approving supported calls.

**LangChain** · Omitting `recursive` bypassed human review even though the tool defaulted to `True`. I tested two ways to trigger review. [LangChain merged both examples](https://github.com/langchain-ai/docs/pull/9375).

**My role in 27 merged OpenAI pull requests** · I [authored one](https://github.com/openai/codex-security/pull/4318). Maintainers [credited me in 15 others](https://github.com/search?q=org%3Aopenai+is%3Apr+is%3Amerged+mentions%3ALucaFrancoAtlas&type=pullrequests) and addressed my reports or questions in 11 more.

<details>
<summary><strong>More fixes and documentation</strong></summary>

[An OpenAI maintainer](https://github.com/openai/openai-agents-python/pull/6616) thanked me for “the reproducer, patch and tests”.

**SaveSlot** · Retrying a refused confirmation could approve content the user had never seen. [My report](https://github.com/fluxvita/saveslot/discussions/1547) → [design decision](https://github.com/fluxvita/saveslot/pull/1550) → [merged fix and tests](https://github.com/fluxvita/saveslot/pull/1611).

**OpenAI Guardrails** · Adding a second check cut measured recall from **2/2 to 1/2** because either check could stop both. [My report](https://github.com/openai/openai-guardrails-python/issues/168) → [evaluator fix](https://github.com/openai/openai-guardrails-python/pull/190).

| Project | What I reported | Report → change |
| --- | --- | --- |
| Agents SDK | A session could delete a message before checking whether it could decode it. | [#7157](https://github.com/openai/openai-agents-python/issues/7157) → [#7160](https://github.com/openai/openai-agents-python/pull/7160) (custom decoder only) |
| Agents SDK | Starting a second run while approval was pending could separate a tool call from its result. | [#6629](https://github.com/openai/openai-agents-python/issues/6629) → [guide #6656](https://github.com/openai/openai-agents-python/pull/6656) |
| Agents SDK | A blocked tool kept asking for approval. | [#6572](https://github.com/openai/openai-agents-python/issues/6572) → [#6616](https://github.com/openai/openai-agents-python/pull/6616) |
| Agents SDK | One null entry hid earlier session history. | [#6423](https://github.com/openai/openai-agents-python/issues/6423) → [#6449](https://github.com/openai/openai-agents-python/pull/6449) |
| Agents SDK | Two agents used 10 and 200 tokens. Each showed 210. | [#6314](https://github.com/openai/openai-agents-python/issues/6314) → [#6323](https://github.com/openai/openai-agents-python/pull/6323) |
| Agents SDK | A failed safety check hid other completed results. | [#5567](https://github.com/openai/openai-agents-python/issues/5567) → [#5634](https://github.com/openai/openai-agents-python/pull/5634) |
| CCXT | Kraken Futures fills were counted twice. | [#31363](https://github.com/ccxt/ccxt/issues/31363) → [#31364](https://github.com/ccxt/ccxt/pull/31364) → [#31479](https://github.com/ccxt/ccxt/pull/31479) |
| ib_async | A live order appeared cancelled. | [#259](https://github.com/ib-api-reloaded/ib_async/issues/259) → [e095e9b](https://github.com/ib-api-reloaded/ib_async/commit/e095e9b9f24f041ecf56a1aac73a6d5e1d233623) |
| Gainium | A bot could stop with its position still open. | [#21](https://github.com/Gainium/main-app-sh/issues/21) → [89570d8](https://github.com/Gainium/main-app-sh/commit/89570d8754c1d76a0271ab166c39e5d59c313c63) |

Some credits use my former handle, `lucafranco1994pot-cloud`. Maintainers wrote the final fixes unless otherwise credited.

</details>

<details>
<summary><strong>Submitted for review · Microsoft Research Z3, CrewAI, LlamaIndex and CPython</strong></summary>

**Z3 (Microsoft Research)** · I submitted two patches with regression tests for quantifier elimination. [One formula](https://github.com/Z3Prover/z3/pull/12583) simplified to `true` even though the variable had to equal 1. [Another](https://github.com/Z3Prover/z3/pull/12584) admitted odd numbers even though the input had to be even.

**CrewAI** · I proposed changes to [LanceDB updates](https://github.com/crewAIInc/crewAI/pull/11748) and [memory consolidation](https://github.com/crewAIInc/crewAI/pull/11768) to preserve existing memories when a write fails. In [four failure tests for Liquid Memory](https://github.com/SAWM-io/liquid-memory/pull/10), retrying the same plan with the consolidation patch stored one entry each time. Starting a new plan could still create a duplicate.

**LlamaIndex** · If an embedding request times out, the old document can disappear from the index. [My patch](https://github.com/run-llama/llama_index/pull/25240) prepares the replacement before deleting the original.

**CPython** · I checked 102,481 file positions across 14 encodings for [my proposal to support `tell()` while reading a file line by line](https://github.com/python/cpython/pull/165123).

[Redis async retries](https://github.com/redis/redis-py/pull/4888) · [Lark parser crash](https://github.com/lark-parser/lark/pull/1793) · [Narwhals Arrow conversion](https://github.com/narwhals-dev/narwhals/pull/4328)

</details>

## Security reports

**OpenAI Agents SDK** · I rejected one call and chose “always approve” for another call to the same tool. **The rejected call ran on resume.** OpenAI [fixed the Python behavior](https://github.com/openai/openai-agents-python/pull/6237) and credited [my report](https://github.com/openai/openai-agents-python/issues/6072) in the [Python](https://github.com/openai/openai-agents-python/releases/tag/v0.26.2) and [JavaScript](https://github.com/openai/openai-agents-js/releases/tag/%40openai%2Fagents%400.23.1) releases.

**Gainium** credited me in four published advisories, including [Critical · unauthorized container control](https://github.com/Gainium/admin-sh/security/advisories/GHSA-wp4p-m9mw-hj3x) and [High · cross-account access](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-xmj2-6j58-3fhp).

<details>
<summary><strong>OpenAI Guardrails and Gainium findings</strong></summary>

**OpenAI Guardrails** · Two parsers disagreed on a URL’s destination. OpenAI [credited my report in the fix](https://github.com/openai/openai-guardrails-python/pull/184).

**Gainium** · After a password reset, the admin service still accepted a session the main API rejected. In another local test, Alice could read two other accounts’ hedge deals.

Two further advisories cover [restricted keys changing other bots’ settings](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-p9v5-x3f5-cv3f) and [read-only keys exposing webhook identifiers](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-mr6x-5vjg-9vcv).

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

**Google DeepMind · `research open` → `research solved`**  
I reported [two counterexamples](https://github.com/google-deepmind/formal-conjectures/issues/8191) to a prime-counting conjecture. [WorldianAI’s merged Lean proof](https://github.com/google-deepmind/formal-conjectures/pull/8225) used `n = 14` to [disprove it](https://github.com/google-deepmind/formal-conjectures/pull/8225/files).

**Leaps in Bounds** · My two merged submissions cover [a Lean proof of H(50) ≥ 246](https://github.com/daniel-munro/leaps-in-bounds/pull/947) and [exact certificates for four known Heilbronn lower bounds](https://github.com/daniel-munro/leaps-in-bounds/pull/1129).

<details>
<summary><strong>24-disc coverings, proof checks, Conway’s 99-graph and fair division</strong></summary>

**24-disc coverings** · Building on the project’s proof of the optimal radius, I [submitted a Lean classification of all optimal layouts](https://github.com/matrixfang/disk-covering/pull/1) for review. Up to rotation and relabelling, 23 centres are fixed. The last disc can move as long as it covers five specific points.

**Formal Conjectures** · A reviewer [independently checked all eight cases](https://github.com/google-deepmind/formal-conjectures/pull/8225#pullrequestreview-6042882912) at `n = 14`. My second counterexample was `n = 286`.

**Leaps in Bounds** · Claude wrote the proof of the known bound H(50) ≥ 246 within ATLAS (now LLAtlas). Lean checked all **12,423 branches**. [Merged certificate](https://github.com/daniel-munro/leaps-in-bounds/blob/main/certificates/admissible-tuple/admissible-tuple-50-lower-246.yml). For Heilbronn, Codex reconstructed exact coordinates that attain the four bounds.

**Conway’s 99-graph** · In a hypothetical 99-graph, call two disjoint triangles partners if three edges connect them. I showed that if every triangle in a nonempty group has at least nine partners in that group, the group contains **at least 49 triangles**. [The project merged the argument](https://github.com/1337isnot1337/solved-conjectures/pull/2918). Whether the graph exists remains open.

**Fair division** · My [EFX draft and checks](https://github.com/LucaFrancoAtlas/efx-few-queries) propose a minimum of **2n − 2 yes/no questions** in one round for n ≥ 4 people and 2n + 1 goods, with at most two goods below each person’s maximum value. The draft has not been peer reviewed.

[More research notes and checks](https://github.com/LucaFrancoAtlas/mathematical-research) · Cycles in cubes, hypercube density and prime divisors after squares

</details>

## Work with me

**Have a project I could help with?** I can help reproduce a tricky bug, test how an AI tool handles mistakes or check whether a new user can follow your setup guide.

I’m interested in open-source projects, small paid pilots and longer-term collaborations.

For project ideas, job opportunities or private inquiries, email me using the address in my profile sidebar. You can also [open a public project inquiry](https://github.com/LucaFrancoAtlas/LucaFrancoAtlas/issues/new?title=Project%20inquiry) without sharing confidential details.
