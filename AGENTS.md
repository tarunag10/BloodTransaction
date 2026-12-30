# Agent instructions

Use Blood 0.0.26; read upstream skills/blood/SKILL.md. Inspect existing functions with blood map --sig and blood pkg search before adding helpers. Core domain code must remain Blood.
Run blood check, blood lint, blood test --engine vm, blood test --engine native and blood build. Do not claim a pass you did not observe. Never use real client documents in fixtures. Retain explicit provenance and fail closed for ambiguous identities. Label heuristic or unimplemented features; benchmark against baselines before making speed claims.
