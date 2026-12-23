# Luca Franco

**I find failures that passing tests miss, and follow them until they are fixed.**
AI agents · software verification · Nuremberg region, Germany · Open to jobs and paid pilots

Each case starts with the smallest example that reproduces the failure. I then test a possible fix and report both to the maintainers. I work with ATLAS, my AI-assisted verification framework.

> **A user rejects an action. The agent runs it anyway.**
> In the OpenAI Agents SDK, approving one tool call with "always approve" erased an earlier rejection, so the rejected call still ran. OpenAI fixed it and thanked me by name in the [0.26.2 release notes](https://github.com/openai/openai-agents-python/releases/tag/v0.26.2).

**[15 merged OpenAI pull requests](https://github.com/search?q=org%3Aopenai+is%3Apr+is%3Amerged+mentions%3ALucaFrancoAtlas&type=pullrequests) credit my work**, across code, tests and documentation.

## From report to fix

Only cases that the maintainers have fixed. Newest first.

### OpenAI

| What went wrong | Report → fix | Time |
| --- | --- | --- |
| One failed resume replaced the last good sandbox snapshot with an empty workspace. | [#6968](https://github.com/openai/openai-agents-python/issues/6968) → [#6969](https://github.com/openai/openai-agents-python/pull/6969) | 23 Dec 2026<br>**2 h 42 min** |
| After a timeout, a retry was refused even though the app had explicitly approved it. | [#6970](https://github.com/openai/openai-agents-python/issues/6970) → [#6973](https://github.com/openai/openai-agents-python/pull/6973) | 23 Dec 2026<br>**1 h 15 min** |
| An approved tool call that could no longer run was offered for approval again and again. | [#6572](https://github.com/openai/openai-agents-python/issues/6572) → [#6616](https://github.com/openai/openai-agents-python/pull/6616) | 9 Dec 2026<br>38 h |
| One null entry in the database made the session history look finished too early. | [#6423](https://github.com/openai/openai-agents-python/issues/6423) → [#6449](https://github.com/openai/openai-agents-python/pull/6449) | 5 Dec 2026<br>29 h |
| Two parallel agents used 10 and 200 tokens. Each was shown as using 210. | [#6314](https://github.com/openai/openai-agents-python/issues/6314) → [#6323](https://github.com/openai/openai-agents-python/pull/6323) | 2 Dec 2026<br>**9 h 21 min** |
| A safety check stopped a run, but the results of other finished checks were missing. | [#5567](https://github.com/openai/openai-agents-python/issues/5567) → [#5634](https://github.com/openai/openai-agents-python/pull/5634) | 9 Nov 2026<br>2.5 days |

### Trading software and mathematics

| What went wrong | Report → fix | Time |
| --- | --- | --- |
| **CCXT:** Kraken Futures order fills were counted twice. | [#31363](https://github.com/ccxt/ccxt/issues/31363) → [#31479](https://github.com/ccxt/ccxt/pull/31479) | 5 Dec 2026<br>10 days |
| **Google DeepMind, Formal Conjectures:** a conjecture was still stated as open, although n = 14 and n = 286 contradict it. | [#8191](https://github.com/google-deepmind/formal-conjectures/issues/8191) → [#8225](https://github.com/google-deepmind/formal-conjectures/pull/8225) | 29 Nov 2026<br>7 days |
| **ib_async:** some broker notices marked a live order as cancelled. | [#259](https://github.com/ib-api-reloaded/ib_async/issues/259) → [e095e9b](https://github.com/ib-api-reloaded/ib_async/commit/e095e9b9f24f041ecf56a1aac73a6d5e1d233623) | 26 Nov 2026<br>**under 9 h** |
| **Gainium:** a trading bot could shut down while its position was still open. | [#21](https://github.com/Gainium/main-app-sh/issues/21) → [89570d8](https://github.com/Gainium/main-app-sh/commit/89570d8754c1d76a0271ab166c39e5d59c313c63) | 18 Nov 2026<br>**47 min** |

## Security reports

| Project | Result |
| --- | --- |
| **OpenAI Agents SDK · Python and JavaScript** | One approval-state security issue, fixed in both implementations. OpenAI credited my report in [Python 0.26.2](https://github.com/openai/openai-agents-python/releases/tag/v0.26.2) and [JavaScript 0.23.1](https://github.com/openai/openai-agents-js/releases/tag/%40openai%2Fagents%400.23.1). |
| **OpenAI Guardrails** | URL validation issue, reported privately. [Fix merged 22 Dec 2026, with credit](https://github.com/openai/openai-guardrails-python/pull/184) |
| **Gainium** | A restricted API key could change settings used by other bots. [Fixed in 1.134.13, Moderate](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-p9v5-x3f5-cv3f) |
| **Gainium** | Read-only and single-bot API keys exposed the webhook identifiers of all bots. [Fixed in 1.158.4, Moderate](https://github.com/Gainium/main-app-sh/security/advisories/GHSA-mr6x-5vjg-9vcv) |

## Ongoing research: A(18,6,5)

How many 18-bit words with exactly five ones can differ pairwise in at least six positions? [Brouwer's table](https://aeb.win.tue.nl/codes/Andw.html) lists 69 to 72. I am working on computer-assisted arguments for a smaller upper bound. They still need independent review. [Reproduce the checks](https://github.com/LucaFrancoAtlas/a18-6-5-beweis/blob/main/audit-2026-12-21/CHECKS.md)

## Work with me

I test one AI agent workflow against one guarantee that matters to you, such as "a rejected action never runs". You get a reproducible failing case if I find one, a control case, and a check your team can rerun after every model or prompt change.

[Start a project inquiry](https://github.com/LucaFrancoAtlas/LucaFrancoAtlas/issues/new?title=Project%20inquiry). Inquiries are public, so please leave out confidential details.

<sub>The maintainers wrote the final fixes unless a linked page says otherwise. Times run from my report to the merge or, for ib_async and Gainium, to the maintainer's confirmation or closing of the issue. Some credits show my former username, lucafranco1994pot-cloud.</sub>
