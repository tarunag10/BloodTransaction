# BloodTransaction

Transaction engineering with dependency-aware deliverables and closing-readiness screening.

An independent experimental CodeCounsel engineering tool written in [Blood](https://github.com/anomalyco/blood). No LLM, external API, database or network connection is required for analysis.

## Implemented in v0.1.0
- Explicit deliverable dependency graph
- Transitive completion checking
- Blocked/pending/cleared statuses with unmet prerequisite IDs
- Unresolved dependencies and invalid identity diagnostics
- Fail-closed readiness for missing, incomplete or cyclic prerequisites

## Implemented in v0.2.0

Delivery dependency graph, completion gating, conditions and signature evidence-reference checks, currency-separated integer minor-unit funds reconciliation.

Every tool now provides local MCP stdio transport using upstream Blood MCP packages, with two available tools: `analyze` and `advanced`.

Supply deliverables, conditions, signatures and funds records. Missing evidence references block required entries; no currency conversion or payment occurs.

```sh
blood pkg fetch
blood build -o bloodtransaction
./bloodtransaction advanced examples/advanced.json
./bloodtransaction mcp
```

MCP client configuration (set the path to your built binary):

```json
{"mcpServers": {"bloodtransaction": {"command": "/absolute/path/bloodtransaction", "args": ["mcp"]}}}
```

Both MCP tools accept one `payload` field containing a JSON-encoded domain input. The resulting text is JSON. See `examples/input.json` and `examples/advanced.json`; use the matching golden reports to verify output.

**Scope:** Evidence strings are references supplied by the caller, not independent verification. No signing or actual transaction execution; zero funds entries means no supplied reconciliation requirement.

The same binary supports the original v0.1.0 `analyze` input and output unchanged.

## Quick start

Install Blood 0.0.26 and Clang 16+ using the official upstream instructions. The manifest pins the compiler. Then:

```sh
blood check
blood lint
blood test --engine vm
blood test --engine native
blood build -o bloodtransaction
./bloodtransaction analyze examples/input.json
bash scripts/smoke.sh ./bloodtransaction
```

The command reads a caller-supplied UTF-8 JSON file (maximum 1 MiB; regular file, no final-component symlink) and writes a versioned JSON report. The engine limits each top-level record collection to 256 records and reports excess as an input-limit diagnostic. Invalid arguments return 2; invalid input or I/O fails. A report can contain diagnostics even when the command succeeds. Check all diagnostics before relying on results. 

## API

`analyze(Input) -> Report` is the pure Blood engine. `run_json(str)` decodes the input and encodes the report. The public structs in `src/model.blood` define the field names and types. See [input example](examples/input.json) and [architecture](docs/ARCHITECTURE.md).

## Limitations

This is an early preview, not a production legal decision system. Inputs are explicitly structured records or the documented limited extraction inputs; the tool does not infer legal meaning. No performance improvement has been claimed or measured. The Blood compiler is pre-alpha; do not use its unaudited cryptography or TLS in production. Use synthetic or authorised local files; do not commit client material.

## Roadmap
- [ ] Conditions precedent with verified evidence
- [ ] Signature matrix and execution status
- [ ] Funds-flow reconciliation in integer minor units
- [ ] Versioned closing snapshots and completion bible

## License

MIT. See [LICENSE](LICENSE). This is an independent project, not affiliated with Anomaly.

## Dependency graph export

Run `./bloodtransaction graph examples/input.json > graph.dot` to export the explicit dependency graph. Render it with Graphviz (for example, `dot -Tsvg graph.dot -o graph.svg`). Graph outputs are based on the supplied references, including unresolved edges; consult the JSON diagnostic report.
