# Project Control Room by Design — v1.0

## EN — Purpose and scope

Every managed product repository must maintain a versioned project control room at `docs/control-room/`. It is the operational coordination record, not a second product or a replacement for existing requirements, architecture, CI, issues, releases or manuals. Reuse existing authoritative files by reference rather than duplicating their contents.

The Factory owns this standard and the reusable [starter templates](../templates/control-room/README.md). Each destination owns its records; a future portfolio dashboard may read them using authorized repository access. Do not create a separate governance repository by default.

### Required layout
- README.md: purpose, scope, owners, language, boundaries and links to canonical artifacts.
- ROADMAP.md: stable requirement IDs, P0/P1/P2, dependencies, target milestones and acceptance criteria.
- STATUS.md: dated SAL, exact reviewed revision, delivered versus planned work, blockers, next three actions, linked evidence.
- FEATURES.md: functionality matrix including priority, implementation maturity, verification status, evidence, and reusable components or gaps.
- TEST-PLAN.md: traceability, isolated test environment, inputs, execution steps, expected outcomes, actual results and evidence.
- BENCHMARKS.md: versioned scenarios, hardware/software configuration, workload, actual measurements and reproducibility. Never present theoretical estimates as measured capacity.
- ADR/: decisions, alternatives, consequences, Reuse First Gate and explicit human approval.
- PROCEDURES/: operational procedures, preflight, expected output, permissions, rollback and related tests.
- control-room.json: machine-readable summary conforming to the [v1 schema](../templates/control-room/control-room.schema.json).

If an artifact already exists elsewhere, link to it from the standard location. Keep product projects independent; reference shared components and pinned compatible versions. Installation/architecture details, emulators, integration inventories and demo checklists are optional domain-specific extensions, with planned and verified states separated.

### Operating contract

Use P0 for release-critical scope, P1 for the next increment, P2 for later ideas. Maturity: planned, in_progress, implemented, verified, blocked, deferred. Test outcomes: PASS, FAIL, NOT_RUN, NOT_APPLICABLE (with justification). Require evidence tied to the exact source revision for verified claims. Unknown is not failure or success; retain historical results. Review weekly or at each meaningful change; the owner confirms priorities and approvals. Publish a dated SAL with evidence, not inferred percentages.

The Orchestrator maintains the index and status, Product Manager maintains roadmap/features, Architect owns ADRs, QA owns tests/benchmarks, DevOps/Technical Writer maintain procedures. Record actual reviewers and limitations; do not claim independent agent execution unless it occurred. Apply existing security, testing, documentation, reuse and release gates.

A dashboard may render a read-only aggregate and freshness, comparison, filters, project boundaries, risks, prioritized work and links. Source of truth is the versioned repository; dashboard edits must be explicit proposals on authorized branches/PRs, never silent synchronization. A dashboard is optional and not implemented by this standard.

Never commit real credentials, restricted measurements, customer details, private-network addresses or unapproved private links in a public repo. Use placeholders and authorized evidence links. Do not change repo visibility. Before creating or updating control rooms, inspect the target, obtain authorization, avoid overwrites, use a separate branch and draft PR. No automatic merge/deployment.

### Adoption and acceptance
1. Inspect the destination repository and authoritative docs; record their revision and the pinned Factory standard revision.
2. Copy/adapt the starter, filling known data and marking unknown/unverified fields. Confirm translation policy.
3. Check required paths, IDs, internal links, JSON schema validity, evidence/revision consistency and sensitive contents.
4. Record actual check results; missing required evidence is a blocker for release. Human reviews PR separately. Update incrementally with each approved work item. Rollback by reverting the relevant commit, never deleting historical evidence.
5. Portfolio consumers must reject unsupported schema versions, remove inaccessible data from shared views, flag stale/missing snapshots and preserve source revision; they must never treat an unknown state as verified.

## IT — Scopo e applicazione

Ogni repository gestito dalla Factory mantiene la propria Control Room versionata in `docs/control-room/`. La Factory custodisce standard e template; il progetto conserva i dati e i collegamenti alle fonti autorevoli. Non serve un repository aggiuntivo.

La struttura sopra è obbligatoria. I documenti esistenti si riusano tramite link, senza copie divergenti. Le aree di laboratorio, inventario, emulatori, integrazioni e checklist demo sono estensioni di dominio. P0 indica lo scope critico della release, P1 il prossimo incremento, P2 le attività successive. Indicare stato, priorità, proprietario, criteri di accettazione, evidenze, dipendenze, versione e data. Non confondere implementazione, verifica e stima teorica. Indicare PASS, FAIL, NOT_RUN o NOT_APPLICABLE con motivazione. Il SAL contiene revisione esaminata, attività concluse e non verificate, blocchi e tre prossime azioni.

Aggiornare i record a ogni attività significativa e rivederli almeno settimanalmente. L'Orchestrator coordina; Product Manager, Architect, QA, DevOps e Technical Writer mantengono le rispettive aree. Conservare fonti, responsabilità e approvazioni umane. Le regole di sicurezza, riuso, test e rilascio restano in vigore.

Il portale centrale può aggregare i record con accesso autorizzato in sola lettura, mostrando stato, confronti, priorità, rischi e freschezza dei dati. Le modifiche richiedono un branch e PR autorizzati, non una sincronizzazione implicita. Non pubblicare segreti, indirizzi di rete privati o informazioni riservate. Non cambiare la visibilità dei repository. Prima dell'adozione verificare struttura, link, schema JSON, evidenze e revisione, poi sottoporre una PR draft alla revisione umana. Questa è una specifica documentale: non rappresenta una dashboard, un agente o un runtime già funzionante.
