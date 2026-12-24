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

## Invocation
Read this SKILL.md and its required references, then apply them to the target repository and goal I provide. Generate the code after I approve the plan.

## Compatibility
This is a portable instruction skill, not an installed plugin or executable runtime. Automatic discovery depends on the host. Explicitly load it by URL if discovery is unavailable. The repository is private and requires authorization.


## Applied best practices

See [BEST-PRACTICES.md](BEST-PRACTICES.md) for documented controls and mandatory release evidence. Apply these controls to the Factory itself and applicable managed projects; distinguish documented, implemented and verified controls. Do not claim compliance without evidence.


## Mandatory security and documentation gates

Load standards/security.md and standards/documentation.md before planning. Security Engineer and Technical Writer must participate throughout the lifecycle; QA verifies their outputs. Run `python3 scripts/check_docs.py` in the Factory checkout where execution is available. Missing mandatory evidence blocks release. Report actual results, never assume execution.

## Code quality gate
Developer must produce readable, maintainable, appropriately commented code with public API docstrings and meaningful explanations of complex logic. Technical Writer and Code Reviewer verify documentation against implementation; QA validates examples. Follow standards/documentation.md. Block release on missing mandatory documentation or misleading comments.

## Mandatory architecture standard
Read and apply [Architecture and engineering](standards/architecture.md) and [Security](standards/security.md) before design approval. The Architect, Security Engineer and QA jointly verify ADRs, threat model, API contracts and ATP. Apply proportionally; record evidence and exceptions.

## Confidentiality of internal references
Generalize reusable engineering principles from authorized internal projects. Never disclose private project names, repository URLs, proprietary code or implementation details in public deliverables without explicit authorization. Review current files and Git history before publication.


## Configuration by Design — mandatory

**Configuration by Design:** prohibit hardcoded deployment-specific IP addresses, subnets, URLs, endpoints, hostnames, FQDNs, ports and filesystem paths in application code. Use external versioned configuration schemas, YAML/TOML or equivalent files, environment overrides and DNS-based service discovery where appropriate. Validate configuration at startup; document defaults, precedence and examples. Store credentials and tokens separately in secret managers or mounted secrets, never in source, images or plaintext configuration committed to Git. Support environment-specific configuration without rebuilding images. CI must detect hardcoded deployment values and require documented exceptions for protocol constants, public documentation links, loopback and synthetic test fixtures. Test portability across environments.


## External identity and credential configuration

Use standard external configuration formats (YAML, TOML, JSON or INI, with a documented schema). Never hardcode usernames, account identifiers, passwords, API keys or tokens. Configure usernames externally; retrieve passwords and other secrets from Vault or equivalent secret managers or securely mounted secrets. Never commit real credentials to Git or embed them in OCI images. Validate configuration and scan source, configuration and images for embedded credentials in CI.


## Vendor-neutral plugin architecture — mandatory

**Vendor-Neutral & Plugin-Based Architecture by Design:** isolate vendor-specific and replaceable technology integrations behind versioned, documented, vendor-neutral interfaces and capability contracts. Implement provider-specific behavior in dedicated plugins/adapters, not the core. Select, enable and configure plugins through external standard YAML, TOML, JSON or INI configuration with validated schemas; support multiple named instances where applicable. Keep endpoints, identities and secret references external. Provide a plugin SDK, lifecycle, compatibility matrix, capability discovery, contract tests, failure isolation, scoped permissions and documented extension examples. Do not silently assume feature parity between providers. Require ADRs for unavoidable core technology dependencies and document portability limits; avoid unnecessary abstraction. Validate provider substitution without core changes or image rebuild where supported; new plugins may require their own OCI artifact. No implementation or tests implied.


## User manual — mandatory HTML and PDF delivery

**User Documentation by Design:** every applicable product must ship a complete, versioned user manual in browser-readable HTML and downloadable PDF, generated from a single maintained documentation source. Deliver the web documentation as a prebuilt OCI image including the PDF. Provide English and the user-selected additional language, accessible navigation, search where supported, installation, configuration, everyday workflows, examples, troubleshooting and actual screenshots where useful. Keep manuals synchronized with the release; QA must validate documented workflows, links, PDF rendering and version consistency. Missing mandatory manuals or failed documentation checks block release. Evaluate reusable documentation generators such as MkDocs before developing custom tooling.


## Installation and deployment guide — mandatory

**Installation & Deployment Guide:** every product must ship a separate, versioned installation guide in HTML and PDF, in English (additional languages optional), included in the documentation OCI image. Cover supported and tested hypervisors, operating systems, CPU architectures, minimum/recommended hardware, prerequisites, registry access, prebuilt image retrieval, Docker Compose and Kubernetes where applicable, external configuration files, plugin configuration, secrets, DNS, ports, firewall, TLS, initial setup, health checks, troubleshooting, upgrade, rollback, backup, restore and uninstall. Provide copyable commands and expected results, distinguish tested from planned environments, and validate fresh installation on supported platforms. Never invent commands or results. Missing mandatory installation documentation or failed acceptance checks block release.


## Installation guide and server/client requirements — mandatory

**Installation Guide & System Requirements:** every product release must include a standalone, versioned installation guide in HTML and PDF, in English (additional languages optional), packaged with the documentation OCI image. Publish separate server-side and client-side requirements tables with minimum and recommended CPU, RAM, storage, architecture, supported OS/version, virtualization, container runtime, browser/version, network bandwidth, DNS, ports, TLS, firewall, permissions, dependencies and GPU/VRAM where applicable. Distinguish mandatory and optional requirements, tested compatibility and estimates. Include prerequisites, preflight checks, exact copyable installation steps, external configuration and secrets, plugin setup, verification, troubleshooting, upgrades, rollback and uninstall. QA must validate installation on clean supported environments and record actual results; missing mandatory documentation or validation blocks release.


## Documentation language selection — mandatory
At project intake, ask the operator: **Which additional language would you like to use for your product documentation?** English is the default; the operator selects the additional language (or explicitly opts for English only). Record locale(s) in project requirements. Apply the choice to user, installation, administration and developer manuals in HTML and PDF. Ask separately which UI locales are required. Italian is an example, not a mandatory second language. This rule supersedes earlier fixed English/Italian requirements; the Factory's own English and Italian guides remain available.


## Mandatory DevOps, SecOps and DevSecOps

**DevSecOps by Design:** apply mandatory [DevOps](standards/devops.md), [SecOps](standards/secops.md) and [DevSecOps](standards/devsecops.md) standards throughout the lifecycle, including CI/CD, IaC, GitOps, SRE, automated rollback, incident response, vulnerability management, SAST/DAST/SCA, signed artifacts, SBOM and continuous compliance. Read all three standards before planning; map every control to applicability, owner, acceptance criteria and actual evidence. Missing mandatory evidence blocks release; deployment requires authorization.


## Mandatory operational engineering standards

**DevOps, SecOps, DevSecOps & SRE by Design:** apply mandatory [DevOps](standards/devops.md), [SecOps](standards/secops.md), [DevSecOps](standards/devsecops.md) and [SRE](standards/sre.md) standards before planning and throughout implementation, validation and release. Require CI/CD, IaC, GitOps, secure supply chain, continuous vulnerability management, incident response, SLI/SLO/SLA where applicable, resilience, capacity planning and tested disaster recovery. Record applicability, actual evidence and approved exceptions; missing mandatory evidence blocks release. Human approval is required for deployment.


**High Availability and advanced resilience — optional, enabled by default:** expose separate external configuration switches for HA and advanced resilience. Default to enabled for applicable services; validate prerequisites and report insufficient infrastructure rather than silently claiming HA. Allow explicit opt-out for single-node or budget-constrained deployments, document availability impact and require operator acknowledgement. Keep basic health checks, data integrity, security and recovery requirements mandatory. Test both supported modes and document resource requirements.


## Project configuration options

Read [OPTIONS.md](OPTIONS.md) before planning; collect and confirm options, record defaults and explicit overrides, and report unsupported settings.


**[Automation catalog and dashboard](AUTOMATIONS.md)** — operator-selected automation templates, configurable defaults, approval gates and mandatory GUI/API visibility of execution results for applicable products.


## Mandatory Python module docstrings

Every Python source file, including scripts, tests and package initializers, must begin with a concise, accurate English module docstring describing its purpose and principal responsibilities, before imports (after any required shebang or encoding declaration). Follow PEP 257. Explain inputs, outputs or side effects when non-obvious. Keep docstrings synchronized with actual behavior. Developer and Code Reviewer must verify this requirement; QA must check it using existing lint tooling (evaluate Ruff D100/D104 and an AST-based check for all files before writing custom tooling). Missing or misleading module descriptions block acceptance. Apply to new and modified files and plan remediation of existing files.


## Human-like technical writing and decision rationale — mandatory

Apply [the documentation standard](standards/documentation.md) to all Factory and managed-project deliverables. Write fluent, natural, technically rigorous prose in every approved language. Explain why significant architecture and technology choices were made, alternatives, trade-offs and supporting evidence through ADRs. Use examples and coherent explanations rather than excessive lists or boilerplate. Technical Writer, Reviewer and QA verify clarity, accuracy and rationale before acceptance. Do not misrepresent authorship or claim unverified results.


## Project Control Room by Design — mandatory

Read [Project Control Room standard](standards/project-control-room.md) before planning and apply its [templates](templates/control-room/README.md) to each authorized destination repository. Inspect existing artifacts first; reuse canonical docs by reference. Maintain the dated SAL, priorities, traceable requirements, test/benchmark evidence, ADRs, procedures and versioned machine-readable summary. Include the Control Room in the proposed scope and use an isolated branch and draft PR after human approval. A dashboard may aggregate authorized records read-only; do not imply a runtime exists or write to repositories through the dashboard without explicit authorization. Never report planned items as verified results.
