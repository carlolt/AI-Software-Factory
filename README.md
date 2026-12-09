# AI Software Factory

AI Software Factory defines how to turn **a software request into a GitHub pull request you can review**. You give a coding assistant a repository, a goal and the checks that must pass. It works on a branch and reports the changes, test results and open issues. You decide whether to merge.

Use this workflow for features, fixes, tests and documentation across projects such as OpenRCA and Enterprise Second Brain. The planned platform will also coordinate specialist agents and track cost, permissions and approvals across repositories.

## Try it now

**Status:** This repository contains the design and working guidelines. The workflow below runs manually in ChatGPT or Codex with access to the target repository. The Factory service, agent orchestration and dashboard are planned.

1. Open a coding session with access to the repository where you want the change.
2. Copy the example below. Replace the repository, goal and acceptance checks with your own.
3. Review the returned pull request and test results. Approve the merge when you are satisfied with the changes.

### Example task for OpenRCA

```text
Repository: carlolt/OpenRCA
Goal: Add a lab test for an OSA spectrum with a missing DWDM channel.

Acceptance checks:
- The synthetic spectrum contains the expected neighboring channels.
- The missing channel falls below the detection threshold.
- Run the existing optical lab tests and report the results.

Deliverable: A draft GitHub pull request with a short summary,
the test command and any checks that still need to run.
Limits: Work on a branch. Leave merge and deployment for my approval.
```

For a first task, pick one repository and a change small enough to verify with a single test command.

## What the planned platform will add

| Step | Planned responsibility |
| --- | --- |
| Define | The product or architecture agent helps turn a request into scope and acceptance checks. |
| Build | A developer agent works in an isolated branch or workspace with scoped permissions. |
| Verify | QA reviews the diff and runs applicable tests. A documentation agent updates usage instructions as needed. |
| Approve | The operator reviews the pull request and approves merges, deployment and spending increases. |

Each task will have a budget, deadline and audit trail. The emergency stop is intended to block new work and cancel jobs on workers that support cancellation. First target projects are OpenRCA and Enterprise Second Brain. Quality, cost and usability will be benchmarked against existing workflows.

## Architecture and roadmap

The proposed design combines a ChatGPT control interface, an authenticated MCP gateway, isolated workers, PostgreSQL task state, Vault, GitHub pull requests and CI. LangGraph is a candidate for orchestration. Local and API-based models are planned through replaceable adapters. The proposed workers have development and test access with deployment gated by human approval.

1. Evaluate reusable frameworks and licenses.
2. Build the first task queue and one sandboxed developer workflow.
3. Add independent review, CI integration and audit history.
4. Add authenticated status and approval tools. Validate mobile ChatGPT compatibility.
5. Benchmark quality, cost, latency and resource usage before expanding to more agents and local models.

License selection and employment/IP review precede publication. Founder: Carlo Lattanzi.

## Cross-project requirement

Apply the [internationalization and localization standard](standards/internationalization.md) to all managed projects, including OpenRCA, OpenROA, Enterprise Second Brain, SME Second Brain, Home Second Brain, PiBrain and AI Software Factory. Audit hardcoded user-facing text, use semantic i18n keys, maintain English and Italian catalogs, and verify localization in CI. Project migrations go through reviewed pull requests and regression tests.
