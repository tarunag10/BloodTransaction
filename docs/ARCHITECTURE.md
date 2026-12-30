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
