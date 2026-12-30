# Changelog

## 0.3.0

Multi-scenario closing simulation, distinct required role approvers, checked closing readiness and local ZIP closing-bundle export with SHA-256 manifest and required document/evidence file mapping. `python scripts/closing_bundle.py --help`.

- Native and WASI pro entry; local browser interface; SDK and MCP parity.
- Synthetic workflow regression tests, explicit fail-closed bounds and comparative benchmark harness.


## 0.2.0

- Delivery dependency graph, completion gating, conditions and signature evidence-reference checks, currency-separated integer minor-unit funds reconciliation.
- Added native MCP stdio, advanced JSON command, fixtures and protocol smoke tests.

## 0.1.0 - initial preview

- Explicit deliverable dependency graph
- Transitive completion checking
- Blocked/pending/cleared statuses with unmet prerequisite IDs
- Unresolved dependencies and invalid identity diagnostics
- Fail-closed readiness for missing, incomplete or cyclic prerequisites
