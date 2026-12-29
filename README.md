# AI Software Factory — Agentic AI for Software Engineering

## Introduction — The industrial revolution of software

The Industrial Revolution transformed the way people produce goods, moving from artisanal production to factories and, eventually, to automated and robotic production systems.

Today, artificial intelligence opens the door to a similar transformation in software engineering.

The idea behind **AI Software Factory** brings these two revolutions together: applying the principles of industrial automation to software development, with artificial intelligence as the driving force behind production.

Imagine a digital factory where specialized intelligent agents collaborate in distinct roles: requirements analysis, architecture, development, testing, security, documentation and maintenance.

Rather than simply using AI to help programmers write code, the vision is to build an entire digital production organization that is orchestrated, coordinated and progressively automated.

Humans retain responsibility for the vision, strategic decisions and oversight, while AI agents contribute to building the product.

The goal is not merely to produce software faster, but to fundamentally rethink how software is conceived, built and evolved.

**If the first Industrial Revolution mechanized the production of physical goods, AI Software Factory aims to help bring intelligent industrialization to software production.**

This is the project's vision. Today, the Factory provides a documented, human-governed methodology; the autonomous multi-agent production platform is planned.

[Introduzione in italiano](docs/end-user-guide.it.md#introduzione--la-rivoluzione-industriale-del-software)

**[Automation catalog and dashboard](AUTOMATIONS.md)** — operator-selected automation templates, configurable defaults, approval gates and mandatory GUI/API visibility of execution results for applicable products.

**[Automation by Design](AUTOMATIONS.md):** recommend predefined workflows and support operator-requested LLM-generated automations, with configuration, validation and explicit activation approval.

**[Configuration options and default values](OPTIONS.md)** — review and confirm applicable project options during intake.

## What AI Software Factory does for your project

By applying the Agentic AI Software Factory methodology, your LLM is instructed to:

- **Market Analysis:** analyze competitors, customer needs, features and pricing.
- **Innovation:** identify opportunities and competitive advantages.
- **Architecture:** apply modern software engineering standards and best practices.
- **API First:** design secure, versioned and documented API contracts before implementation; ensure GUI/API functional parity where applicable.
- **Vendor-Neutral & Plugin-Based Architecture by Design:** isolate vendor-specific and replaceable technology integrations behind versioned, documented, vendor-neutral interfaces and capability contracts. Implement provider-specific behavior in dedicated plugins/adapters, not the core. Select, enable and configure plugins through external standard YAML, TOML, JSON or INI configuration with validated schemas; support multiple named instances where applicable. Keep endpoints, identities and secret references external. Provide a plugin SDK, lifecycle, compatibility matrix, capability discovery, contract tests, failure isolation, scoped permissions and documented extension examples. Do not silently assume feature parity between providers. Require ADRs for unavoidable core technology dependencies and document portability limits; avoid unnecessary abstraction. Validate provider substitution without core changes or image rebuild where supported; new plugins may require their own OCI artifact. No implementation or tests implied.
- **Configuration by Design:** prohibit hardcoded deployment-specific IP addresses, subnets, URLs, endpoints, hostnames, FQDNs, ports and filesystem paths in application code. Use external versioned configuration schemas, YAML/TOML or equivalent files, environment overrides and DNS-based service discovery where appropriate. Validate configuration at startup; document defaults, precedence and examples. Store credentials and tokens separately in secret managers or mounted secrets, never in source, images or plaintext configuration committed to Git. Support environment-specific configuration without rebuilding images. CI must detect hardcoded deployment values and require documented exceptions for protocol constants, public documentation links, loopback and synthetic test fixtures. Test portability across environments. Use standard external configuration formats (YAML, TOML, JSON or INI, with a documented schema). Never hardcode usernames, account identifiers, passwords, API keys or tokens. Configure usernames externally; retrieve passwords and other secrets from Vault or equivalent secret managers or securely mounted secrets. Never commit real credentials to Git or embed them in OCI images. Validate configuration and scan source, configuration and images for embedded credentials in CI.
- **Web GUI by Design:** provide an accessible, responsive, browser-based interface for applicable products, including configuration, administration, monitoring and routine operations; use documented APIs exclusively, enforce server-side authorization, support localization and mobile access, and validate GUI/API parity. Document justified exceptions for headless components.
- **Container by Design:** design for containerized execution from the outset; deliver prebuilt, tested, versioned Docker/OCI images, including documentation, with persistent data and external secrets.
- **Development:** generate secure, maintainable and well-documented code.
- **Security:** perform vulnerability assessments and security testing.
- **DevOps, SecOps, DevSecOps & SRE by Design:** apply mandatory [DevOps](standards/devops.md), [SecOps](standards/secops.md), [DevSecOps](standards/devsecops.md) and [SRE](standards/sre.md) standards before planning and throughout implementation, validation and release. Require CI/CD, IaC, GitOps, secure supply chain, continuous vulnerability management, incident response, SLI/SLO/SLA where applicable, resilience, capacity planning and tested disaster recovery. Record applicability, actual evidence and approved exceptions; missing mandatory evidence blocks release. Human approval is required for deployment.
- **DevSecOps by Design:** apply mandatory [DevOps](standards/devops.md), [SecOps](standards/secops.md) and [DevSecOps](standards/devsecops.md) standards throughout the lifecycle, including CI/CD, IaC, GitOps, SRE, automated rollback, incident response, vulnerability management, SAST/DAST/SCA, signed artifacts, SBOM and continuous compliance. Read all three standards before planning; map every control to applicability, owner, acceptance criteria and actual evidence. Missing mandatory evidence blocks release; deployment requires authorization.
- **Privacy:** address GDPR and Privacy by Design requirements.
- **Enterprise Integration:** support applicable LDAP, LDAPS, Active Directory and SSO standards.
- **Logging & Observability:** generate structured application, security and audit logs; support Syslog (RFC 5424, TLS transport where applicable), OpenTelemetry, metrics, tracing and integration with existing monitoring and SIEM platforms. Redact secrets and personal data and enforce configurable retention.
- **Testing by Design:** define acceptance tests before implementation; execute functional, regression, security, privacy, performance, scalability and deployment checks with reproducible evidence and mandatory release gates. See [Testing standard](standards/testing.md).
- **Verification & Validation by Design:** trace requirements to measurable acceptance criteria, verify implementation against specifications, validate real user workflows, execute reproducible acceptance tests (ATP), record evidence and require human acceptance before release. Missing mandatory evidence blocks release.
- **Accessible Solderless Hardware by Design (where applicable):** for lab electronics, require preassembled modules, factory-installed connectors, pre-crimped cables, minimal manual connections and no soldering, stripping, crimping or bare-wire assembly in baseline. Validate electrical compatibility, accessible step-by-step assembly and safe power-off; document evidence, BOM, costs and hardware-specific exceptions for approval.
- **Cost Optimization:** evaluate CAPEX, OPEX and hardware requirements.
- **Internationalization:** implement multilingual support.
- **Documentation:** generate user, administrator and developer guides.
- **Installation & Deployment Guide:** every product must ship a separate, versioned installation guide in HTML and PDF, in English (additional languages optional), included in the documentation OCI image. Cover supported and tested hypervisors, operating systems, CPU architectures, minimum/recommended hardware, prerequisites, registry access, prebuilt image retrieval, Docker Compose and Kubernetes where applicable, external configuration files, plugin configuration, secrets, DNS, ports, firewall, TLS, initial setup, health checks, troubleshooting, upgrade, rollback, backup, restore and uninstall. Provide copyable commands and expected results, distinguish tested from planned environments, and validate fresh installation on supported platforms. Never invent commands or results. Missing mandatory installation documentation or failed acceptance checks block release.
- **User Documentation by Design:** every applicable product must ship a complete, versioned user manual in browser-readable HTML and downloadable PDF, generated from a single maintained documentation source. Deliver the web documentation as a prebuilt OCI image including the PDF. Provide English and the user-selected additional language, accessible navigation, search where supported, installation, configuration, everyday workflows, examples, troubleshooting and actual screenshots where useful. Keep manuals synchronized with the release; QA must validate documented workflows, links, PDF rendering and version consistency. Missing mandatory manuals or failed documentation checks block release. Evaluate reusable documentation generators such as MkDocs before developing custom tooling.
- **Installation Guide & System Requirements:** every product release must include a standalone, versioned installation guide in HTML and PDF, in English (additional languages optional), packaged with the documentation OCI image. Publish separate server-side and client-side requirements tables with minimum and recommended CPU, RAM, storage, architecture, supported OS/version, virtualization, container runtime, browser/version, network bandwidth, DNS, ports, TLS, firewall, permissions, dependencies and GPU/VRAM where applicable. Distinguish mandatory and optional requirements, tested compatibility and estimates. Include prerequisites, preflight checks, exact copyable installation steps, external configuration and secrets, plugin setup, verification, troubleshooting, upgrades, rollback and uninstall. QA must validate installation on clean supported environments and record actual results; missing mandatory documentation or validation blocks release.
- **Container Delivery:** build, test and prepare Docker images for distribution.
- **Human Governance:** maintain human supervision and approval.

**From your idea to professionally engineered software.**

Execution depends on the LLM's actual tools, permissions and approved scope. Missing capabilities and unexecuted tests must be reported; documented requirements are not proof of implementation or compliance.

**Agentic AI for the software development lifecycle — from idea to production, with human oversight.**

AI Software Factory is a human-governed agentic AI framework and documented workflow for multi-agent software engineering, automated coding, testing, DevSecOps, documentation and container delivery. The autonomous agentic AI runtime is planned; the manual workflow is available today through compatible coding assistants.

## Quick start — even from a photo

Copy these three lines or photograph them with your phone and upload the photo to an image-capable AI assistant. Authorized access to the linked skill and references is still required; if unavailable, request the files. The full instructions remain in the skill.

```text
Read and apply all instructions in:
https://github.com/carlolt/AI-Software-Factory/blob/main/SKILL.md
Guide me through defining my project and wait for my approval before proceeding.
```

**Language / Lingua:** [English user guide](docs/end-user-guide.md) | [Istruzioni in italiano](docs/end-user-guide.it.md)

AI Software Factory aims to reproduce the engineering discipline of a team of Senior Software Developers and specialist engineers. Its purpose is to transform ideas into secure, maintainable, scalable, tested and well-documented software through coordinated AI agents, independent review and human oversight. Senior-level quality is a measurable objective, not a guarantee of professional expertise.

## Introduction — Senior Engineering by Design

AI Software Factory is designed to reproduce the engineering discipline of a team of senior software developers and specialist engineers, coordinated by AI. Its goal is to transform an idea into secure, scalable, maintainable, tested and well-documented software, not merely generate code. Senior developer agents evaluate reuse, architecture, trade-offs, performance and long-term maintenance, collaborating with architecture, QA, security, DevOps and documentation specialists under human oversight. Senior-level quality is a measurable objective, not a guarantee of professional competence.

## Vision — Senior Engineering by Design

AI Software Factory aims to reproduce the engineering discipline of a senior software development team, rather than merely generate code. Developer agents operate under a Senior Software Engineer role profile: inspect existing code, evaluate reuse and trade-offs, justify architectural decisions, implement maintainable and secure code, document non-obvious logic, and provide reproducible tests. Senior specialists collaborate across architecture, QA, security, DevOps and documentation. Challenge unnecessary complexity, assess performance, scalability, cost and long-term maintenance, and escalate uncertainty to the human operator. Independent review and evidence-based release gates are mandatory. Senior-level quality is an objective to be measured through benchmarks and human review, not a claim of professional experience or guaranteed competence.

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

## Use with any LLM

[Universal LLM guide](docs/universal-llm-guide.md) — URL, upload, copy/paste and native skill modes. [Standalone prompt](UNIVERSAL-PROMPT.md) includes all instructions for assistants without browsing. No vendor-specific runtime is required for chat-only use.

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

[End User Guide — From Idea to Production](docs/end-user-guide.md). Includes prerequisites, copyable prompts, GitHub review, troubleshooting and planned agent creation.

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

## Agentic AI — Agent Roles and Responsibilities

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


## Applied best practices

See [BEST-PRACTICES.md](BEST-PRACTICES.md) for documented controls and mandatory release evidence. Apply these controls to the Factory itself and applicable managed projects; distinguish documented, implemented and verified controls. Do not claim compliance without evidence.

## Mandatory architecture standard
Read and apply [Architecture and engineering](standards/architecture.md) and [Security](standards/security.md) before design approval. The Architect, Security Engineer and QA jointly verify ADRs, threat model, API contracts and ATP. Apply proportionally; record evidence and exceptions.

## A note from the AI crew

> No humans were harmed in the making of this project. One human was involved in directing it, though.

*A tongue-in-cheek tribute to human-directed, AI-assisted development.*


## Documentation language selection — mandatory
At project intake, ask the operator: **Which additional language would you like to use for your product documentation?** English is the default; the operator selects the additional language (or explicitly opts for English only). Record locale(s) in project requirements. Apply the choice to user, installation, administration and developer manuals in HTML and PDF. Ask separately which UI locales are required. Italian is an example, not a mandatory second language. This rule supersedes earlier fixed English/Italian requirements; the Factory's own English and Italian guides remain available.


**High Availability and advanced resilience — optional, enabled by default:** expose separate external configuration switches for HA and advanced resilience. Default to enabled for applicable services; validate prerequisites and report insufficient infrastructure rather than silently claiming HA. Allow explicit opt-out for single-node or budget-constrained deployments, document availability impact and require operator acknowledgement. Keep basic health checks, data integrity, security and recovery requirements mandatory. Test both supported modes and document resource requirements.


## Configuration options and defaults

See [Configuration Options and Defaults](OPTIONS.md). At project intake, present applicable options, record operator overrides and validate prerequisites before implementation. Mandatory gates cannot be disabled.


## Human-like technical writing and decision rationale — mandatory

Apply [the documentation standard](standards/documentation.md) to all Factory and managed-project deliverables. Write fluent, natural, technically rigorous prose in every approved language. Explain why significant architecture and technology choices were made, alternatives, trade-offs and supporting evidence through ADRs. Use examples and coherent explanations rather than excessive lists or boilerplate. Technical Writer, Reviewer and QA verify clarity, accuracy and rationale before acceptance. Do not misrepresent authorship or claim unverified results.
