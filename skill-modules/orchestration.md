# Orchestration — AI Software Factory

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
