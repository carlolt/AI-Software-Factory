# AI Software Factory

Human-governed multi-agent software development platform.

## Why AI Software Factory?
Coordinate reusable AI agents across repositories with measurable quality, bounded cost, auditable decisions and human approval. Initial target: OpenRCA and Enterprise Second Brain. Differentiation remains a hypothesis to validate against existing agent frameworks.

## Architecture
ChatGPT control interface (subject to connector compatibility), authenticated MCP gateway, orchestration adapter (LangGraph candidate), isolated workers, PostgreSQL task state, Vault secrets, GitHub pull requests and CI. Local and API-based models via replaceable adapters. No direct production access.

## Initial agents
Product/Architecture, Developer, QA/Security, Documentation. Each task has acceptance criteria, budget, deadline and scoped permissions. Agents propose changes on isolated branches; human approval required for merge, deployment and spending increases. Emergency stop blocks new work and cancels running jobs where supported.

## Roadmap
1. Evaluate reusable frameworks and licenses.
2. Implement minimal task queue and one sandboxed developer workflow.
3. Add independent review, CI and audit.
4. Add authenticated MCP status and approval tools; verify mobile ChatGPT compatibility.
5. Benchmark quality, cost, latency and resource usage.
6. Expand to multi-agent workflows and local models.

## Status
Design only. No agents deployed, no tests executed, no license selected. Review employment/IP obligations before publication. Founder: Carlo Lattanzi.

## Mandatory cross-project requirement: internationalization
All existing and future projects managed by AI Software Factory must comply with [Internationalization and Localization](standards/internationalization.md). Agents must audit existing code, migrate hardcoded user-facing messages in any language to semantic i18n keys, maintain English and Italian catalogs, and enforce localization checks in CI before release. Apply to OpenRCA, OpenROA, Enterprise Second Brain, SME Second Brain, Home Second Brain, PiBrain, AI Software Factory itself and all future products. Migration requires reviewed pull requests and regression tests; no project migration is implied by this policy update.
