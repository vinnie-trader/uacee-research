# SYNCHRONOS — replication design v0.1
Proposed design authorised for PR #3 amendment; no merge or implementation approval implied.

## Authority and atomic commit
Local Git-versioned JSON is the only authoritative research write path. A validated logical transaction contains immutable entity revisions, NEXUS event, snapshot manifest and expected parent. Stage together; publish through atomic compare-and-swap of the authoritative branch ref; readers consume committed trees, not mutable working files. Serialise writers; reject concurrent head changes and require explicit candidate reconciliation. A committed event is the durable outbox; no independent queue write can be lost between commit and replication. GitHub sync is separate and optional at runtime. Back up local repository and permitted evidence; no automatic merge of divergent approved heads.

## Provider contract
Domain operations: getPublication, getRelationships, analyseImpact, compareSnapshots, getSnapshotDigest, healthCheck. Every scientific read pins snapshot ID, manifest digest, schema/aggregation version and relevant correction-warning cutoff; return provider identity and provenance, explicit unsupported/missing/stale errors. JSON traversal and parameterised Cypher must share eligibility, direction, distinct-work counting, deterministic order, cycle handling and normalisation. Keep analytics not covered by parity contract optional. Core pins evaluation profile and provider throughout execution; no silent mid-run failover. Manual JSON, manual Neo4j, auto (verified local Neo4j else verified JSON). Optional cloud provider disabled by default, no paid dependency or automatic remote transfer.

## Replication lifecycle
On startup, committed change, reconnect and periodic reconciliation, discover authoritative committed snapshots/events. Persist per-provider checkpoint (branch, last applied event, manifest digest, projection rule version) and report pending count; branch sequence and parent chain checked, never assume global ordering across divergent branches. Replay events in causal order with stable event ID and revision IDs. Apply graph changes and applied-event marker atomically in Neo4j transaction; uniqueness constraints, idempotent upserts, no deletion of historical revisions. For large imports stage isolated projection namespace; expose only after verification and atomic active pointer change. Retry transient failures with bounded backoff; quarantine invalid events, gaps and mismatched parents. A crash before checkpoint update is safe because replay checks committed event markers. JSON graph reads committed authoritative snapshot directly, not a separately writable replica.

## Integrity and eligibility
Verify authoritative manifest and referenced entity content; compute canonical projection digest independently from actual normalised Neo4j nodes/edges and properties required by contract, not copied metadata. Pin canonicalisation and projection versions, stable order, numeric/null semantics, SHA-256. Compare manifest digest, computed projection digest, schema/rules, lineage and required warning state. Counts alone insufficient. Mark provider verified only for exact immutable snapshot and required warning cutoff; invalidate eligibility on failed reconciliation, changed projection, or untrusted writes. Use controlled write access and transactional read boundaries to prevent verification/read races; periodic full audit and explicit revalidation after outage. Older verified snapshots may be served only when explicitly requested, labelled historical with available current warnings. If warning freshness cannot be established offline, disclose last local knowledge date; no claim of current completeness.

## Recovery
If unavailable, retain committed events; JSON continues if requested local snapshot validates. Reconnection triggers automatic catch-up; if checkpoint absent, lineage diverged or digest mismatch, quarantine projection, rebuild from pinned authoritative commit, verify and publish pointer. Never copy graph data back over authority. Interrupted rebuild leaves previous verified projection intact or unavailable; never exposes partial state. If neither provider has validated requested data, fail closed. Monitor last success, lag, errors, retry state, verified snapshot and provider choice; retain audit without secrets.

## Requirements
SYNC-001 single authoritative write path.
SYNC-002 durable commit-linked event journal.
SYNC-003 automatic replication of committed changes to available approved providers.
SYNC-004 offline event retention.
SYNC-005 automatic reconnect reconciliation.
SYNC-006 idempotent replay.
SYNC-007 independently computed snapshot/projection integrity verification.
SYNC-008 stale/mismatched provider isolation.
SYNC-009 full reconstruction from authoritative records.
SYNC-010 normalised domain query parity.
SYNC-011 auditable replication and provider selection history.
SYNC-012 interrupted replication recovery.

## POC and exit gate
JSON first; local Neo4j Community optional POC with same synthetic versioned fixture and actual database integration (not mock-only). Compare forward/reverse queries, changes, retractions, offline/reconnect, duplicate replay, interrupted transaction, corrupted graph and rebuild. Record exact versions, machine resources, latency and results; no invented thresholds or measurements. Demonstrate offline operation with preinstalled dependencies and local snapshots, no remote requests. Agree performance targets after baseline measurement; correctness/parity and integrity tests must pass before provider is eligible. No cloud provisioning, public release or paid services without explicit approval. SYNCHRONOS remains an internal module, not separately deployed service.
