# Luca Franco

Independent AI Reliability & Software Verification

Agent Reliability · Mutation Testing · Evaluation Correctness · Formal Reasoning

I investigate a fundamental question: How do we know that a system works — and that its tests would detect a failure if it did not?

My work focuses on reproducible counterexamples, state-machine correctness, independent verification, and failures that conventional tests may overlook.

## Selected upstream contributions

The following investigations contributed to changes merged by upstream project maintainers.

| Project | Contribution | Evidence |
|---|---|---|
| OpenAI Agents SDK | Demonstrated a gap in cancellation test coverage through mutation testing. | #6270 → Merged #6271 |
| OpenAI Agents SDK | Identified an ineffective graph assertion and demonstrated its limitations. | #6236 → Merged #6276 |
| OpenAI Agents SDK | Investigated an inconsistency in approval-state handling and evaluated regression coverage. | #6072 → Merged #6237 |
| OpenAI Agents SDK | Identified incomplete reporting of parallel input guardrail results. | #5567 → Merged #5634 |
| Google DeepMind — Formal Conjectures | Identified mathematical counterexamples subsequently formalized in Lean by a project contributor. | #8191 → Merged #8225 |

Additional upstream acknowledgment: OpenAI Agents SDK #6298 — RunState schema consistency.

My contributions consist of investigations, reproducible evidence, regression-test proposals, and verification. The linked upstream changes were implemented and merged by the respective project contributors.

## Research and engineering scope

| Area | Projects investigated |
|---|---|
| Agent reliability | OpenAI Agents SDK, Anthropic Claude Agent SDK, crewAI, LangGraph |
| AI evaluation | OpenAI frontier-evals, Epoch AI, Scale AI |
| Software correctness | CPython, TypeORM, SymPy |
| Financial software reliability | CCXT, Gainium, ib_async |
| Mathematical verification | Google DeepMind Formal Conjectures, computational number theory |

Investigations span state consistency, asynchronous execution, checkpoint recovery, numerical correctness, test adequacy, and formal specifications.

Not every investigation results in a confirmed defect or an upstream change.

## OBSCURON / ATLAS

An experimental, AI-assisted verification workflow developed around a simple principle:

Evidence before conclusions.

```text
Specification
      ↓
Problem reduction
      ↓
Independent verification
      ↓
Counterexample / negative control
      ↓
Reproduction against the original system
      ↓
Evidence
```

The objective is to transform complex verification problems into smaller, independently checkable cases without losing the properties that matter.

Core principles:

- Preserve the original specification.
- Distinguish confirmed results from unresolved hypotheses.
- Challenge successful tests with negative controls.
- Verify conclusions against the original implementation.
- Record negative results and limitations.

The workflow is under active development. Its comparative effectiveness remains a subject of controlled benchmarking.

## How I work

I combine AI-assisted implementation with explicit verification criteria, reproducible experiments, alternative reference models, and critical review.

Tools and environments: Python, TypeScript, pytest, deterministic test harnesses, mutation testing, and Lean 4.

My focus is not simply producing code, but establishing what the available evidence actually proves.

## Open to opportunities

Career changer seeking junior opportunities in:

- AI Reliability & Evaluation
- Software Quality & Verification
- Test Engineering
- AI-assisted Research Engineering

Open to part-time and remote opportunities.

---

Make failures reproducible. Make evidence independently checkable.
