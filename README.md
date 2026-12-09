# AI Software Factory

AI Software Factory defines how to turn **a software request into a GitHub pull request you can review**. You give a coding assistant a repository, a goal and the checks that must pass. It works on a branch and reports the changes, test results and open issues. You decide whether to merge.

Use this workflow for features, fixes, tests and documentation across projects such as OpenRCA and Enterprise Second Brain. The planned platform will also coordinate specialist agents and track cost, permissions and approvals across repositories.

## Try it now

**Status:** This repository contains the design and working guidelines. The workflow below runs manually in ChatGPT or Codex with access to the target repository. The Factory service, agent orchestration and dashboard are planned.

1. Open a coding session with access to the repository where you want the change.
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
