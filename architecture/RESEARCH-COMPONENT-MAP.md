# UACEE Research Lab — Component and functional map
**MARATHON / CED-001 / SCRUM-41 | v0.2 | 24 November 2026 | Candidate for committee review**

This document maps the Research Lab supporting UACEE only. It is not an architecture approval, a replacement for SCRUM-22 or an amendment to the historical PR #3. No runtime modules, schemas, database, portal or GENESIS-35 manifest are implemented in the inspected Research main tree at ff77c1058ec2a311ed08b15008be0cf2a0d2ad9a.

## Status and source boundaries
- A: agreed direction or merged documentation/requirements; not software acceptance.
- P: proposed capability or outstanding implementation; v0.3 consolidated review is pending.
- D: deferred or parked; an existing requirement cannot be waived by this map.
- I: implemented and evidenced. No Research Lab runtime component qualifies at this baseline.
- Governance, scientific maturity, implementation and operational eligibility are independent.
- [Research main 7ac69f4](https://github.com/vinnie-trader/uacee-research/tree/7ac69f405a1bf630c6a7ec9645f7d66b0298d6ce): merged charter, roadmap, governance and THANOS requirements; draft wording in those files does not establish further approval.
- [CHRONOS PR #3](https://github.com/vinnie-trader/uacee-research/pull/3): merged v0.2 (merge ff77c1058ec2a311ed08b15008be0cf2a0d2ad9a; human confirmation pending), unchanged head 8e7f1f98060f30482fe6c3ced3d18e1c7e6939fe. Its architecture, SYNCHRONOS design and 38 proposed validation scenarios were read, not executed.
- R1–R12 v0.3 refinements and devil's advocate review: conversation agreements/proposals, not yet committed normative specifications. Individual decisions agreed in principle; consolidated approval outstanding.
- [Core PROGRESS-001](https://github.com/vinnie-trader/uacee-core/blob/317ec5b04961df40bb7df716d56dfa291b59fb91/governance/PROGRESS-RULE.md) remains authoritative. Research-first charter wording and proposed dual-track strategy must be reconciled separately under [SCRUM-42](https://uacee.atlassian.net/browse/SCRUM-42).

## Independent status matrix
| Responsibility | Implementation | Governance | Assurance |
|---|---|---|---|
| LAB-COMP-001–006, 009–011 and 013–014 | Not implemented | Proposed designs; v0.2 CHRONOS documentation merged, approval reconciliation pending; v0.3 not approved | No executed component tests |
| LAB-COMP-007 | Not implemented | Merged UX requirements | Browser acceptance outstanding |
| LAB-COMP-008 | Not implemented as consolidated control engine | Agreed principles; proposed control catalogue | No executed gate suite |
| LAB-COMP-012 | Not a runtime component | MARATHON and human authority established; authenticated workflow proposed | Jira coordination verified only |
| Neo4j / cloud / RAG / universal platform | Not implemented | Neo4j deferral proposed, existing POC requirement remains; cloud not authorised; RAG/universal platform parked | No POC evidence |

## Top-to-bottom functional map (proposed)
```mermaid
flowchart TD
  H["Committee review; human accountable authorisation [A]"]
  M["MARATHON: delivery coordination [A]"]
  G["AEGIS: mandatory gates [A principles / P catalogue]"]
  H --> M
  H --> G
  S["Permitted sources: papers, standards, experimental evidence"]
  E["EPISTEME: discover, identify, deduplicate, extract candidates [P]"]
  S --> E
  E --> V["Validate shape, semantics, provenance and review state [P]"]
  V --> C["CHRONOS: candidate records and pinned snapshots [P]"]
  U["URO: ontology [P]"]
  CR["CRR: canonical representation [P]"]
  RR["RRR: versioned rules [P]"]
  U --- V
  CR --- V
  RR --- V
  Y["SYNCHRONOS: committed consistency [P]"]
  O["MORPHOS: versioned contracts [P]"]
  N["NEXUS: revisions, warnings and impact [P]"]
  Y --- C
  O --- C
  N --- C
  C --> SG{"Scoped human snapshot approval? [P]"}
  H -. exact scope and evidence digest .-> SG
  SG -->|Approved| A["Governed approved research snapshot [P]"]
  SG -->|Rejected or unknown| HOLD["Blocked / review required [P]"]
  A --> T["THANOS: traceable views [A requirements / P software]"]
  C --> T
  A --> X["Candidate workload-specific evaluation package [P]"]
  X --> PG{"Scoped package approval and digest verified? [P]"}
  H -. separate human authorisation .-> PG
  PG -->|Approved| ERP["Approved immutable ERP [P]"]
  PG -->|Rejected or unknown| HOLD
  ERP --> AD{"Core independent admission: integrity, authority, oracle, eligibility? [P]"}
  AD -->|Pass plus separate run authority| K["Pinned authorised Core execution [P integration]"]
  AD -->|Fail or unknown| HOLD
  K -. candidate experiment evidence .-> C
  G -. non-compensatory controls .-> V
  G -. controls .-> SG
  G -. controls .-> PG
  G -. controls .-> AD
  G -. governs execution and reporting .-> K
  G -. governs reconciliation and migration .-> C
  G -. governs preservation .-> Z
  G -. governs data access and publication .-> T
  M -. coordinates .-> E
  Z["METRON measurement / MNEMOSYNE preservation [P]"]
  Z -. cross-cutting .-> C
  Z -. cross-cutting .-> K
```
Candidate data cannot be silently promoted. THANOS is not an approval authority. The proposed Core interface is a read-only, pinned, declarative package with independent admission; existing Core can operate without Research Lab. No automated release or circular assurance. Each arrow is a logical relationship, not a deployed service or scheduled workflow.

## Research component catalogue
Identifiers below are documentation proposals; no runtime paths or tests are invented. Existing specifications are linked; PR #3 links are pinned to its unchanged historical head. Proposed v0.3 additions have no approved normative file yet.

| ID / responsibility | Inputs → outputs and dependencies | Status, specification and Jira | Required evidence (not yet executed) |
|---|---|---|---|
| LAB-COMP-001 EPISTEME | Allowed sources → identified publication revisions, source locators, draft findings; deduplication and untrusted-content handling; CHRONOS admission | P; [charter](../RESEARCH-CHARTER.md), [methodology](../governance/RESEARCH-METHODOLOGY.md); SCRUM-24,25,26,37 | One real source with provenance; duplicates, access restrictions, injection rejection, explicit review state |
| LAB-COMP-002 CHRONOS | Validated records/events → immutable JSON/Git snapshots; pinned membership and temporal lineage; depends on 003–006, 013–014 | P; [draft data architecture](https://github.com/vinnie-trader/uacee-research/blob/8e7f1f98060f30482fe6c3ced3d18e1c7e6939fe/architecture/CHRONOS-DATA-ARCHITECTURE.md); SCRUM-22,37 | Executable schemas, negative semantic fixtures, exact Genesis membership, deterministic history |
| LAB-COMP-003 URO | Typed versioned records and provenance → validated endpoint relationships and explicit dependency logic | P; [traceability](../governance/TRACEABILITY-PRINCIPLES.md), CHRONOS v0.2 and proposed R7; SCRUM-22,26,29,36 | Endpoint matrix, cycle policy, unknown dependency handling, review state |
| LAB-COMP-013 CRR | Actual normalized content → deterministic canonical representation and independently computed digest; depends on URO and pinned rules | P R3; SCRUM-22,37 | Missing/null, ordering, numeric semantics, independent extraction, behavioural parity; digest is not truth |
| LAB-COMP-014 RRR | Versioned semantic, aggregation, decision, reproducibility and canonical rules → scoped interpretation; mandatory rules locked, configurable exceptions governed | P R3; SCRUM-22,26,29,36 | Rule pinning, contradiction retention, sensitivity, no outcome shopping, scoped RPER; reproducibility dimensions pending final approval |
| LAB-COMP-004 SYNCHRONOS | Authoritative committed history → verified consistent read model, reconciliation/rebuild; no reverse authority from projection | P; [draft replication](https://github.com/vinnie-trader/uacee-research/blob/8e7f1f98060f30482fe6c3ced3d18e1c7e6939fe/architecture/SYNCHRONOS-REPLICATION-DESIGN.md); SCRUM-22,37 | Commit integrity, divergent candidate isolation, recovery; provider parity if adopted |
| LAB-COMP-005 MORPHOS | Pinned schema/contract revisions → compatibility decision or governed migration candidate; preserve native history | P v0.3; SCRUM-22,37,39 | Unknown version rejection, deterministic migration and preservation; generic migration automation deferred proposal |
| LAB-COMP-006 NEXUS | Source corrections, revisions, exclusions, restoration → events, dependency impact and review flags; CHRONOS lineage | P; draft CHRONOS, [UX requirements](../design/GRAPHICAL-PORTAL-REQUIREMENTS.md); SCRUM-37,38,39 | Historical vs current eligibility, late retraction, cycle-safe impact, no automatic decision reversal |
| LAB-COMP-007 THANOS | Pinned candidate/approved records → six-pillar portal, graph, timeline, evidence inspector; no authoritative writes | A requirements / P software; [UX](../design/GRAPHICAL-PORTAL-REQUIREMENTS.md); SCRUM-21,23,27–34,38,39 | Real browser preview, keyboard/table alternative, graph parity, stale/error views, user acceptance |
| LAB-COMP-008 AEGIS | Policies, evidence, human review → applicable gate dispositions; separate scope authority and authenticated approvals proposed | A principles / P consolidated control catalogue; [quality gates](../governance/QUALITY-GATES.md), [publication policy](../governance/PUBLICATION-POLICY.md); SCRUM-14,22,35,36 | Reject unauthorised, stale, corrupt or unreviewed promotion; mandatory failures cannot be compensated |
| LAB-COMP-009 METRON | Pinned experiment/runtime measurements → resource, latency and cost evidence; no silent environment substitution | P v0.3; SCRUM-32,33,35 | Actual repeated measurements, failure visibility, bounded resource use and portability evidence |
| LAB-COMP-010 MNEMOSYNE | Authoritative records, manifests and evidence → verified copies and restoration evidence; trust recovery separate | P v0.3; SCRUM-22,35,36 | Actual independent preservation and restore tests, authority/revocation freshness; NAS not verified |
| LAB-COMP-011 Core evaluation package | Reviewed workload-specific knowledge + criteria/oracle + scoped approval → immutable declarative ERP candidate, then independently admitted by Core | P; draft CHRONOS integration boundary and v0.3 proposals; SCRUM-22,36,7,8 | Exact scope/digest, independent admission, no executable untrusted policy, rejected unapproved package |
| LAB-COMP-012 Committee / MARATHON | Candidate evidence and work orders → human-authorised decisions and delivery records | A governance and actual Jira coordination; P authenticated CDR/RWO/RPER workflow; SCRUM-40–43 | Review traceability, separate approval/merge, no self-authorisation; AI advisory not independent human assurance |

## R1–R12 decision-to-component traceability (proposed v0.3)
This is an index of conversation-level decisions, not a normative ADR registry or consolidated approval. IDs refer to proposed ADR-CHRONOS-001–012; formal documentation remains pending under SCRUM-42.
| Decision | Responsibility | Catalogue / related contract | Evidence needed |
|---|---|---|---|
| R1 | Offline candidates, conflict reconciliation, committee authority | 002,004,008,012 / CDR | Preserve conflicting histories and block competing approved promotions |
| R2 | Immutable snapshots and scoped approval | 002,008,012 / CDR,RWO | Detached approval bound to exact digest, separate scopes, revocation |
| R3 | Canonical and scientific rule consistency | 003,013,014 / CRR,RRR,RPER | Independent extraction, parity and scoped exceptions |
| R4 | Pinned execution context and immutable provider generations | 002,004,011 / ECM, Core | No silent switch, suspended/restarted execution checks |
| R5 | Research change and decision reassessment | 006,008 / RIAR | Historical versus current eligibility, targeted isolation or fail closed |
| R6 | Independent Core package admission | 011,008 / ERP,ECM,RWO | Reject approved but invalid packages; independent oracle |
| R7 | Governed knowledge admission and ontology | 001,003,008 / URO | Structural, semantic, scientific and governance validation |
| R8 | Consistency and verified reconstruction | 004,002 / SYNCHRONOS | Journal, replay, quarantine, rebuild; parity if provider adopted |
| R9 | Schema evolution and compatibility | 005 / MAR | Native history, deterministic candidate migration, explicit unknowns |
| R10 | Authenticated authority and security | 008,012,001,011 / ATR, CDR | Trust anchor, signatures bound to exact content, restricted execution |
| R11 | Performance and portability | 009,007 / METRON,TAA | Measured resource limits and equivalent visualisation comparison |
| R12 | Preservation, audit and recovery | 010,008 / RRP | Independently verified restore, trust recovery, current eligibility |

AEGIS is cross-cutting across every row, including publication, recovery and execution. AI advisory review does not substitute for independent human QA or accountable approval. Mandatory failures cannot be overridden by consensus.

## Six-pillar functional views
| View | Responsibility | Jira |
|---|---|---|
| Research Intelligence Library | Search, intake and critical-review queue | SCRUM-24–26 |
| Interactive Knowledge Graph | Bidirectional exact source-to-capability trace | SCRUM-27 |
| Research Convergence Dashboard | Contribution, overlap, contradictions, unknowns; no confidence from counts | SCRUM-28,29 |
| Evolving Conceptual Architecture | Versioned decisions, landscape and candidate differentiation | SCRUM-30,31,39 |
| Experimental Intelligence | Protocols, actual/synthetic evidence, limitations and metrics | SCRUM-32,33 |
| Learning Academy | Reviewed lessons and knowledge checks; not scientific acceptance | SCRUM-34 |

## MVP and deferral boundaries
GENESIS-35 is selected candidate literature, not a verified manifest or 35 reviewed papers. Begin with one question-led, approved source-to-evidence journey; no invented source identity or findings. JSON-first local authority is the proposed lean implementation. Existing [SCRUM-22](https://uacee.atlassian.net/browse/SCRUM-22) and merged PR #3 v0.2 validation plan still require actual local Neo4j POC; v0.3 deferral cannot override them without committee approval and documented reconciliation. No database or paid/cloud service provisioned. G6/Cytoscape comparison proposed, not selected or measured. RAG, GraphRAG, universal platform and application-generation adapters are parked. Advanced distributed orchestration, enterprise identity and generic migration automation are deferred proposals, not a waiver of safeguards necessary for active functionality.

## Documentation provenance
Research PR #4 founder-confirmed merge at 5459853f381487ca13d70a78c84fc9099d1c0f78. PR #3 subsequently merged at ff77c1058ec2a311ed08b15008be0cf2a0d2ad9a; founder confirmation pending. This refinement changes only this map, not the merged CHRONOS specifications. CED-F001–008 recorded in SCRUM-41. No governance amendment or approval implied.

## Assurance and upkeep
Use [evidence maturity](../governance/EVIDENCE-MATURITY.md) and [contribution classification](../governance/CONTRIBUTION-CLASSIFICATION.md) separately. Review against pinned source and actual evidence. The [CH-01–38 plan](https://github.com/vinnie-trader/uacee-research/blob/8e7f1f98060f30482fe6c3ced3d18e1c7e6939fe/architecture/CHRONOS-VALIDATION-PLAN.md) is unexecuted. New v0.3 cases and normative control consolidation await approval. No paper review, benchmark, browser test, recovery exercise or scientific validation was performed by this documentation change. Mermaid rendering and navigation await committee/browser review. Update diagrams/catalogue with material changes and preserve historical baseline; never merge without explicit permission.

LTH — Loyalty · Truth · Honour
