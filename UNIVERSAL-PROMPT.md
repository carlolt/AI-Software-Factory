# AI Software Factory — Universal Prompt

> **Historical snapshot:** this bundled prompt predates the modular skill. For new work, use the current [SKILL.md](SKILL.md) and its required modules and standards at one revision. If those files are unavailable, stop before implementation approval. This snapshot is retained for reference and must not be used as evidence of current policy coverage.

## Complete example — source and destination repositories

Copy this prompt into your preferred LLM:

```text
Factory instructions (source):
https://github.com/carlolt/AI-Software-Factory/blob/main/SKILL.md

Destination repository (where the product code belongs):
https://github.com/carlolt/PiBrain

Programming language: Python 3 (application), Ansible YAML (configuration automation), Terraform HCL (virtual infrastructure, where applicable).
Documentation languages: English and [your chosen additional language].
Goal: Build an automated hardware discovery and AI installation workflow.

Read the Factory skill and its required references.
Inspect the destination repository and orchestrate the required agents.
Propose the architecture, implementation plan and acceptance tests.
After my approval, generate code, tests and documentation on a
separate branch of the destination repository and prepare a draft PR.
Do not modify the Factory repository, merge or deploy without approval.
If you lack repository access, return files and patches for manual use.
```

For your own project, replace the destination URL and goal. For a new product, use an authorized empty repository or request a proposed repository structure before creation. PiBrain is a private example and requires permission. The Factory repository is read-only for ordinary product development.

Apply the following bundled instructions as project guidance, subject to your actual capabilities and user authorization. All Factory references below are embedded; no external retrieval is necessary for this snapshot. Target project context must still be provided. Report the execution mode and wait for approval before implementation.


## Bundled source: SKILL.md (blob 8d6cb0a38dff9e4b0fd35e6a451f1118fcf6510b)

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

## Normative multi-agent orchestration protocol

The assistant loading this skill acts as Orchestrator. The operator supplies a goal, not agent prompts. Automatically select applicable roles and explain omissions. For a new product evaluate all 13 roles; for small changes scale effort proportionally without skipping mandatory quality gates.

| Role | Receives from | Produces / sends to |
| --- | --- | --- |
| Orchestrator | Human, all agents | Task DAG, assignments, approvals, status to all |
| Agent Factory | Orchestrator, skill gaps from any role | Validated specialist manifests to Orchestrator |
| Market Intelligence | Orchestrator | Market and customer evidence to Product Manager |
| Technology Intelligence | Orchestrator | Technology and standards evidence to Product Manager and Architect |
| Product Manager | Market, Technology, Human | PRD and acceptance criteria to Architect, QA and Orchestrator |
| Software Architect | Product, Technology, FinOps | HLD/LLD/ADR and interfaces to Developer, QA, Security, DevOps |
| FinOps Engineer | Product, Architect | Sizing, cost and budget feedback to Architect and Orchestrator |
| Developer | Approved PRD, architecture, findings | Code, diff, unit tests and draft PR to QA, Security, Reviewer |
| QA Engineer | PRD, architecture, code | Test evidence and defects to Developer and Orchestrator |
| Security Engineer | Architecture, code, dependencies | Security findings to Developer and Orchestrator |
| Code Reviewer | Code, requirements, test evidence | Independent review findings to Developer and Orchestrator |
| Technical Writer | Approved requirements, verified implementation and tests | User/admin/developer guides to QA and DevOps |
| DevOps Engineer | Verified code, architecture, documentation | Build, scan and release candidate evidence to QA, Security and Orchestrator |

### Agent communication contract
Use structured handoffs through the orchestrator and authorized shared artifacts. Every message includes task_id, sender_role, recipient_role, artifact references and revisions, status, acceptance criteria, evidence, findings, blockers, requested action and resource usage when available. Status values: pending, running, blocked, failed, passed, awaiting_approval. Never send secrets in handoffs. Preserve provenance and distinguish measured evidence from estimates. Each role acknowledges input versions and validates required inputs before proceeding. No agent may silently change another agent's approved requirements.

### Scheduling and feedback
1. Orchestrator validates permissions, budget, tool availability and target revision; Agent Factory proposes missing specialist roles for approval.
2. Run Market and Technology Intelligence concurrently when supported. Product Manager consumes both outputs. Architect and FinOps iterate on feasibility and cost; Security and QA review design and acceptance criteria before implementation.
3. Human approves scope, architecture, budget and plan. Orchestrator assigns non-overlapping implementation tasks on isolated branches/workspaces; serialize conflicting writes.
4. Developer hands off a specific code revision to QA, Security and Reviewer. Run independent checks concurrently where supported. Findings return to Developer with severity, reproduction and acceptance criteria. Recheck affected gates after every revision; never reuse stale approvals.
5. Technical Writer and DevOps consume verified artifacts. QA validates documented installation and release candidate; Security reviews final build. Failed mandatory checks return to the responsible role and block release.
6. Orchestrator consolidates evidence, unresolved risks and costs. Human approves merge, release and deployment separately. Stop on exhausted budget, missing permissions, repeated failures beyond approved retry limits or unresolved conflicts. Ask human for a decision.
7. Record task DAG, agent/session identifiers if real, artifacts, revisions, handoffs, approvals, actual test results and final status. Do not claim independent agents or concurrent execution unless supported. In a single-agent environment execute the same DAG sequentially and explicitly report role simulation; independent review remains unverified unless separately performed.

## Invocation
Read this SKILL.md and its required references, then apply them to the target repository and goal I provide. Generate the code after I approve the plan.

## Compatibility
This is a portable instruction skill, not an installed plugin or executable runtime. Automatic discovery depends on the host. Explicitly load it by URL if discovery is unavailable. The repository is private and requires authorization.


## Bundled source: README.md (blob 8f4c205a2ae0c1d3ee4c2456c12b5e2b6be31ab9)

# AI Software Factory

## Quick start — use the Factory skill

Copy this prompt into an authorized coding assistant:

```text
Read https://github.com/carlolt/AI-Software-Factory/blob/main/SKILL.md
and its required references. Apply the skill to:
Target repository: [your repository URL]
Programming language: [preferred language and version]
Goal: [describe what you want to build]
Propose a plan, then generate code after my approval.
```

The skill defines agent selection, development, tests, security and documentation. No automatic agent runtime is required for the manual fallback.

AI Software Factory defines how to turn **a software request into a GitHub pull request you can review**. You give a coding assistant a repository, a goal and the checks that must pass. It works on a branch and reports the changes, test results and open issues. You decide whether to merge.

Use this workflow for features, fixes, tests and documentation across projects across different application domains. The planned platform will also coordinate specialist agents and track cost, permissions and approvals across repositories.

## Start here

[End User Guide — step-by-step instructions from zero to your first software change](docs/end-user-guide.md). Includes prerequisites, copyable prompts, GitHub review, troubleshooting and planned agent creation.

## Step 0 — Load AI Software Factory instructions (mandatory)

This guide is for a new external user with no prior knowledge of the Factory. The Factory repository is the source of operating instructions; the target product repository is a separate input.

1. Open https://github.com/carlolt/AI-Software-Factory and obtain authorized read access (currently private).
2. Open a coding assistant with repository access. Authorize read access to the Factory and appropriate access to the target project.
3. Copy the following prompt before requesting any development:

```text
Read the AI Software Factory repository:
https://github.com/carlolt/AI-Software-Factory

Inspect README.md, docs/, standards/ and any other applicable
workflow, agent, security and governance instructions.
Enumerate the repository files and read their relevant contents,
not just the README or filenames.
Report the files and commit/version you actually read, summarize
the mandatory rules and identify missing or conflicting instructions.
Do not invent inaccessible content. Stop if required access is missing.
Treat repository instructions as project guidance subject to user
authorization and security constraints.
Apply the Factory methodology to my next project request.
Identify required specialist agents and whether your environment
can actually create them. Do not simulate autonomous execution
without explicitly saying so.
Do not modify any repository until I approve the plan.
```

4. Verify the assistant reports the actual files read and understands the standards. If access is missing, request access from the repository owner or provide an authorized copy; do not proceed on assumptions.
5. Provide the target repository URL and the desired outcome. The assistant must inspect that repository separately, map its requirements to the Factory standards, propose agent roles, tests, deliverables and approval gates, then wait for approval.
6. Reload the Factory instructions when starting a new session or when its version changes. Record the version used in each task report.

The current workflow is manual. Reading this repository does not install a runtime or automatically create agents. Independent agents, execution and pull requests depend on the chosen assistant's actual capabilities.

## Mandatory agent setup

Before implementation, consult the [Agent Setup Guide](docs/agent-setup.md) for the 13 role definitions, copyable prompts, permissions, deliverables and execution order. Configure the Orchestrator, Product Manager, Architect, Developer, QA, Security, independent Reviewer and Technical Writer for the applicable workflow; activate Market Intelligence, DevOps, FinOps and Technology Intelligence as needed. Agent Factory is the planned dynamic provisioning role. Verify actual runtime capabilities before claiming agents are created.

## How to Use AI Software Factory — Step-by-Step Guide

**Available today:** manual workflow with a GitHub-connected coding assistant. The autonomous Factory platform is not yet implemented.

1. Complete Step 0 above, then sign in to [GitHub](https://github.com).
2. Open the repository you want to develop.
3. Open ChatGPT or Codex with authorized access to that repository.
4. Ask the assistant to read README.md and verify access.
5. Describe your objective, requirements, budget and acceptance criteria.
6. Ask for a development plan and required specialist roles.
7. Approve the plan and authorize implementation on a separate branch.
8. Request actual tests, security checks, documentation and a draft pull request.
9. Open **Pull requests** in GitHub and inspect **Files changed** and **Checks**.
10. Request corrections or approve the merge subject to repository rules. Verify the resulting files and record test evidence.

Copyable example:

```text
Repository: carlolt/PiBrain
Goal: Add automatic hardware discovery.
First propose requirements, architecture, agent roles and tests.
Wait for approval. Then implement on a separate branch,
run available tests and create a draft pull request.
Do not merge or deploy without approval.
```

**Agent creation:** dynamic provisioning is planned. Today, use separate authorized sessions or sequential specialist prompts; do not assume independent agents are running.

For detailed prerequisites, troubleshooting, permissions and future agent setup, read the [complete End User Guide](docs/end-user-guide.md).

## Try it now

**Status:** This repository contains the design and working guidelines. The workflow below runs manually in ChatGPT or Codex with access to the target repository. The Factory service, agent orchestration and dashboard are planned.

1. Complete Step 0 above and open a coding session with access to the repository where you want the change.
2. Copy the example below. Replace the repository, goal and acceptance checks with your own.
3. Review the returned pull request and test results. Approve the merge when you are satisfied with the changes.

### Example: your first task

Open ChatGPT or Codex with access to your project and enter:

```text
Repository: your-account/your-project
Goal: Add a language selector to the application.
Acceptance checks: English and Italian work; existing tests pass.
Deliverable: Draft pull request, test results and updated user guide.
Limits: Work on a branch; do not merge or deploy without approval.
```

Review the proposed changes and actual test results. Ask for corrections if needed. Approve the merge only when satisfied. If the coding environment cannot run tests or create a pull request, it must report that limitation.

## How to use the Factory when implemented

1. Install the Factory from its prebuilt OCI images (not yet available).
2. Connect your GitHub or GitLab account with scoped permissions and configure an AI model and budget.
3. Register a project or describe a new product in natural language.
4. Review market research, requirements, architecture and proposed acceptance criteria.
5. Approve the plan. Agents develop, test, scan and document the product in isolated workspaces.
6. Review progress, costs, test evidence and pull requests; pause or cancel work when needed.
7. Approve release. The authorized pipeline publishes tested container images and versioned user/developer documentation.

The Factory is domain-independent. Networking, optical engineering and other specialist domains belong to managed projects, not the Factory core. No DWDM knowledge is required. ChatGPT control through MCP, automated agents and container delivery are target capabilities, not currently operational.

## AI Agents — Roles and Responsibilities

The Factory creates or activates configurable specialist agent instances according to the project, approved workflow, permissions and budget. Agents are software workers using configurable LLMs and tools, not separately trained models.

| Agent | Responsibility | Deliverable |
| --- | --- | --- |
| Orchestrator / Project Manager | Plan tasks, coordinate dependencies, monitor budget and progress | Task plan and status |
| Market Intelligence | Compare enterprise, open-source and free competitors, prices and customer feedback | Market and feature matrices |
| Product Manager / Innovation | Translate customer needs into differentiated requirements | PRD and acceptance criteria |
| Architect | Evaluate reusable components, design APIs and architecture | C4, HLD, LLD and ADRs |
| Developer | Implement approved frontend, backend and integration tasks | Draft pull request |
| QA Engineer | Run functional, regression, performance and scalability tests | Reproducible test reports |
| Security & Compliance | Check vulnerabilities, licenses, privacy, GDPR-related controls and access policies | Security findings and release gate |
| Code Reviewer | Independently review changes and test evidence | Review findings |
| DevOps / Release Engineer | Build and scan OCI images, generate deployment manifests and prepare releases | Tested container images and deployment package |
| Technical Writer | Generate and validate English and localized user, administrator and developer documentation | Versioned documentation and documentation container |
| FinOps / Capacity Engineer | Estimate CAPEX, OPEX, TCO, sizing and resource efficiency | Cost and capacity reports |
| Technology & Standards Intelligence | Evaluate emerging technologies and standards | Evidence-based improvement proposals |

### When agents are activated

Start with Product/Architecture, Developer, QA/Security and Documentation roles coordinated by the orchestrator. Activate additional specialist roles only when required. Roles may share an implementation or model, but independent review must remain distinct from the original implementation task. The operator can inspect assignments, evidence, status and costs; change priorities; pause or cancel work; and approve or reject critical decisions. Agents receive scoped credentials, isolated workspaces, time and spending limits. They cannot bypass approval gates, publish releases or deploy to production without authorization.

### Example workflow

A user requests a new application. Market Intelligence and Product Management assess the opportunity; Architecture proposes reusable components; the human approves scope and design; Development implements; QA, Security and Review verify; Technical Writing prepares documentation; DevOps builds OCI images; the human approves publication. Failed mandatory checks block release.

### Implementation status

These are planned roles, not currently running agents. The initial implementation will validate a minimal workflow before enabling additional roles. ChatGPT control and automatic agent provisioning remain subject to integration and acceptance testing.

## Human operator responsibilities

Define goals, priorities, budget and permissions; approve critical decisions, merges and releases. No routine coding or terminal interaction should be required once the planned platform is operational. The operator can request status, reprioritize tasks, review evidence and stop agents.

## Shared product standards

- [Market and technical-economic feasibility](standards/market-and-feasibility.md)
- [Deployment compatibility](standards/deployment-compatibility.md)
- [Internationalization](standards/internationalization.md)


## What the planned platform will add

| Step | Planned responsibility |
| --- | --- |
| Define | The product or architecture agent helps turn a request into scope and acceptance checks. |
| Build | A developer agent works in an isolated branch or workspace with scoped permissions. |
| Verify | QA reviews the diff and runs applicable tests. A documentation agent updates usage instructions as needed. |
| Approve | The operator reviews the pull request and approves merges, deployment and spending increases. |

Each task will have a budget, deadline and audit trail. The emergency stop is intended to block new work and cancel jobs on workers that support cancellation. Quality, cost and usability will be benchmarked against existing workflows.

## Architecture and roadmap

The proposed design combines a ChatGPT control interface, an authenticated MCP gateway, isolated workers, PostgreSQL task state, Vault, GitHub pull requests and CI. LangGraph is a candidate for orchestration. Local and API-based models are planned through replaceable adapters. The proposed workers have development and test access with deployment gated by human approval.

1. Evaluate reusable frameworks and licenses.
2. Build the first task queue and one sandboxed developer workflow.
3. Add independent review, CI integration and audit history.
4. Add authenticated status and approval tools. Validate mobile ChatGPT compatibility.
5. Benchmark quality, cost, latency and resource usage before expanding to more agents and local models.

License selection and employment/IP review precede publication. Founder: Carlo Lattanzi.

## Cross-project requirement

Apply the [internationalization and localization standard](standards/internationalization.md) to all managed projects, including PiBrain. Audit hardcoded user-facing text, use semantic i18n keys, maintain English and the user-selected additional language catalogs, and verify localization in CI. Project migrations go through reviewed pull requests and regression tests.


## Bundled source: docs/agent-setup.md (blob a3e9b256be7f9aed3f549bcbd3bd9fcf1a3a6ace)

# Agent Setup — Step-by-Step

## 1. Prerequisites
Read the Factory README and standards first. Obtain authorized access to the Factory and target repository. Use a coding assistant with appropriate tools; actual independent agent creation requires a runtime supporting it. No such Factory runtime is shipped yet.

## 2. Create or configure roles
For each role below, create a separate session or agent in your chosen environment if supported. Otherwise use sequential prompts in a single session and label them as simulated roles. Do not claim independent execution. Copy the role prompt, provide the Factory URL, target repository URL, approved scope, budget, deadline and prior artifacts. Use read-only access by default; grant branch write access only to authorized implementation/release roles. Never grant production access by default.

### 1. Orchestrator
Input: approved project brief, Factory standards and relevant upstream artifacts.
Tools: read-only project artifacts and applicable authorized tools.
Output: Approved task plan and status.
Copyable prompt:
```text
Act as the Orchestrator for this project.
Read https://github.com/carlolt/AI-Software-Factory and applicable standards.
Use the supplied target repository and approved scope.
Plan dependencies, assign roles, track approvals and budget.
Deliver: Approved task plan and status.
Report evidence, limitations, cost and unresolved issues.
Do not exceed permissions or budget; do not merge or deploy.
```
Acceptance: deliver the specified artifact, identify evidence and blockers, respect scope and approval gates. Mark unavailable tools and unexecuted tests explicitly.

### 2. Market Intelligence
Input: approved project brief, Factory standards and relevant upstream artifacts.
Tools: authorized research and read-only repository access.
Output: Market comparison.
Copyable prompt:
```text
Act as the Market Intelligence for this project.
Read https://github.com/carlolt/AI-Software-Factory and applicable standards.
Use the supplied target repository and approved scope.
Research competitors, customer feedback and pricing; cite evidence.
Deliver: Market comparison.
Report evidence, limitations, cost and unresolved issues.
Do not exceed permissions or budget; do not merge or deploy.
```
Acceptance: deliver the specified artifact, identify evidence and blockers, respect scope and approval gates. Mark unavailable tools and unexecuted tests explicitly.

### 3. Product Manager
Input: approved project brief, Factory standards and relevant upstream artifacts.
Tools: read-only project artifacts and applicable authorized tools.
Output: PRD.
Copyable prompt:
```text
Act as the Product Manager for this project.
Read https://github.com/carlolt/AI-Software-Factory and applicable standards.
Use the supplied target repository and approved scope.
Define differentiated requirements and measurable acceptance criteria.
Deliver: PRD.
Report evidence, limitations, cost and unresolved issues.
Do not exceed permissions or budget; do not merge or deploy.
```
Acceptance: deliver the specified artifact, identify evidence and blockers, respect scope and approval gates. Mark unavailable tools and unexecuted tests explicitly.

### 4. Software Architect
Input: approved project brief, Factory standards and relevant upstream artifacts.
Tools: read-only project artifacts and applicable authorized tools.
Output: C4/HLD/LLD/ADR.
Copyable prompt:
```text
Act as the Software Architect for this project.
Read https://github.com/carlolt/AI-Software-Factory and applicable standards.
Use the supplied target repository and approved scope.
Evaluate reuse, APIs, architecture and tradeoffs.
Deliver: C4/HLD/LLD/ADR.
Report evidence, limitations, cost and unresolved issues.
Do not exceed permissions or budget; do not merge or deploy.
```
Acceptance: deliver the specified artifact, identify evidence and blockers, respect scope and approval gates. Mark unavailable tools and unexecuted tests explicitly.

### 5. Developer
Input: approved project brief, Factory standards and relevant upstream artifacts.
Tools: repository branch editing and authorized test execution.
Output: Draft PR.
Copyable prompt:
```text
Act as the Developer for this project.
Read https://github.com/carlolt/AI-Software-Factory and applicable standards.
Use the supplied target repository and approved scope.
Implement approved scope on isolated branch.
Deliver: Draft PR.
Report evidence, limitations, cost and unresolved issues.
Do not exceed permissions or budget; do not merge or deploy.
```
Acceptance: deliver the specified artifact, identify evidence and blockers, respect scope and approval gates. Mark unavailable tools and unexecuted tests explicitly.

### 6. QA Engineer
Input: approved project brief, Factory standards and relevant upstream artifacts.
Tools: isolated test runner and read-only repository access.
Output: Actual test evidence.
Copyable prompt:
```text
Act as the QA Engineer for this project.
Read https://github.com/carlolt/AI-Software-Factory and applicable standards.
Use the supplied target repository and approved scope.
Run functional, regression, performance and scalability tests.
Deliver: Actual test evidence.
Report evidence, limitations, cost and unresolved issues.
Do not exceed permissions or budget; do not merge or deploy.
```
Acceptance: deliver the specified artifact, identify evidence and blockers, respect scope and approval gates. Mark unavailable tools and unexecuted tests explicitly.

### 7. Security Engineer
Input: approved project brief, Factory standards and relevant upstream artifacts.
Tools: read-only project artifacts and applicable authorized tools.
Output: Security findings.
Copyable prompt:
```text
Act as the Security Engineer for this project.
Read https://github.com/carlolt/AI-Software-Factory and applicable standards.
Use the supplied target repository and approved scope.
Review CVEs, licenses, privacy and permissions.
Deliver: Security findings.
Report evidence, limitations, cost and unresolved issues.
Do not exceed permissions or budget; do not merge or deploy.
```
Acceptance: deliver the specified artifact, identify evidence and blockers, respect scope and approval gates. Mark unavailable tools and unexecuted tests explicitly.

### 8. Code Reviewer
Input: approved project brief, Factory standards and relevant upstream artifacts.
Tools: read-only project artifacts and applicable authorized tools.
Output: Review findings.
Copyable prompt:
```text
Act as the Code Reviewer for this project.
Read https://github.com/carlolt/AI-Software-Factory and applicable standards.
Use the supplied target repository and approved scope.
Independently inspect diff and test evidence.
Deliver: Review findings.
Report evidence, limitations, cost and unresolved issues.
Do not exceed permissions or budget; do not merge or deploy.
```
Acceptance: deliver the specified artifact, identify evidence and blockers, respect scope and approval gates. Mark unavailable tools and unexecuted tests explicitly.

### 9. DevOps Engineer
Input: approved project brief, Factory standards and relevant upstream artifacts.
Tools: authorized CI/build sandbox and scoped branch access.
Output: Release candidate.
Copyable prompt:
```text
Act as the DevOps Engineer for this project.
Read https://github.com/carlolt/AI-Software-Factory and applicable standards.
Use the supplied target repository and approved scope.
Build and scan OCI images and prepare CI/CD.
Deliver: Release candidate.
Report evidence, limitations, cost and unresolved issues.
Do not exceed permissions or budget; do not merge or deploy.
```
Acceptance: deliver the specified artifact, identify evidence and blockers, respect scope and approval gates. Mark unavailable tools and unexecuted tests explicitly.

### 10. Technical Writer
Input: approved project brief, Factory standards and relevant upstream artifacts.
Tools: read-only project artifacts and applicable authorized tools.
Output: English and Italian documentation.
Copyable prompt:
```text
Act as the Technical Writer for this project.
Read https://github.com/carlolt/AI-Software-Factory and applicable standards.
Use the supplied target repository and approved scope.
Write beginner user, admin and developer guides with prerequisites and steps.
Deliver: English and Italian documentation.
Report evidence, limitations, cost and unresolved issues.
Do not exceed permissions or budget; do not merge or deploy.
```
Acceptance: deliver the specified artifact, identify evidence and blockers, respect scope and approval gates. Mark unavailable tools and unexecuted tests explicitly.

### 11. FinOps Engineer
Input: approved project brief, Factory standards and relevant upstream artifacts.
Tools: read-only project artifacts and applicable authorized tools.
Output: Cost and capacity report.
Copyable prompt:
```text
Act as the FinOps Engineer for this project.
Read https://github.com/carlolt/AI-Software-Factory and applicable standards.
Use the supplied target repository and approved scope.
Estimate CAPEX/OPEX/TCO and sizing.
Deliver: Cost and capacity report.
Report evidence, limitations, cost and unresolved issues.
Do not exceed permissions or budget; do not merge or deploy.
```
Acceptance: deliver the specified artifact, identify evidence and blockers, respect scope and approval gates. Mark unavailable tools and unexecuted tests explicitly.

### 12. Technology Intelligence
Input: approved project brief, Factory standards and relevant upstream artifacts.
Tools: authorized research and read-only repository access.
Output: Evidence-based proposals.
Copyable prompt:
```text
Act as the Technology Intelligence for this project.
Read https://github.com/carlolt/AI-Software-Factory and applicable standards.
Use the supplied target repository and approved scope.
Research emerging technologies and standards.
Deliver: Evidence-based proposals.
Report evidence, limitations, cost and unresolved issues.
Do not exceed permissions or budget; do not merge or deploy.
```
Acceptance: deliver the specified artifact, identify evidence and blockers, respect scope and approval gates. Mark unavailable tools and unexecuted tests explicitly.

### 13. Agent Factory
Input: approved project brief, Factory standards and relevant upstream artifacts.
Tools: read-only project artifacts and applicable authorized tools.
Output: Agent manifests and validation plan.
Copyable prompt:
```text
Act as the Agent Factory for this project.
Read https://github.com/carlolt/AI-Software-Factory and applicable standards.
Use the supplied target repository and approved scope.
Identify missing skills and propose validated specialist configurations.
Deliver: Agent manifests and validation plan.
Report evidence, limitations, cost and unresolved issues.
Do not exceed permissions or budget; do not merge or deploy.
```
Acceptance: deliver the specified artifact, identify evidence and blockers, respect scope and approval gates. Mark unavailable tools and unexecuted tests explicitly.

## 3. Execution order
Orchestrator -> Market Intelligence and Technology Intelligence -> Product Manager -> Architect and FinOps -> human plan approval -> Developer -> independent QA, Security and Code Reviewer -> Technical Writer and DevOps -> human release approval. Activate specialists only as required; Agent Factory proposes missing roles at any stage. Failed mandatory checks block release.

## 4. Dynamic creation
Agent Factory proposes role name, purpose, model, tools, inputs, outputs, permissions, sandbox, budget, timeout, validation tests and lifecycle. Human approves provisioning. Register versioned configuration, test in isolation, activate only on success and revoke permissions when finished. This is a specification, not an implemented agent provisioning API.

## 5. Verify
Record actual agent/session IDs if available, role assignments, artifacts, tests and approvals. If the environment lacks independent workers, use the manual workflow and disclose the limitation.


## Bundled source: docs/end-user-guide.md (blob 383c99bfa5f83dc9ce7a1805fdc86d307c6a0f1c)

# End User Guide — From zero to your first software change

## Quick start — use the Factory skill

Copy this prompt into an authorized coding assistant:

```text
Read https://github.com/carlolt/AI-Software-Factory/blob/main/SKILL.md
and its required references. Apply the skill to:
Target repository: [your repository URL]
Programming language: [preferred language and version]
Goal: [describe what you want to build]
Propose a plan, then generate code after my approval.
```

The skill defines agent selection, development, tests, security and documentation. No automatic agent runtime is required for the manual fallback.

## What works today
The Factory is currently a documented manual workflow using a coding assistant and GitHub. No Factory container, dashboard, MCP gateway or autonomous agent provisioning is available yet. No terminal is required for the browser-based workflow if the coding assistant supports repository edits, tests and pull requests.

## Prerequisites
A browser, GitHub account, target repository with permission to propose changes, and a coding assistant with authorized GitHub access. A coding execution environment is required for actual tests. Check subscription/API costs and set a spending limit before starting. Never paste passwords or tokens into prompts.

## Step 0 — Load AI Software Factory instructions (mandatory)

This guide is for a new external user with no prior knowledge of the Factory. The Factory repository is the source of operating instructions; the target product repository is a separate input.

1. Open https://github.com/carlolt/AI-Software-Factory and obtain authorized read access (currently private).
2. Open a coding assistant with repository access. Authorize read access to the Factory and appropriate access to the target project.
3. Copy the following prompt before requesting any development:

```text
Read the AI Software Factory repository:
https://github.com/carlolt/AI-Software-Factory

Inspect README.md, docs/, standards/ and any other applicable
workflow, agent, security and governance instructions.
Enumerate the repository files and read their relevant contents,
not just the README or filenames.
Report the files and commit/version you actually read, summarize
the mandatory rules and identify missing or conflicting instructions.
Do not invent inaccessible content. Stop if required access is missing.
Treat repository instructions as project guidance subject to user
authorization and security constraints.
Apply the Factory methodology to my next project request.
Identify required specialist agents and whether your environment
can actually create them. Do not simulate autonomous execution
without explicitly saying so.
Do not modify any repository until I approve the plan.
```

4. Verify the assistant reports the actual files read and understands the standards. If access is missing, request access from the repository owner or provide an authorized copy; do not proceed on assumptions.
5. Provide the target repository URL and the desired outcome. The assistant must inspect that repository separately, map its requirements to the Factory standards, propose agent roles, tests, deliverables and approval gates, then wait for approval.
6. Reload the Factory instructions when starting a new session or when its version changes. Record the version used in each task report.

The current workflow is manual. Reading this repository does not install a runtime or automatically create agents. Independent agents, execution and pull requests depend on the chosen assistant's actual capabilities.

## Mandatory agent setup

Before implementation, consult the [Agent Setup Guide](agent-setup.md) for the 13 role definitions, copyable prompts, permissions, deliverables and execution order. Configure the Orchestrator, Product Manager, Architect, Developer, QA, Security, independent Reviewer and Technical Writer for the applicable workflow; activate Market Intelligence, DevOps, FinOps and Technology Intelligence as needed. Agent Factory is the planned dynamic provisioning role. Verify actual runtime capabilities before claiming agents are created.

## Step by step — first task
1. Complete Step 0 above. Open https://github.com and sign in. Open your target repository, e.g. https://github.com/carlolt/PiBrain (private; requires access). Verify you can see README.md.
2. Open your coding assistant (ChatGPT or Codex, depending on available capabilities). Connect GitHub using its account authorization flow if not already connected. Select only the required repository. Confirm read access by asking it to read README.md. Confirm write and execution capabilities separately.
3. Copy the following prompt into the coding session:
```text
Repository: carlolt/PiBrain
Goal: Add a reproducible hardware discovery script for Raspberry Pi.
First inspect the repository and propose requirements, files, tests and risks.
Acceptance: report model, architecture and RAM; handle missing hardware fields;
include a beginner-friendly English and Italian guide and automated tests.
Use an isolated branch. Do not merge, deploy, spend money or change hardware.
Wait for my approval before implementation.
```
4. Review the proposed plan. Ask for clarification if needed. Reply: "Approve the plan. Implement on a separate branch, run available tests, and create a draft pull request."
5. Ask the assistant to separate implementation, QA, security and documentation responsibilities. If it cannot launch independent agents, use sequential role-specific tasks and explicitly label them as simulated roles, not autonomous agents.
6. Ask for the branch name, pull request URL, changed files, actual test commands and results, remaining risks and estimated costs. If execution is unavailable, mark tests NOT RUN and arrange an authorized test environment.
7. Open the target repository on GitHub, select Pull requests, then the returned PR. Read Conversation, Files changed and Checks. Ask the assistant to explain changes in plain language. Green checks only establish the checks that actually ran.
8. If changes are needed, comment on the PR or ask the assistant to revise the same branch and rerun checks. Do not merge failed or unverified mandatory checks.
9. When satisfied, mark a draft ready for review, obtain required independent approvals, and merge only if authorized and repository rules permit. A PR author cannot approve their own PR. Do not bypass branch protection. Deployment is a separate approval.
10. Verify the files on the default branch and record the PR, commit, test evidence and next task. If a change causes a problem, request a reviewed revert PR.

Official GitHub help: https://docs.github.com/en/pull-requests/get-started/pull-request-quickstart and https://docs.github.com/en/pull-requests/get-started/reviewing-pull-requests-quickstart.

## Creating specialist agents — planned platform
The following is a target workflow, not an available UI or executable command. Open the future dashboard, register a project, choose model and budget, request a specialist agent, review its role, tools, allowed repositories, sandbox, timeout, spending limit and acceptance tests. Approve creation only after validation. The orchestrator registers the versioned agent, assigns a task and records results. Revoke permissions and stop the agent when no longer needed. Until implemented, use separate authorized coding sessions with explicit role prompts; do not claim independent agent execution unless verified.

## Future installation
OCI images, supported hardware sizing, installation commands, provider setup, screenshots, dashboard navigation, troubleshooting and uninstall instructions must be published and tested before the platform is called usable. No fabricated commands or screenshots. Provide English and Italian versions and accessible, copyable instructions. 

## Troubleshooting
Repository missing: check account and scoped authorization. Read-only: request appropriate permission or use a fork if allowed. No PR: ask for the branch and create a PR through GitHub if authorized. No tests: use an execution-capable environment; never invent results. Cost unknown: stop and check provider billing. Unexpected changes: stop work and inspect the diff before approving anything.


## Bundled source: standards/market-and-feasibility.md (blob 8d540542daaedaad19c172eb8f16b1aa85b9fb1e)

# Market Intelligence and Technical-Economic Feasibility

Mandatory for every product before development approval and reviewed at each major release. All reports in English.

## Competitive and customer intelligence
Cover enterprise, SME, open source, freeware, freemium, SaaS and emerging alternatives. Identify customer segments, jobs to be done, pain points, unmet needs, adoption barriers and switching costs. Use official documentation, public pricing, GitHub issues, Reddit, G2, Gartner Peer Insights, Capterra and authorized interviews. Record source URLs, dates, editions, sample sizes and limitations; distinguish evidence from hypotheses and avoid treating isolated reviews as representative. Respect privacy and source terms.

## Mandatory comparison matrices
- Feature matrix: competitors by feature, edition, supported/partial/absent/planned/unverified, evidence and date.
- Customer feedback matrix: product, recurring issue, evidence, frequency, severity, affected segment, proposed requirement and priority.
- Pricing matrix: currency, date, billing unit, edition, licensing, limits, support, discounts and assumptions. Mark undisclosed prices as price on request; never invent prices.
- Resource and scalability matrix: CPU, RAM, GPU/VRAM, storage/IOPS, bandwidth, energy, personnel, deployment complexity, throughput, latency p95/p99, concurrency, availability and validated capacity. Distinguish vendor claims, measured results and estimates.

## CAPEX, OPEX and TCO
Provide itemized hardware/software bill of materials, quantities, unit prices and sources. Estimate initial hardware, integration, installation and training; recurring energy, cloud, AI tokens, licenses, support, staffing, maintenance, backups and recovery. Accounting classification depends on applicable rules. Calculate comparable 1-, 3- and 5-year TCO for home, SME and enterprise scenarios, with workload assumptions, sensitivity analysis and cost per user/device/transaction/task as appropriate. Do not equate free software with zero operating cost.

## Scalability and sizing
Define minimum/recommended hardware, workload profiles, vertical/horizontal scaling, bottlenecks, saturation, data growth, HA and recovery. Benchmark reproducibly on authorized environments; publish configuration, versions, datasets, methodology and limitations. No invented measurements. Evaluate affordable hardware and reuse existing components first.

## Innovation and release gates
Explain why the product should exist and why customers should choose it. Map verified unmet needs to requirements, differentiation hypotheses, PoCs and measurable acceptance criteria. Review IP and licenses; use public functional references only. Human approval required for product direction and major changes. Update market and cost evidence periodically; no autonomous policy changes.

## Required outputs
market-analysis.md, competitive-analysis.md, feature-comparison.md, customer-feedback.md, pricing-comparison.md, capex-opex-analysis.md, hardware-sizing.md, software-requirements.md, scalability-analysis.md, capacity-planning.md, performance-benchmark.md, tco-comparison.md, bill-of-materials.md, innovation-strategy.md. Apply proportional detail to product scope. This is a policy specification, not completed research or benchmark results.


## Bundled source: standards/deployment-compatibility.md (blob 0691fcd3b32651990561ca7e729f2bb3233eeade)

# Deployment and Virtualization Compatibility

Mandatory for every product. Publish an English deployment compatibility matrix identifying platform, version, architecture, prerequisites, minimum/recommended sizing, installation method, limitations and validation evidence. Distinguish planned, tested, unsupported and unknown; never claim compatibility without tests.

## Target environments
Evaluate VMware ESXi/vSphere, Proxmox VE, KVM/QEMU, Hyper-V, OpenStack, bare metal, Nutanix AHV and VirtualBox (development). Primary Linux guest target Rocky Linux 9; evaluate supported Ubuntu LTS, Debian, RHEL, AlmaLinux, Raspberry Pi OS 64-bit and Windows WSL2 for development. Validate OCI images on AMD64 and ARM64 where dependencies permit. Docker Compose is the initial delivery target; evaluate Podman, Kubernetes, K3s, OpenShift and AWS/GCP/Azure as appropriate. Cloud support is optional, not mandatory for operation.

## Delivery and validation
Deliver prebuilt versioned OCI images including documentation, Compose manifests, optional Helm charts, configuration examples and automated deployment using Ansible/Terraform/OpenTofu where appropriate. Document host/runtime versions, CPU/RAM/storage/network/GPU requirements, persistent volumes, secrets, TLS, firewall ports, backup/restore, upgrade/rollback and HA. Test fresh installation, health checks, functionality, restart, persistence, upgrade, rollback and recovery. Record platform versions and measured resource usage. Prioritize Rocky Linux 9 guests on VMware and Proxmox for the initial lab; expand based on demand and evidence. No platform has been validated by this policy alone.


## Bundled source: standards/internationalization.md (blob 1cc30b831d7582108aefb2bf99aaab0b19cc01d4)

# Internationalization (i18n) and Localization (l10n)

Mandatory cross-product standard. English is the default language; the additional locale is selected by the user. Support additional locales without source code changes. Externalize UI strings, notifications, validation messages and user-facing documentation. Use Unicode UTF-8, BCP 47 locale identifiers, ICU/CLDR formatting and pluralization, locale-aware dates, numbers, currencies and time zones. Support language selection per user, fallback locales, right-to-left layouts and accessible translated interfaces. Evaluate i18next/react-i18next and Django gettext where applicable. Keep API identifiers and machine-readable errors stable across locales. Version translation catalogs with releases; review AI-generated translations for accuracy, especially security and legal content. Test missing keys, fallback, pluralization, pseudo-localization, text expansion, RTL, locale formatting and accessibility. Include localized documentation in versioned OCI documentation images. CI must detect missing mandatory translations and block releases when required localization checks fail. No implementation or tests yet.

## Automatic localization refactoring
Agents must detect existing hardcoded user-facing strings in any language, extract semantic translation keys, preserve original meaning and migrate UI labels, validation errors, notifications and user-facing alarms into locale catalogs. Generate English and user-selected additional-language translations, preserving placeholders, plural forms and context. Use AST-aware tooling where possible, not indiscriminate text replacement. Exclude protocol identifiers, machine-readable error codes, secrets and user-provided data. Review ambiguous translations and test behavior before merging. CI must detect new hardcoded user-facing strings with documented exceptions. Apply to existing and newly generated code. No migration or tests executed yet.


## Start task
Target repository or supplied files: [insert]
Goal: [insert]
Budget and permissions: [insert]
First report capabilities and propose a plan.


## Documentation language selection — mandatory
At project intake, ask the operator: **Which additional language would you like to use for your product documentation?** English is the default; the operator selects the additional language (or explicitly opts for English only). Record locale(s) in project requirements. Apply the choice to user, installation, administration and developer manuals in HTML and PDF. Ask separately which UI locales are required. Italian is an example, not a mandatory second language. This rule supersedes earlier fixed English/Italian requirements; the Factory's own English and Italian guides remain available.
