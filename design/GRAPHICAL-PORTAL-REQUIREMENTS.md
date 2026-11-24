# Graphical Research Portal — UX requirements v0.1
Status: proposed for human review | SCRUM-21 | 24 November 2026
Baseline: Genesis v0.2 (PR #1). This is a requirements specification, not implementation or UX acceptance.

## Design intent
Graphical-first scientific workspace, with original evidence one interaction away. Desktop-first responsive layout; accessible keyboard and text alternatives. Proposed default dark scientific theme, light theme switch desirable subject to review. Identity: UACEE Research & Intelligence Lab; Live Long and Prosper; subtle LTH watermark.

## Information architecture
| View | Main interaction | Jira |
|---|---|---|
| Overview | Research DNA graph, status counts, discovery feed and six pillar navigation | SCRUM-21,23 |
| Research Intelligence Library | Search, filter, publication detail and original source | SCRUM-24,25,26 |
| Interactive Knowledge Graph | Select, zoom, pan, reset and trace paper → finding → concept → capability and reverse | SCRUM-27 |
| Research Convergence Dashboard | Contribution flow, overlap matrix, contradictions and gaps | SCRUM-28,29 |
| Evolving Conceptual Architecture | Select components, compare versions, inspect decision evidence | SCRUM-30,31 |
| Experimental Intelligence | Hypothesis, protocol, run evidence, uncertainty and performance comparison | SCRUM-32,33 |
| Learning Academy | Concept paths, source-backed lessons, knowledge checks | SCRUM-34 |

## UX requirements
UX-01 Persistent navigation to all six pillars; overview is landing page.
UX-02 Research DNA graph is the centrepiece. Typed nodes and directed edges with explicit provenance; select either end and highlight connected path. Provide detail panel with source locator, relationship rationale, review status and original publication link. Reverse exploration exposes same relationship.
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
