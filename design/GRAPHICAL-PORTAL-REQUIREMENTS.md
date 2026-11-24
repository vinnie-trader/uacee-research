# Graphical Research Portal — UX requirements v0.3 — Project THANOS
Status: proposed for human review | SCRUM-21 | 24 November 2026
Governance baseline: Genesis v0.2 (PR #1). Research baseline: GENESIS-35, 24 November 2026. This is a requirements specification, not implementation or UX acceptance.

## Design intent
Graphical-first scientific workspace, with original evidence one interaction away. Desktop-first responsive layout; accessible keyboard and text alternatives. Proposed default dark scientific theme, light theme switch desirable subject to review. Identity: UACEE Research & Intelligence Lab; Live Long and Prosper; subtle LTH watermark.

## Information architecture
| View | Main interaction | Jira |
|---|---|---|
| Overview | THANOS timeline explorer, Research DNA graph, status counts, discovery feed and six pillar navigation | SCRUM-21,23 |
| Research Intelligence Library | Search, filter, publication detail and original source | SCRUM-24,25,26 |
| Interactive Knowledge Graph | Select, zoom, pan, reset and trace paper → finding → concept → capability and reverse | SCRUM-27 |
| Research Convergence Dashboard | Contribution flow, overlap matrix, contradictions and gaps | SCRUM-28,29 |
| Evolving Conceptual Architecture | Select components, compare versions, inspect decision evidence | SCRUM-30,31 |
| Experimental Intelligence | Hypothesis, protocol, run evidence, uncertainty and performance comparison | SCRUM-32,33 |
| Learning Academy | Concept paths, source-backed lessons, knowledge checks | SCRUM-34 |

## UX requirements
UX-01 Persistent navigation to all six pillars; overview is landing page.
UX-02 Research DNA graph is integrated with the THANOS timeline centrepiece. Typed nodes and directed edges with explicit provenance; select either end and highlight connected path. Provide detail panel with source locator, relationship rationale, review status and original publication link. Reverse exploration exposes same relationship.
UX-03 Core (blue) and Addendum (teal) are contribution roles; candidate USP (purple accent) is independent differentiation. Allow combined filters and overlap without double-counting; distinguish unclassified, rejected and deferred. Never use colour alone.
UX-04 Evidence maturity EM-0–5, evidence direction, governance disposition and differentiation displayed separately. Distinguish proposed and approved views; no candidate marked validated merely by UI selection.
UX-05 Contribution flow/Sankey or equivalent and heatmap support paper-to-capability drilldown, common/unique findings, contradictions and unknowns. Counts explicitly labelled as mapped records, not strength of evidence.
UX-06 Architecture version explorer shows changes, related ADRs, supporting and opposing evidence, approval state.
UX-07 Research feed shows source, retrieval time, batch status, candidates, duplicates and errors. Live discovery belongs to SCRUM-25; initial prototype must clearly show static fixtures and not simulate live ingestion as real.
UX-08 Experiments show actual/simulated distinction, missing data, sample size, uncertainty and risk gates; no fabricated metrics.
UX-09 Academy supports source-backed learning and knowledge checks; learning progress not scientific evidence.
UX-10 Search/filter/reset, clear empty/loading/error/stale states, visible last updated and dataset version. Preserve meaningful navigation state where practical.
UX-11 Keyboard access, visible focus, accessible labels, non-colour cues and equivalent tabular/text graph access; responsive desktop/tablet/mobile. Test with Playwright and manual keyboard review in implementation.
UX-12 Private preview and approved-data publication boundary; no secret or restricted content in client assets. External links clearly identified.

## Review acceptance scenarios
- Given a sample publication, selecting it highlights linked findings and capabilities and reveals their source and review state; selecting a capability reverses the trace.
- Given a capability classified Core and candidate USP, both filters include it and overall unique count remains one.
- Given contradictory or unreviewed evidence, the view marks it explicitly; unknown is not negative evidence.
- Given no experiment data, show an honest empty state rather than a benchmark score.
- Given a keyboard-only user or narrow viewport, all six pillars and graph-equivalent information are reachable.
- Given a static preview, no live update or validated research claim is implied.
- Human reviews visual prototype, records feedback and explicitly accepts UX scope. Link preview and review evidence; no unapproved merge or publication.

## Delivery boundaries
SCRUM-21 establishes requirements and reviewable prototype; SCRUM-22 defines schema; SCRUM-23 implements portal and CI; subsequent stories implement live data and advanced views. Do not mark implementation or automated tests complete from this document. The existing in-chat prototype is illustrative and has not been independently browser-tested. A reproducible browser preview and user acceptance remain required.

## Research Evolution & Impact Intelligence (cross-cutting)
UX-13 Manual research intake: submit DOI, arXiv ID, URL or permitted document reference, plus relevance note; preview metadata, detect duplicates and versions, queue candidate for review. No automatic acceptance; accept multiple submissions; respect licensing and access controls.
UX-14 Historical timeline and snapshot selector: compare Pre-Genesis (reconstructed only from available dated records; label missing/uncertain evidence), Genesis-35 initial working research corpus (35 identified candidate publications), first critically reviewed research snapshot, subsequent snapshots and latest candidate/approved datasets. Keep software release, publication version and dataset snapshot identifiers distinct. Genesis-35 is the initial working research corpus baseline, distinct from the Genesis governance merge and from scientific approval. Freeze the exact 35 stable work identifiers and known source revisions in a manifest; mark unresolved metadata/revisions explicitly. Do not silently substitute papers.
UX-15 Change explorer: added, excluded/withdrawn/retracted, revised/corrected, restored and reclassified records; show before/after fields, reason, effective date, discovery date, source version, reviewer and affected relationships. Preserve immutable historical snapshots and lineage; no silent replacement or double-counting of versions. Retractions must visibly flag dependent claims, including when viewing historical snapshots with current warnings.
UX-16 Compare two snapshots side-by-side and as a delta heatmap/graph. Show added/removed/changed nodes and edges, counts and denominators, changes in evidence direction, maturity and contribution/differentiation classification. Use stable IDs and versioned aggregation rules. If versions/methods are not comparable, show why rather than misleading deltas. Click any changed cell/edge to inspect the paper version, finding and rationale; retain non-colour cues and accessible table equivalent.
UX-17 Decision impact explorer: traverse changed evidence through findings, concepts, capabilities, hypotheses, experiments, architecture decisions and lessons. Flag dependent decisions as review-required, record impact rationale and severity, distinguish no detected impact from not assessed. Show before/after recommendation and actual approved decision separately. No automatic approval, reversal, or product change; reviewer records retain/revise/revoke/defer and rationale.
UX-18 What-if sandbox: compare hypothetical additions/exclusions/revisions against a pinned snapshot without changing approved knowledge; mark simulation, show inputs, assumptions and resulting descriptive deltas; no invented evidence or scientific confidence. Exclusion is not deletion; restrict destructive removal for legal/privacy cases to authorised process and retain non-sensitive audit metadata as permitted.
UX-19 Reproducibility: snapshot manifest pins source/entity/edge versions, schema and aggregation/analysis version, date, approval state and provenance; audit events record actor/reason and parent snapshot. Persist candidate and approved snapshots separately. Re-render a historical view deterministically; flag missing source access or incompatible methods. Export comparison report with snapshot IDs, filters and impact/review state. 
UX-20 Change monitoring: detect publisher corrections/retractions and new versions during scheduled discovery; queue human assessment; mark affected approved evidence stale/review-required promptly. Metadata-only edits must not be presented as changed scientific conclusions. Show last check, source errors and outstanding impact reviews.

### Evolution acceptance scenarios
- Submit a new DOI or permitted reference; duplicate is linked, distinct paper is queued, no approved snapshot changes until review.
- Compare the pinned Genesis-35 dataset snapshot to a later snapshot: added/removed/revised items and heatmap deltas are traceable to exact versions; if historical evidence is unavailable show a gap, not reconstructed certainty.
- Revise one paper without changing its identity: show the previous and new version; no duplicate support count; changed findings identify downstream decisions.
- Exclude or retract a source: current eligible counts update under the same aggregation rule; prior snapshot remains reproducible and flagged where applicable; impacted decisions enter review queue, never auto-reversed.
- Run a what-if exclusion: approved snapshot/hash remains unchanged; all output labelled hypothetical; reset restores baseline.
- Replay a comparison with same manifests and rules: identical descriptive values; differing aggregation versions display comparability warning.
- Record a human decision review: previous decision retained in history with evidence, date and rationale; current decision changes only through explicit approval.

Delivery: SCRUM-21 captures UX scope; SCRUM-22 defines versioned entities and manifests. Implementation is split into separate feature stories for intake/history, comparison/heatmaps and decision impact. Existing discovery, convergence and architecture stories remain complementary. No scientific impact or decision change is claimed by this specification.

## Baseline naming decision (human direction)
Genesis means the original set of 35 papers, our working research foundation. Agreed dataset ID: GENESIS-35, as of 24 November 2026. Pre-Genesis refers to earlier documented knowledge/corpus states; post-Genesis refers to subsequent additions, exclusions, revisions and review changes. Preserve the initial membership even when a paper is later excluded; compare subsequent snapshots against it. The baseline is not a claim that the 35 papers are verified or scientifically accepted. Manifest creation and verification remain implementation work.

## Project THANOS — timeline-first visual experience
Internal UI/UX codename agreed by human owner. Public identity remains UACEE Research & Intelligence Lab; use original artwork, not Marvel characters, logos or film assets. CHRONOS (proposed temporal engine), NEXUS (change event), REALITY (versioned architectural state), DIVERGENCE (alternative branch), CONVERGENCE (research synthesis) are working terms, not approved scientific constructs.

UX-21 Timeline-first homepage: display 35 individually identifiable research threads converging into GENESIS-35 (24 November 2026), followed by dated research events and current research/decision state. Candidate baseline visibly labelled; do not imply all 35 have approved findings. Use source records, not decorative invented mappings. Make six pillars accessible from timeline and navigation.

UX-22 Scientific gemstone nodes: original geometric symbols for research principles/capabilities derived from reviewed or explicitly proposed mappings. Initial examples validity, correctness, statistics, reproducibility, risk and governance are illustrative, not a fixed six-principle scientific taxonomy. Select a node to reveal supporting and contradicting publications, contribution role, maturity, differentiation and review status. No colour-only meaning.

UX-23 Timeline branching: select a NEXUS event or create an isolated what-if branch from a pinned snapshot. Show additions, exclusions, revisions, corrections and retractions with before/after graphs, delta heatmaps and downstream decision impacts. Distinguish recorded history, candidate proposals, approved states and hypothetical scenarios using explicit labels and line styles. Support multiple branches; preserve parent snapshot and event ordering. No automatic promotion or destructive pruning.

UX-24 Reality comparison and restoration: inspect two versioned architectural states and their source evidence, distinguish proposed recommendations from approved decisions. Restore sandbox to starting snapshot without modifying repository or approved state. A real restoration is a new auditable event requiring review; never suppress current retraction warnings or erase intervening knowledge. Show unknown/unassessed impact rather than invented confidence.

UX-25 Visual interaction and accessibility: proposed dark scientific theme with luminous gold baseline, restrained branch accents, original gem geometry, optional light theme; keyboard traversal, accessible timeline list/table, reduced-motion mode, zoom/pan/reset and responsive layout. Animation communicates actual transitions only and must not imply ingestion or inference that has not occurred. Static fixtures clearly marked.

UX-26 Timeline evidence inspector: selecting any paper/thread, event, branch, gemstone or architecture node reveals versioned lineage, source links, affected findings/edges, delta calculation inputs and review action; links to relevant pillar. Candidate branches never become current approved reality without explicit human decision. Preserve history and show approval/rejection rationale.

### THANOS acceptance scenarios
- Given the GENESIS-35 manifest, render exactly its 35 distinct original work IDs; selecting a thread shows identity, version and review state; missing mappings are labelled unknown.
- Given a hypothetical exclusion, branch from selected snapshot; show changed eligible counts, affected evidence and decisions where known; baseline hash stays unchanged.
- Given a corrected or retracted publication, flag dependent findings/decisions, preserve history, and display current warning even in historical view.
- Given two alternatives, compare delta heatmaps and architecture with pinned aggregation rules; incompatible or missing evidence is explicitly flagged.
- Given a sandbox reset, return to parent state without creating an approved research decision; real restoration records a new event and human review.
- Given reduced motion or keyboard-only navigation, all timeline evidence and branch actions are accessible without animation or colour dependence.
- Given a static prototype, no claim of live ingestion or validated scientific impact is shown. Human UX review and reproducible browser evidence remain required.

Delivery mapping: SCRUM-21 UX and prototype review; SCRUM-22 temporal schema/lineage; SCRUM-23 portal shell; SCRUM-27–29 graph and heatmaps; SCRUM-37–39 snapshots, branching comparisons and decision impact. No new engine implementation, public branding approval or scientific validation implied.
