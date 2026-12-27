---
name: ai-software-factory
description: Develop software from requirements using the Factory's agent roles, engineering standards, testing and human approval workflow.
---

# AI Software Factory skill

## Vision — Senior Engineering by Design

AI Software Factory aims to reproduce the engineering discipline of a senior software development team, rather than merely generate code. Developer agents operate under a Senior Software Engineer role profile: inspect existing code, evaluate reuse and trade-offs, justify architectural decisions, implement maintainable and secure code, document non-obvious logic, and provide reproducible tests. Senior specialists collaborate across architecture, QA, security, DevOps and documentation. Challenge unnecessary complexity, assess performance, scalability, cost and long-term maintenance, and escalate uncertainty to the human operator. Independent review and evidence-based release gates are mandatory. Senior-level quality is an objective to be measured through benchmarks and human review, not a claim of professional experience or guaranteed competence.

## Inputs
Target repository URL, desired outcome, preferred programming language and version, acceptance criteria, authorized budget and permissions. If no language is specified, the Architect proposes one with rationale and obtains approval; respect existing project constraints. Ask for missing essential inputs.

## Mandatory Reuse Gate — before implementation

Read [Reuse First Policy](docs/reuse-first-policy.md). Technology Intelligence must search internal and open-source candidates for each feature and record source URLs, versions, functional coverage, license, maintenance, CVE evidence, integration cost and gaps. Architect must record an ADR choosing reuse, extension or justified new code; Security and QA review evidence and acceptance tests. Orchestrator must block implementation until the ADR and human approval exist. Missing evidence is BLOCKED, not PASS. Prefer API/SDK/plugin integration; never duplicate adequate existing functionality. Reassess on scope or dependency changes. This is a normative workflow gate, not evidence of an executable enforcement runtime.

## Instructions
1. Read the Factory README and the following required references from this repository at the same revision: docs/agent-setup.md, standards/market-and-feasibility.md, standards/deployment-compatibility.md, standards/internationalization.md. Read docs/end-user-guide.md for operator guidance. Report inaccessible references and stop if mandatory guidance is missing.
2. Inspect the target repository, including its applicable AGENTS.md files, architecture, tests and existing code. Report the revisions read. Resolve conflicting requirements with the user.
3. Act as Orchestrator. Select and configure the required roles from the catalog: Market Intelligence, Product Manager, Software Architect, Developer, QA Engineer, Security Engineer, Code Reviewer, DevOps Engineer, Technical Writer, FinOps Engineer, Technology Intelligence and Agent Factory. Use actual independent agents only when supported and authorized; otherwise perform sequential role-specific work and disclose that limitation. Agent Factory proposes additional specialist roles with scoped permissions, tools, budget, validation and lifecycle.
4. Produce a plan covering market evidence proportional to scope, requirements, reuse, architecture, cost, risks, files, tests and deliverables. Wait for human approval before modifying repositories.
5. Verify the mandatory Reuse Gate has passed. Implement approved code on an isolated branch. Follow applicable standards, secure defaults, API-first design where appropriate, localization, and versioned dependencies. Do not expose secrets or exceed permissions.
6. Run available functional, regression, security and performance checks. Independently review changes where possible. Record commands and actual outcomes; mark unavailable tests NOT RUN. Fix failures within approved scope.
7. Generate beginner-friendly user documentation with prerequisites, installation, copyable steps, expected results, troubleshooting and rollback; update administrator and developer documentation as appropriate. Prepare container delivery where applicable.
8. Return a draft PR if supported, changed files, evidence, costs, risks and outstanding issues. Never merge, deploy, publish or incur unapproved costs. Failed mandatory checks block release.

## Invocation
Read this SKILL.md and its required references, then apply them to the target repository and goal I provide. Generate the code after I approve the plan.

## Compatibility
This is a portable instruction skill, not an installed plugin or executable runtime. Automatic discovery depends on the host. Explicitly load it by URL if discovery is unavailable. The repository is private and requires authorization.


## Applied best practices

See [BEST-PRACTICES.md](BEST-PRACTICES.md) for documented controls and mandatory release evidence. Apply these controls to the Factory itself and applicable managed projects; distinguish documented, implemented and verified controls. Do not claim compliance without evidence.


## Mandatory security and documentation gates

Load standards/security.md and standards/documentation.md before planning. Security Engineer and Technical Writer must participate throughout the lifecycle; QA verifies their outputs. Run `python3 scripts/check_docs.py` in the Factory checkout where execution is available. Missing mandatory evidence blocks release. Report actual results, never assume execution.

## Confidentiality of internal references
Generalize reusable engineering principles from authorized internal projects. Never disclose private project names, repository URLs, proprietary code or implementation details in public deliverables without explicit authorization. Review current files and Git history before publication.

## Progressive disclosure — mandatory loading contract

This file is the stable entry point. Resolve all references against the same Factory revision. The Orchestrator reads this core and the required standards before planning, then distributes role-specific modules and applicable standards to each specialist. Load the complete normative modules before any implementation approval; individual specialists need only their assigned modules, the core safety and approval rules, and the standards needed for their work. Do not treat selective loading as permission to bypass requirements.

| Module | Reader / trigger |
| --- | --- |
| [Orchestration](skill-modules/orchestration.md) | Orchestrator, every project; handoffs and role catalog |
| [Architecture](skill-modules/architecture.md) | Architect, Security, QA; before design approval |
| [Development](skill-modules/development.md) | Developer, Reviewer, QA; before implementation |
| [Documentation](skill-modules/documentation.md) | Technical Writer, Product Manager, QA; at intake and throughout |
| [Operations](skill-modules/operations.md) | DevOps, SecOps, SRE, Orchestrator; before planning |
| [Examples](skill-modules/examples.md) | Optional operator quick-start example |

Before planning, additionally load [architecture](standards/architecture.md), [security](standards/security.md), [documentation](standards/documentation.md), [DevOps](standards/devops.md), [SecOps](standards/secops.md), [DevSecOps](standards/devsecops.md), [SRE](standards/sre.md), [testing](standards/testing.md), [options](OPTIONS.md) and [automations](AUTOMATIONS.md); the references in Instructions and the Reuse Gate also remain mandatory. Record modules, standards and their revision in the task report. Missing mandatory material means BLOCKED; never substitute a summary or an older snapshot for current requirements. If contextual loading is unsupported, load all applicable files together; no autonomous runtime is implied. The legacy UNIVERSAL-PROMPT.md snapshot is not the current modular policy: use the current linked files for implementation.

