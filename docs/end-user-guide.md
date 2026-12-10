# AI Software Factory — From Idea to Production Challenge

## Quick start — even from a photo

Copy these three lines or photograph them with your phone and upload the photo to an image-capable AI assistant. Authorized access to the linked skill and references is still required; if unavailable, request the files. The full instructions remain in the skill.

```text
Read and apply all instructions in:
https://github.com/carlolt/AI-Software-Factory/blob/main/SKILL.md
Guide me through defining my project and wait for my approval before proceeding.
```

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

Universal User Guide for AI-Driven Software Development

## Use with any LLM

[Universal LLM guide](universal-llm-guide.md) — URL, upload, copy/paste and native skill modes. [Standalone prompt](../UNIVERSAL-PROMPT.md) includes all instructions for assistants without browsing. No vendor-specific runtime is required for chat-only use.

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

## Supported project lifecycle

Use the Factory to create a complete new product from an idea or evolve an existing repository: market analysis, requirements, architecture, implementation, testing, security, documentation, release, deployment and maintenance, subject to human approval and actual tool capabilities. For a new product, provide a goal and an authorized empty repository or request a proposed repository structure. The first-change example below is only a tutorial, not a scope limitation.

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


## Documentation language selection — mandatory
At project intake, ask the operator: **Which additional language would you like to use for your product documentation?** English is the default; the operator selects the additional language (or explicitly opts for English only). Record locale(s) in project requirements. Apply the choice to user, installation, administration and developer manuals in HTML and PDF. Ask separately which UI locales are required. Italian is an example, not a mandatory second language. This rule supersedes earlier fixed English/Italian requirements; the Factory's own English and Italian guides remain available.
