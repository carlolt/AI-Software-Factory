# ADR-0001 — Modular skill and progressive disclosure

[Italiano](0001-modular-skill.it.md) | [Factory entry point](../../SKILL.md)

- Date: 2026-12-27
- Status: Proposed — draft [PR #4](https://github.com/carlolt/AI-Software-Factory/pull/4); not merged.
- Baseline: [3cc3a95](https://github.com/carlolt/AI-Software-Factory/commit/3cc3a95cca88a32a5a02e71ca6ec62faa1df5d01).
- Refactoring commit: [5fdb425](https://github.com/carlolt/AI-Software-Factory/commit/5fdb4258fca4b0c807e1b6428cd2c765046f569b).

## Context and decision

The original SKILL.md mixed orchestration, engineering requirements, delivery, documentation and examples. Every specialist received the entire entry point, even when only part was relevant. We retain SKILL.md as the stable entry point and move existing sections into role-specific Markdown modules. Existing standards and the documentation checker are reused; no dependencies, new runtime or provider-specific integration are introduced.

Alternatives considered: retain a monolithic prompt (simple but unnecessarily broad context); build a custom module loader (premature for the current manual workflow); use explicit Markdown references (chosen for portability and ease of auditing). This is a documentation architecture decision, not a claim that external assistants automatically enforce module loading.

## Module map

| Module | Reader / trigger |
| --- | --- |
| [Orchestration](../../skill-modules/orchestration.md) | Orchestrator; roles, handoffs, feedback |
| [Architecture](../../skill-modules/architecture.md) | Architect, Security, QA; before design approval |
| [Development](../../skill-modules/development.md) | Developer, Reviewer, QA; before implementation |
| [Documentation](../../skill-modules/documentation.md) | Technical Writer, Product Manager, QA; from intake |
| [Operations](../../skill-modules/operations.md) | DevOps, SecOps, SRE, Orchestrator; before planning |
| [Examples](../../skill-modules/examples.md) | Optional operator quick start |

## How to use

1. Load [SKILL.md](../../SKILL.md) and required standards at one revision. Capture the revision and the target repository separately.
2. The Orchestrator loads the required standards before planning, selects specialist roles, and loads all normative modules before implementation approval. Each specialist receives the core, its role-specific material and applicable standards.
3. Keep the Reuse Gate, human approval, security checks, independent review and release gates mandatory. Missing mandatory material means BLOCKED; do not rely on an older snapshot.
4. If the assistant cannot load selectively, provide the full applicable set together. The old [Universal Prompt](../../UNIVERSAL-PROMPT.md) is historical and must be regenerated before release; it is not a current offline substitute.

## Measured results and verification

| Metric | Baseline | Refactoring commit |
| --- | ---: | ---: |
| Entry-point whitespace-delimited words | 2,758 | 988 |
| Entry-point reduction | — | 64.2% |
| New dependencies | — | 0 |

The 64.2% reduction is a text-length measurement, not measured token savings, API cost or end-to-end context reduction. Full normative coverage still requires reading the relevant files.

The existing [documentation checker](../../scripts/check_docs.py) was extended to detect missing or empty modules and missing/broken entry-point links. Baseline and candidate checks passed in a local reconstructed checkout. Removing a module and replacing its required link with a nonexistent path were each rejected; restoring the files passed again. All nine refactoring files were read back from GitHub and matched the proposed contents. Original normative sections were checked for preservation, with relative links adjusted and the example target replaced by a generic placeholder.

Reproduce from a checkout of the proposed branch:

```bash
python3 scripts/check_docs.py
```

Expected successful output: `Required documentation and local links passed`. Negative cases should be performed only in a disposable copy.

## Release gate and rollback

- NOT RUN: actual token/cost/latency benchmarks, behavioral quality tests, independent review, CI evidence and multi-provider evaluation on ChatGPT/Codex, Gemini and IBM Bob.
- Before merge: reconcile PR #3 if it still changes overlapping files, regenerate and verify the offline prompt, perform cross-provider tests, and obtain human approval. Keep the current mandatory rules unchanged unless separately approved.
- While in draft, rollback is simply to leave main unchanged and close the draft after approval if desired. If merged later, prepare a reviewed revert of the merged change, including the module references, checker and offline-prompt warning; do not force-push or overwrite unrelated work. Re-run documentation and behavioral checks.

## Scope exclusions

No merge, deployment, release, .bobignore, real provider authentication or autonomous-agent runtime is included in this decision.
