# Changelog

## 1.0.0

- Toolchain upgraded from Blood 0.0.26 to 0.0.28 (package.lock refreshed to the v0.0.28 pins; no code changes required).
- CI install script pins the checksum-verified 0.0.28 archives; macOS verification timeout raised to absorb runner queue latency.
- Docs/README/AGENTS updated to 0.0.28; Dependabot config added for GitHub Actions.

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
