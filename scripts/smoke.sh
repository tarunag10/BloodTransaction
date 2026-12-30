#!/usr/bin/env bash
set -euo pipefail
binary="${1:?provide the compiled CLI path}"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
"$binary" --help > "$tmp/help"
"$binary" analyze examples/input.json > "$tmp/report.json"
diff -u examples/expected.json "$tmp/report.json"
"$binary" analyze examples/input.json > "$tmp/repeated.json"
cmp "$tmp/report.json" "$tmp/repeated.json"
if "$binary" unsupported > /dev/null 2>&1; then echo "invalid CLI accepted" >&2; exit 1; fi
printf 'not JSON' > "$tmp/bad.json"
if "$binary" analyze "$tmp/bad.json" > /dev/null 2>&1; then echo "invalid JSON accepted" >&2; exit 1; fi
if "$binary" analyze "$tmp/nonexistent" > /dev/null 2>&1; then echo "missing file accepted" >&2; exit 1; fi
ln -s "$PWD/examples/input.json" "$tmp/link.json"
if "$binary" analyze "$tmp/link.json" > /dev/null 2>&1; then echo "symlink accepted" >&2; exit 1; fi
dd if=/dev/zero of="$tmp/large.json" bs=1048577 count=1 2>/dev/null
if "$binary" analyze "$tmp/large.json" > /dev/null 2>&1; then echo "oversized file accepted" >&2; exit 1; fi
echo "CLI smoke checks passed"
