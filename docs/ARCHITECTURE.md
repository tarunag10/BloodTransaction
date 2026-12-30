# Architecture

- `src/model.blood`: typed JSON input, domain records and result contract.
- `src/engine.blood`: pure deterministic domain calculations; no host services.
- `src/main.blood`: bounded file intake, parsing, CLI and serialisation.
- `src/*_tests.blood`: unit, edge-case and JSON interface tests.
- `examples/input.json`: synthetic end-to-end fixture.

Report schema version is 1. Keep stable identifiers; array order is input order and deterministic. The engine never modifies a document, contacts a remote service, makes a legal determination or executes a transaction. Findings report observable or explicitly supplied facts. Exact matches are not evidence of substantive correctness.

The initial algorithms favour simple auditable comparisons. Pairwise scans and reachability loops can cost quadratic or greater time; measure and improve against real workloads before increasing input limits. No hidden shared repository dependency. Domain adapters should be separate from the pure engine.

## Planned extensions
- Conditions precedent with verified evidence
- Signature matrix and execution status
- Funds-flow reconciliation in integer minor units
- Versioned closing snapshots and completion bible

## v0.2 API

- `advanced`: Delivery dependency graph, completion gating, conditions and signature evidence-reference checks, currency-separated integer minor-unit funds reconciliation.
- `mcp`: local stdio; no network server, no tool-side file access, no credentials.
- `package.lock`: release-pinned Blood library sources.

Evidence strings are references supplied by the caller, not independent verification. No signing or actual transaction execution; zero funds entries means no supplied reconciliation requirement.

## v0.3 architecture

Multi-scenario closing simulation, distinct required role approvers, checked closing readiness and local ZIP closing-bundle export with SHA-256 manifest and required document/evidence file mapping. `python scripts/closing_bundle.py --help`.

Not a signing, payment or closing service. Supplied evidence and roles are not authenticated; hash manifest is not signed. A candidate-ready scenario must be independently reviewed. The archive does not effect completion.
