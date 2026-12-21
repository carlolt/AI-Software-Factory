# Project Control Room template / Modello Control Room

Copy these templates into the destination repository under `docs/control-room/` after inspecting existing documentation. Follow the [standard](../../standards/project-control-room.md). Replace placeholders; keep existing documents authoritative and link to them. Record the pinned Factory commit, supported locales, responsible owner and scope. Do not include real addresses, secrets, or restricted links in public repositories.

| Template | Purpose / Scopo |
|---|---|
| [ROADMAP](ROADMAP.md) | Milestones and acceptance / Milestone e criteri |
| [STATUS](STATUS.md) | Dated SAL and evidence / SAL datato ed evidenze |
| [FEATURES](FEATURES.md) | Functional matrix / Matrice funzionale |
| [TEST-PLAN](TEST-PLAN.md) | Requirements and tests / Requisiti e test |
| [BENCHMARKS](BENCHMARKS.md) | Scenarios and measured results / Scenari e misure |
| [ADR template](ADR/ADR-template.md) | Decision and reuse gate / Decisione e riuso |
| [Procedure template](PROCEDURES/procedure-template.md) | Safe operational steps / Procedura operativa |
| [Summary](control-room.json) | Machine-readable record / Record aggregabile |
| [Schema](control-room.schema.json) | Validation contract / Contratto di validazione |

In the destination README record: project identifier, scope / non-goals, owner, locale(s), architecture links, supported environments, related project boundaries and revision of this standard. Replace this starter description with the actual project context. Review using a separate branch and draft PR. No auto-merge.

**IT:** Copiare/adattare i modelli solo dopo avere verificato il repository destinatario. Usare riferimenti e non duplicare la documentazione esistente. Aggiornare con priorità, responsabilità, revisione ed evidenze verificabili. Non inventare risultati. Il record JSON alimenta eventuali viste aggregate senza modificare automaticamente GitHub.
