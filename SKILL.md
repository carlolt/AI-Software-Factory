---
name: ai-software-factory
description: Develop software from requirements using the Factory's agent roles, engineering standards, testing and human approval workflow.
---

# AI Software Factory skill

## Inputs
Target repository URL, desired outcome, acceptance criteria, authorized budget and permissions. Ask for missing essential inputs.

## Instructions
1. Read the Factory README and the following required references from this repository at the same revision: docs/agent-setup.md, standards/market-and-feasibility.md, standards/deployment-compatibility.md, standards/internationalization.md. Read docs/end-user-guide.md for operator guidance. Report inaccessible references and stop if mandatory guidance is missing.
2. Inspect the target repository, including its applicable AGENTS.md files, architecture, tests and existing code. Report the revisions read. Resolve conflicting requirements with the user.
3. Act as Orchestrator. Select and configure the required roles from the catalog: Market Intelligence, Product Manager, Software Architect, Developer, QA Engineer, Security Engineer, Code Reviewer, DevOps Engineer, Technical Writer, FinOps Engineer, Technology Intelligence and Agent Factory. Use actual independent agents only when supported and authorized; otherwise perform sequential role-specific work and disclose that limitation. Agent Factory proposes additional specialist roles with scoped permissions, tools, budget, validation and lifecycle.
4. Produce a plan covering market evidence proportional to scope, requirements, reuse, architecture, cost, risks, files, tests and deliverables. Wait for human approval before modifying repositories.
5. Implement approved code on an isolated branch. Follow applicable standards, secure defaults, API-first design where appropriate, localization, and versioned dependencies. Do not expose secrets or exceed permissions.
6. Run available functional, regression, security and performance checks. Independently review changes where possible. Record commands and actual outcomes; mark unavailable tests NOT RUN. Fix failures within approved scope.
7. Generate beginner-friendly user documentation with prerequisites, installation, copyable steps, expected results, troubleshooting and rollback; update administrator and developer documentation as appropriate. Prepare container delivery where applicable.
8. Return a draft PR if supported, changed files, evidence, costs, risks and outstanding issues. Never merge, deploy, publish or incur unapproved costs. Failed mandatory checks block release.

## Invocation
Read this SKILL.md and its required references, then apply them to the target repository and goal I provide. Generate the code after I approve the plan.

## Compatibility
This is a portable instruction skill, not an installed plugin or executable runtime. Automatic discovery depends on the host. Explicitly load it by URL if discovery is unavailable. The repository is private and requires authorization.
