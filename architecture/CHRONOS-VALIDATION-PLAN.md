# CHRONOS validation plan v0.1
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
