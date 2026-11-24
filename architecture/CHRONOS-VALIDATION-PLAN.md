# CHRONOS validation plan v0.2
Design acceptance scenarios; not executed tests.

| ID | Scenario | Expected |
|---|---|---|
| CH-01 | Schema rejects missing mandatory fields or unknown enum | Structural error with record path |
| CH-02 | Edge points to nonexistent revision | Semantic rejection |
| CH-03 | Two revisions of one publication | One unique eligible work in snapshot |
| CH-04 | Duplicate work in Genesis or membership differs from frozen list | Reject snapshot |
| CH-05 | Unknown historical source revision | Explicit unresolved state, no invented revision |
| CH-06 | Retraction discovered after original snapshot | Historical view unchanged; current warning and review flag |
| CH-07 | Branch from approved snapshot and exclude work | Candidate delta, approved digest unchanged |
| CH-08 | Same manifest and rules replayed | Identical descriptive values |
| CH-09 | Compare differing rules | Incompatibility warning, no misleading delta |
| CH-10 | Invalid parent or cyclic lineage | Reject |
| CH-11 | Promotion without approval bound to digest | Reject |
| CH-12 | Evidence changed for dependent ADR | Flag for review, retain actual decision |
| CH-13 | Metadata-only correction | No claimed scientific finding change |
| CH-14 | Simulated experiment | Explicit simulated label, never counted as actual inference |
| CH-15 | Restored source | New event, prior history and warnings retained |
| CH-16 | Private candidate/secret/restricted content in public projection | Reject publication |
| CH-17 | Multiple evidence paths to same capability | No double-counting; cycle-safe traversal |
| CH-18 | Date of source precedes observation | Known-at-time view excludes later discovery |

Implementation must include positive and negative fixture tests, deterministic hashes, semantic checks and traceable CI results. No acceptance inferred from this document.

## Offline and provider integrity acceptance
| ID | Scenario | Expected |
|---|---|---|
| CH-19 | Offline with preinstalled dependencies | Local JSON reads and profile export without network |
| CH-20 | Same pinned fixture in both providers | Equivalent normalised domain results |
| CH-21 | Neo4j offline during commits | Durable journal; JSON serves validated latest snapshot |
| CH-22 | Reconnect | Automatic causal catch-up before eligibility |
| CH-23 | Duplicate replay | No duplicated entities or counts |
| CH-24 | Crash before authoritative ref publication | No partial snapshot visible |
| CH-25 | Interrupted graph transaction or checkpoint | Atomic application or safe retry |
| CH-26 | Missing event or divergent parent | Quarantine and reconcile or rebuild |
| CH-27 | Graph tampering with unchanged manifest metadata | Independent projection digest detects mismatch |
| CH-28 | Stale Neo4j in auto mode | Verified JSON for exact snapshot |
| CH-29 | Stale Neo4j in explicit mode | Block with reason |
| CH-30 | Neither provider valid | Fail closed |
| CH-31 | Interrupted rebuild | No partial projection exposed |
| CH-32 | Rebuild from authoritative commit | Same projection digest and results |
| CH-33 | Provider fails during scientific run | No silent switch; restart or validated resume |
| CH-34 | Concurrent writers | CAS rejects stale parent; preserve candidate for review |
| CH-35 | Cloud disabled or free tier removed | Local operation; no paid upgrade or remote transfer |
| CH-36 | Historical snapshot after retraction | Preserve history; current known warning and offline freshness label |
| CH-37 | Unauthorised graph write or changed rules | Invalidate eligibility and reverify |
| CH-38 | Core receives unapproved or mismatched profile | Reject; pin approved profile digest |

Real local Neo4j integration required, not mock-only. Record versions, fixture digest, network conditions, results, latency and resources; agree performance targets after baseline. All scenarios unexecuted.
