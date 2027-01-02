# Luca Franco · Software testing and verification

I look for silent failures in software. In one offline test, a retry succeeded and [a mock payment went through twice](https://github.com/openai/openai-agents-python/issues/6974). In a trading simulation, [an active order appeared cancelled](https://github.com/ib-api-reloaded/ib_async/issues/259).

**I’d love to help with more open source projects.** I’m also open to entry-level roles in software testing, AI evaluation, technical support and documentation. [Work with me](#work-with-me)

I’m self-taught and based near Nuremberg, Germany. I started independent research in September 2026. I design tests in plain language, use AI to write and run code, and check the results before submitting them. I call this approach **LLAtlas**.

[Project feedback](#project-feedback) · [Software](#software) · [Security reports](#security-reports) · [Mathematics](#mathematics)

## Project feedback

**OpenAI Agents SDK** · The [Python](https://github.com/openai/openai-agents-python/releases/tag/v0.26.2) and [JavaScript](https://github.com/openai/openai-agents-js/releases/tag/%40openai/agents%400.23.1) releases both list [my report](https://github.com/openai/openai-agents-python/issues/6072) under **Special thanks**.

> “Thanks to **Luca Franco** for disclosing the risk of running a previously rejected tool call after a change to the tool's approval default.”

**Narwhals** · [Maintainer Francesco Bruzzesi](https://github.com/FBruzzesi/FBruzzesi/blob/main/README.md#L12) singled out an edge case in [his review of my Arrow export fix](https://github.com/narwhals-dev/narwhals/pull/4328#pullrequestreview-6394988536).

> “Thanks a lot @LucaFrancoAtlas for the fix, and for checking what happens to a frame with no columns 🙏🏼”

**LiteLLM** · [kenneth-berri](https://github.com/BerriAI/litellm/issues/62539#issuecomment-8314244002) tested my examples live and merged two fixes. I’m credited as co-author on both, one for [chat responses](https://github.com/BerriAI/litellm/commit/c36c0671d0dac6c8ed4f8d2de7f6ffd0f490644e) and one for [tools and the Responses API](https://github.com/BerriAI/litellm/commit/6e39f0594e89a4b0e60469220a1f0bbb60b97ae5).

> “It is your patch without the Azure o-series part, and you are credited as co-author on the commit again. Thank you for the patch and the tests.”

**ib_async** · [Maintainer Matt Stancliff](https://github.com/ib-api-reloaded/ib_async/blob/main/README.md#L774) thanked me for [checking when an order was still active](https://github.com/ib-api-reloaded/ib_async/issues/259#issuecomment-7181880422). [My follow-up](https://github.com/ib-api-reloaded/ib_async/issues/259#issuecomment-7184422735) led to [three more corrections](https://github.com/ib-api-reloaded/ib_async/issues/259#issuecomment-7195794796).

> “Thanks for the systematic comparison.”

**CrewAI** · In a local test, [crazysoftwarecoder](https://github.com/crewAIInc/crewAI/pull/11057#issuecomment-8302643071) confirmed that my patch reduced the number of bookings per call **from six to one**. Their [pull request](https://github.com/crewAIInc/crewAI/pull/11057) credits both patches.

> “Thanks to Luca Franco for the reproduction, proposed patch and regression cases and the follow-up patch and tests.”

<details>
<summary><strong>More feedback on tests, reports and documentation</strong> · Google ADK, Dask, TypeORM, Liquid Memory and others</summary>

### Data and developer tools

- **Google ADK** · I showed that the Firestore memory service could silently skip text in languages such as Japanese and Arabic. [llalitkumarrr](https://github.com/google/adk-python/issues/8602#issuecomment-7766263607) wrote “Thanks for the detailed report and repro. We were able to reproduce this issue at our end.” [The patch author](https://github.com/google/adk-python/issues/8602#issuecomment-8007332763) also thanked both of us for checking search and planning tests.
- **TypeORM** · I compared tests for PostgreSQL dates across time zones. [Pull request author farisbasha](https://github.com/typeorm/typeorm/pull/13137#issuecomment-7529114596) wrote “Thanks @LucaFrancoAtlas, this breakdown is really useful, especially the table showing which test catches which change.”
- **Dask** · After feedback on memory use, I revised my fix so Dask could tell an array from its transpose without an extra copy. [crusaderky](https://github.com/dask/dask/pull/13036#pullrequestreview-6574774953) approved it with “LGTM. Thank you!” and [merged the patch](https://github.com/dask/dask/pull/13036).
- **Narwhals** · My change keeps the pandas index from becoming an extra column in Arrow. [Francesco asked for a follow-up](https://github.com/narwhals-dev/narwhals/pull/4328#pullrequestreview-6513837662) on saving Parquet files and converting Dask tables. I [submitted it separately](https://github.com/narwhals-dev/narwhals/pull/4422).
- **Temporal** · The person who reported a workflow failure couldn’t share production data. [kkdy21 thanked me](https://github.com/temporalio/sdk-python/issues/1976#issuecomment-6672437194) for a synthetic example they used to compare four SDK versions.

### Agent memory and approvals

- **Liquid Memory** · [ulookme invited me](https://github.com/crewAIInc/crewAI/pull/11768#issuecomment-8287235652) to compare retrying a failed plan with starting a new one. The [review of my merged report](https://github.com/SAWM-io/liquid-memory/pull/10#pullrequestreview-6586829660) begins “Thanks, Luca. We reproduced your table offline on macOS arm64 with Python 3.11.14 and LanceDB 0.42.1.” All three repeats agreed across 80 cases.
- **SaveSlot** · [signalband replied](https://github.com/orgs/fluxvita/discussions/1547) “Thanks for the clear write-up.” My example showed how someone could approve a version they had never seen. The project [changed the rule](https://github.com/fluxvita/saveslot/pull/1550) and [merged a fix with tests](https://github.com/fluxvita/saveslot/pull/1611).
- **Claude Agent SDK** · I checked what happens when cancellation interrupts a write. [sylvesterkaczmarek](https://github.com/anthropics/claude-agent-sdk-python/issues/1554#issuecomment-6978438212) replied “Thanks for the careful reproduction, and for linking this to #1289.”

### Trading software

- **Gainium** · [aressanch](https://github.com/Gainium/exchange-connector-sh/issues/7#issuecomment-6486327493) wrote “Thanks. The offline reproduction with the real functions made this quick to confirm.” Gainium added all four of my cases to its tests and [deployed the fix](https://github.com/Gainium/exchange-connector-sh/commit/7d45d32df774f78ad58e8329258a44db7f59013d) for missing partial fills.
- **CCXT** · [cryptotestor](https://github.com/ccxt/ccxt/issues/31363#issuecomment-7168431959) wrote “Thanks for the detailed report and the offline repro” after confirming that Kraken Futures fills could be counted twice. [The fix](https://github.com/ccxt/ccxt/pull/31364) was part of a [merged batch](https://github.com/ccxt/ccxt/pull/31479).
- **ib_async** · The 3.0.0 changelog thanks me under my former username, `lucafranco1994pot-cloud`, in four entries covering [missing values](https://github.com/ib-api-reloaded/ib_async/blob/d16cfd66c89365a9eed46fab240835e99b94d253/docs/changelog.rst#L584-L591), [two kinds of refused requests](https://github.com/ib-api-reloaded/ib_async/blob/d16cfd66c89365a9eed46fab240835e99b94d253/docs/changelog.rst#L756-L781) and [order status](https://github.com/ib-api-reloaded/ib_async/blob/d16cfd66c89365a9eed46fab240835e99b94d253/docs/changelog.rst#L815-L829).

</details>

<details>
<summary><strong>15 merged OpenAI pull requests that thank me by username</strong></summary>

I’ve linked 15 pull requests whose authors thanked me in the description, sometimes alongside other contributors. Six use my earlier GitHub name, `lucafranco1994pot-cloud`.

**Agents SDK for Python** · [markstuart-oai](https://github.com/openai/openai-agents-python/pull/6616) on repeated approval prompts for a payment

> “Thanks to @LucaFrancoAtlas for the reproducer, patch and tests and for clarifying which ID the app needs.”

**Agents SDK for JavaScript** · [markstuart-oai](https://github.com/openai/openai-agents-js/pull/2877) on resuming a run after a booking succeeded

> “Thanks to @LucaFrancoAtlas for the booking example and for checking both streamed and saved runs.”

**OpenAI Guardrails** · [dhavalkapil-oai](https://github.com/openai/openai-guardrails-python/pull/184) on a report I submitted privately

> “Thanks to @LucaFrancoAtlas for discovering and privately reporting this issue.”

| What I contributed | Merged pull requests |
| --- | --- |
| Approval tests, booking example and private report | [#6616](https://github.com/openai/openai-agents-python/pull/6616) · [#2877](https://github.com/openai/openai-agents-js/pull/2877) · [#184](https://github.com/openai/openai-guardrails-python/pull/184) |
| Tests and examples for session history and rejected inputs | [#6687](https://github.com/openai/openai-agents-python/pull/6687) · [#6569](https://github.com/openai/openai-agents-python/pull/6569) · [#6516](https://github.com/openai/openai-agents-python/pull/6516) · [#6490](https://github.com/openai/openai-agents-python/pull/6490) · [#6489](https://github.com/openai/openai-agents-python/pull/6489) · [#6449](https://github.com/openai/openai-agents-python/pull/6449) |
| Usage diagnosis and a report about a lost rejection | [#6323](https://github.com/openai/openai-agents-python/pull/6323) · [#6298](https://github.com/openai/openai-agents-python/pull/6298) |
| Patch comparisons, a mutation test and a missing cancellation case | [#6288](https://github.com/openai/openai-agents-python/pull/6288) · [#6276](https://github.com/openai/openai-agents-python/pull/6276) · [#6271](https://github.com/openai/openai-agents-python/pull/6271) · [#6258](https://github.com/openai/openai-agents-python/pull/6258) |

I [shared an offline comparison](https://github.com/openai/openai-agents-python/issues/6628#issuecomment-7613911011) and explained what still needed a live test. [seratch](https://github.com/openai/openai-agents-python/issues/6628#issuecomment-7614037416), a [code owner](https://github.com/openai/openai-agents-python/blob/main/.github/CODEOWNERS) for the Python SDK, replied before [markstuart-oai confirmed the failure live](https://github.com/openai/openai-agents-python/issues/6628#issuecomment-7639859704).

> “Thanks for putting together the A/B script and for being transparent about the limitations of the offline verification.”

</details>

## Software

**Z3 · Microsoft Research**  
Z3 merged two of my fixes for wrong answers in its logic solver. [One formula](https://github.com/Z3Prover/z3/pull/12583) came back as always true even though the variable had to equal 1. In my tests on 672 related formulas, wrong answers fell from **134 to 0**. [The other fix](https://github.com/Z3Prover/z3/pull/12584) ruled out odd numbers where only even numbers were possible.

**OpenAI Agents SDK · Five fixes in one release**  
I reported five bugs on 23 December 2026. The maintainers merged all five fixes within 24 hours of the first report and shipped them in [Python v0.30.0](https://github.com/openai/openai-agents-python/releases/tag/v0.30.0). In [the mock payment test](https://github.com/openai/openai-agents-python/issues/6974), the second charge happened only when an email also needed approval. [The fix](https://github.com/openai/openai-agents-python/pull/6976) preserved the first payment’s result across retries.

<details>
<summary><strong>All five reports and fixes</strong></summary>

| What went wrong | Report → fix |
| --- | --- |
| A failed restart could replace the last good workspace snapshot with an empty one. | [#6968](https://github.com/openai/openai-agents-python/issues/6968) → [#6969](https://github.com/openai/openai-agents-python/pull/6969) |
| A timeout blocked a retry the app had explicitly approved. | [#6970](https://github.com/openai/openai-agents-python/issues/6970) → [#6973](https://github.com/openai/openai-agents-python/pull/6973) |
| Retrying after a failed save could repeat a completed tool call. | [#6974](https://github.com/openai/openai-agents-python/issues/6974) → [#6976](https://github.com/openai/openai-agents-python/pull/6976) |
| Compacting a session could silently drop new messages. | [#6977](https://github.com/openai/openai-agents-python/issues/6977) → [#6980](https://github.com/openai/openai-agents-python/pull/6980) · [Follow-up #6984](https://github.com/openai/openai-agents-python/pull/6984) (outside the 24-hour window) |
| A large terminal paste could freeze the entire event loop. | [#6981](https://github.com/openai/openai-agents-python/issues/6981) → [#6983](https://github.com/openai/openai-agents-python/pull/6983) |

First report 23 Dec 2026 at 05:41:07 UTC · Last merge 24 Dec 2026 at 05:04:57 UTC

</details>

**LangChain · Documentation**  
A missing argument could cause an agent to skip human review even though the tool used `True` by default. I tested two ways to catch that case. [LangChain merged both examples](https://github.com/langchain-ai/docs/pull/9375).

<details>
<summary><strong>More fixes and project work</strong> · OpenAI, Dask, LiteLLM, CrewAI, LlamaIndex and Python</summary>

**OpenAI Codex Security** · In 223 simulated scan interruptions, [my merged patch](https://github.com/openai/codex-security/pull/4318) reduced missed findings from **17 to zero**.

**Dask** · In my test, Dask silently reused the result of `d + x` for `d + x.T`. [The fix](https://github.com/dask/dask/pull/13036) accounts for memory order.

**LiteLLM** · Adding a description to a nested field could make a valid request fail. The [first change](https://github.com/BerriAI/litellm/pull/63010) kept strict validation for chat response formats. The [second](https://github.com/BerriAI/litellm/pull/63098) extended it to tools and the Responses API. [Some cases remain open](https://github.com/BerriAI/litellm/issues/62539#issuecomment-8314244002), including Azure o-series deployments.

**OpenAI Agents SDK** · In [my test](https://github.com/openai/openai-agents-python/issues/7128), the reviewer saw `dryRun=true` but the Python function received `dry_run=False`. OpenAI [added a preview](https://github.com/openai/openai-agents-python/pull/7133) so reviewers can compare both values before approving supported calls.

Other reports led to [guidance on overlapping runs](https://github.com/openai/openai-agents-python/pull/6656), [a fix for missing results from completed checks](https://github.com/openai/openai-agents-python/pull/5634) and [a fix for message deletion when a custom decoder fails](https://github.com/openai/openai-agents-python/pull/7160).

**CrewAI** · I proposed changes to [LanceDB updates](https://github.com/crewAIInc/crewAI/pull/11748) and [memory consolidation](https://github.com/crewAIInc/crewAI/pull/11768) to preserve existing memories when a write fails. In [four failure tests for Liquid Memory](https://github.com/SAWM-io/liquid-memory/pull/10), retrying the same plan with the consolidation patch stored one entry each time. Starting a new plan could still create a duplicate.

**LlamaIndex** · If an embedding request times out, the old document can disappear from the index. [My patch](https://github.com/run-llama/llama_index/pull/25240) prepares the replacement before deleting the original.

**CPython** · I checked 102,481 file positions across 14 encodings for [a proposal to support `tell()` while reading line by line](https://github.com/python/cpython/pull/165123). The proposal closed without a merge.

**Redis** · On my [proposal for asynchronous retries](https://github.com/redis/redis-py/pull/4888), [project collaborator vladvildanov](https://github.com/redis/redis-py/pull/4888#issuecomment-8216590692) wrote “Hey @LucaFrancoAtlas, thank you for your contribution!”

[Lark parser crash](https://github.com/lark-parser/lark/pull/1793) · [Narwhals Arrow conversion](https://github.com/narwhals-dev/narwhals/pull/4328)

</details>

## Security reports

**Gainium** credits me as the reporter on four published advisories, including [this one about read-only keys](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-mr6x-5vjg-9vcv).

> “Thanks to @LucaFrancoAtlas for the report and the suggested fix.”

<details>
<summary><strong>Public reports and fixes at Gainium and OpenAI</strong></summary>

The other three Gainium advisories cover [container access](https://github.com/Gainium/admin-sh/security/advisories/GHSA-wp4p-m9mw-hj3x), [cross-account access](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-xmj2-6j58-3fhp) and [the scope of restricted keys](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-p9v5-x3f5-cv3f).

**OpenAI Agents SDK** · I rejected one call and chose “always approve” for another call to the same tool. The rejected call ran on resume. [My report](https://github.com/openai/openai-agents-python/issues/6072) led to a [Python fix](https://github.com/openai/openai-agents-python/pull/6237), a [follow-up](https://github.com/openai/openai-agents-python/pull/6293) and a [JavaScript fix](https://github.com/openai/openai-agents-js/pull/2806).

**OpenAI Guardrails** · Two parsers disagreed about a URL’s destination. OpenAI [credited my report in the fix](https://github.com/openai/openai-guardrails-python/pull/184). Separately, a [test I reported](https://github.com/openai/openai-guardrails-python/issues/168) showed that adding a second check could hide a correct result. [The evaluator now tracks each check separately](https://github.com/openai/openai-guardrails-python/pull/190).

</details>

## Mathematics

**How many 18-bit words can you choose if each has five ones and every pair differs in at least six places?**  
I published a [Lean 4 proof of A(18,6,5) = 69](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/tree/main/lean-proof-2027-01-02) after [yaosio’s earlier computational proof](https://github.com/lefttosolve2/open-math-agents/issues/357150). My [build log](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/blob/main/lean-proof-2027-01-02/logs/full-rebuild-2027-01-02.txt) covers all 82 classes. I’m still looking for [an independent rebuild and expert review](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/issues/1#issuecomment-8305134002).

[PRSadmin](https://github.com/PRSadmin) [wrote](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/issues/1#issuecomment-8225325076) “Thank you for the careful reply, and for taking both remarks.” I later checked [their independent implementation](https://github.com/PRSadmin/a18-6-5-verification) of my earlier search and found an indexing error that ruled out too many cases. [Their correction](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/issues/1#issuecomment-8229671811) explains what went wrong.

> “Luca found a bug in the second implementation we published, and it is real.”

<details>
<summary><strong>Three different 69-word codes and related bounds</strong></summary>

I also checked [three different 69-word codes](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/blob/6cce676feeed5dfdbc2700aa84098d166953c10b/audit-2026-12-21/Hamming69.lean) in Lean. Could they be the same code with the bits rearranged? I used Python to count pairs that differ in exactly six positions. The three counts were **1,253, 1,264 and 1,258**. Rearranging the coordinates preserves that count, so no two of the codes are equivalent under a coordinate permutation.

[Review packages for three more proposed bounds](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/tree/main/related-bounds) cover A(19,6,5) ≤ 80, A(21,6,5) ≤ 117 and A(27,8,6) ≤ 133.

</details>

**Google DeepMind · Formal Conjectures**  
I reported [two counterexamples](https://github.com/google-deepmind/formal-conjectures/issues/8191) to a prime-counting conjecture. [WorldianAI’s merged Lean proof](https://github.com/google-deepmind/formal-conjectures/pull/8225) used `n = 14` to [disprove it](https://github.com/google-deepmind/formal-conjectures/pull/8225/files). The conjecture moved from `research open` to `research solved`.

**Leaps in Bounds** · My two merged submissions cover [a Lean proof of H(50) ≥ 246](https://github.com/daniel-munro/leaps-in-bounds/pull/947) and [exact certificates for four known Heilbronn lower bounds](https://github.com/daniel-munro/leaps-in-bounds/pull/1129).

<details>
<summary><strong>24-disc coverings, proof checks, Conway’s 99-graph and fair division</strong></summary>

**24-disc coverings** · Building on the project’s proof of the optimal radius, I [submitted a Lean classification of all optimal layouts](https://github.com/matrixfang/disk-covering/pull/1) for review. Up to rotation and relabelling, 23 centres are fixed. The last disc can move as long as it covers five specific points.

**Formal Conjectures** · A reviewer [independently checked all eight cases](https://github.com/google-deepmind/formal-conjectures/pull/8225#pullrequestreview-6042882912) at `n = 14`. My second counterexample was `n = 286`.

**Leaps in Bounds** · Claude wrote the proof of the known bound H(50) ≥ 246 within ATLAS (now LLAtlas). Lean checked all **12,423 branches**. [Merged certificate](https://github.com/daniel-munro/leaps-in-bounds/blob/main/certificates/admissible-tuple/admissible-tuple-50-lower-246.yml). For Heilbronn, Codex reconstructed exact coordinates that attain the four bounds.

**Conway’s 99-graph** · In a hypothetical 99-graph, call two disjoint triangles partners if three edges connect them. I showed that if every triangle in a nonempty group has at least nine partners in that group, the group contains **at least 49 triangles**. [The project merged the argument](https://github.com/1337isnot1337/solved-conjectures/pull/2918). The [contributor list](https://github.com/1337isnot1337/solved-conjectures/blob/de587ca9500da6f9c0a626d14903fad8dc4aea91/docs/CONTRIBUTORS.md#L33) credits the partial result. Whether the graph exists remains open.

**Optimization Problems** · The [project’s table](https://github.com/teorth/optimizationproblems/blob/ff2b17db66513cfab01911092a8382ec22d2f0ff/constants/90a.md#L58) credits my [independent checks](https://github.com/teorth/optimizationproblems/pull/266#issuecomment-7253862052) of a construction with 618,413 families of congruences. I checked the combinatorial construction, a SAT certificate and the final arithmetic. I didn’t verify the Lean proof or its correspondence with the SAT encoding.

**Fair division** · My [EFX draft and checks](https://github.com/LucaFrancoAtlas/efx-few-queries) propose a minimum of **2n − 2 yes/no questions** in one round for n ≥ 4 people and 2n + 1 goods, with at most two goods below each person’s maximum value. The draft has not been peer reviewed.

[More research notes and checks](https://github.com/LucaFrancoAtlas/mathematical-research) · Cycles in cubes, hypercube density and prime divisors after squares

</details>

## Work with me

Have a bug that’s hard to reproduce, an AI workflow that needs testing or a setup guide that could use a fresh pair of eyes? I’m interested in open source projects, small paid pilots and longer-term collaborations.

[Start a project conversation](https://github.com/LucaFrancoAtlas/LucaFrancoAtlas/issues/new?title=Project%20inquiry) or use the email in my profile if it’s visible to you. Please keep private details out of public issues.
