# CHRONOS — research knowledge architecture v0.2
Status: proposed design; offline-first amendments authorised, merge not authorised; SCRUM-22 | Baseline: GENESIS-35, 2026-11-24 | UX: THANOS v0.3
This is not an implemented engine or scientific validation.

## Architecture
Keep an append-only knowledge store separate from presentation. Use local Git-versioned JSON records as authoritative knowledge and a deterministic JSON graph provider as the mandatory offline implementation. Add Neo4j Community as an interchangeable, optional local graph projection, justified through a bounded POC. Optional AuraDB Free is neither required nor authorised for provisioning; separate approval and data classification are required before remote replication. Git commits provide storage history, not domain snapshot semantics. A snapshot manifest pins entity revisions, rules, schema and lineage. THANOS consumes read models and does not mutate evidence directly. Ingestion and AI extraction write candidates; human-reviewed promotion writes a new snapshot. Public views are allowlisted, not raw repository exports.

## Entity model
Stable IDs identify logical objects; revision IDs identify immutable content. A work (RP) represents one intellectual publication, with publisher/arXiv versions linked rather than counted twice; a source revision retains identifier, URL, publication date, observed date, metadata verification and permitted locator/hash. RF findings refer to exact source revisions and locators. RC concepts and CAP capabilities have versioned descriptions; capability role (core/addendum/unclassified) is separate from differentiation, governance and evidence maturity. RH hypotheses pin criteria and oracle; RE experiments pin protocol/configuration, execution kind, raw evidence and outcome; ADR decisions pin the actual evidence snapshot, scope, reviewer and rationale; LM lessons cite reviewed findings. Review records identify target revision, actor, date, disposition and reason. Typed relationship revisions link exact endpoint revisions with evidence, rationale and review status; allowed endpoint pairs are checked by validator. Retractions/corrections are events, not destructive edits.

## Temporal model
GENESIS-35 is the original 35 candidate works as of 24 November 2026, not 35 approved findings. Its exact membership must be frozen in a manifest, with unknown source revisions explicitly null and reviewed coverage initially unknown. No substitute works. PRE-GENESIS reconstructed knowledge only where dated evidence exists. Subsequent snapshots have stable ID, parent(s), branch, recorded time, effective/as-of time, state, sorted pinned entity references, corpus membership, schema and aggregation rule versions, content digest and review reference where applicable. Distinguish source effective time from when UACEE learned of it. Never backdate a later discovery into the original known-at-time view. Maintain original history and current correction warnings separately.

NEXUS events include add, exclude, restore, revise, correct, retract, reclassify, review and decision change. Each records actor, observed/effective time, before/after refs, reason, parent and resulting snapshot. Snapshot lineage is acyclic; each branch has an explicit parent and monotonic event ordering. Candidate branches cannot update approved head without human review of exact manifest digest. Hypothetical overlays pin parent, inputs, rule version and assumptions; no approved writes. Reset discards overlay. Real restoration creates a new event/snapshot, never rewrites history or erases current warnings.

## Projection and impact
Compute views from pinned data and versioned rules: unique eligible works (not revisions), typed evidence direction, maturity, classifications and dependencies. Unknown is distinct from unsupported or contradicted. Compare equal aggregation definitions and filters; otherwise warn of incompatibility. Trace changed revisions/eligibility along reverse dependencies, flag findings, capabilities, hypotheses, experiments, ADRs and lessons for review; distinguish unassessed, potentially affected and reviewed. No automatic ADR reversal or scientific confidence derived from counts. Show prior approved decision separately from recommendation. Graph queries must be cycle-safe.

## Storage and integrity
Proposed initial directories research/records/, research/snapshots/, research/events/, research/branches/, schemas/, scripts/validation/. JSON Schema validates shape; semantic validator must reject duplicate IDs/revisions, dangling refs, invalid endpoint pairs, lineage cycles, unapproved promotion, missing required provenance, invalid corpus membership and digest mismatch. Use canonical serialisation (defined rule version, UTF-8, sorted object keys and explicitly sorted set-like arrays) before SHA-256 digest; exclude digest field itself. Define algorithm and cross-runtime fixtures before implementation. Preserve approved records and candidate separation; no restricted source bytes or secrets. Scale by indexed materialised adjacency/projections if profiling warrants.

## Delivery
SCRUM-22 schema and validation; SCRUM-24 exact seed register; SCRUM-37 snapshot implementation and manifest; SCRUM-38 deterministic compare and sandbox; SCRUM-39 decision reassessment; SCRUM-23 THANOS shell. A real Genesis manifest is not created from guessed bibliographic details. Obtain exact original list and verify identifiers/source versions; allow unresolved revisions, never fabricate. Browser acceptance remains SCRUM-21. No paid services or public release without approval.

## Offline-first provider independence
The approved architecture direction is offline first, cloud optional, no mandatory paid service. See SYNCHRONOS-REPLICATION-DESIGN.md for write protocol, provider contract, reconciliation and verification. No independent Neo4j research writes. Local JSON, event journal and manifests are one atomic logical commit; local Git is the authority, not GitHub availability. Remote Git synchronisation is separate. One authorised writer per branch/head, compare-and-swap prevents lost updates. Offline divergent writers produce separate candidates requiring reconciliation and human promotion; no timestamp-based last-writer-wins.

THANOS and Core use a shared, read-only domain contract (not arbitrary Cypher) with snapshot and rules pinned. JSON and Neo4j must return equivalent normalised results; advanced provider-specific analytics are explicitly optional, never a hidden requirement for scientific conclusions. Manual JSON, manual Neo4j and auto modes; auto prefers verified local Neo4j when available and otherwise validated JSON. Explicit Neo4j mode blocks on unavailability or mismatch. No automatic cloud connection or paid upgrade. Never silently switch mid-evaluation; restart or explicitly validate resumability with provenance. Missing/corrupt local evidence blocks rather than fabricates results.

## Non-functional requirements
NFR-001 Offline-first with locally installed dependencies and pinned snapshots.
NFR-002 No mandatory paid service or licence subscription.
NFR-003 Interchangeable JSON and Neo4j providers behind shared domain contract.
NFR-004 No mandatory cloud or remote Git dependency at runtime.
NFR-005 Local ownership of research records, events, evidence and export.
NFR-006 Graceful fallback only to verified equivalent snapshot, explicit failure otherwise.
NFR-007 Rebuild every projection from authoritative records.
NFR-008 Cross-provider scientific result parity for supported domain queries.
NFR-009 Explicit human approval for costs, remote data transfer and provisioning.
NFR-010 Reproducible evaluation pinned to local snapshot, rules and execution provenance.

## Core integration boundary
Core may consume an approved, workload-specific evaluation profile exported from a pinned research snapshot, with provenance and digest. Research recommendations never become executable policy without review and Core integration tests. Core must retain offline ability with validated profile; current Core code and interfaces are unchanged. POC uses synthetic graph fixtures and approved public research metadata only; no corporate data. No external database account, subscription or service provisioned by this amendment.
