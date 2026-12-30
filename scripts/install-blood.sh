#!/usr/bin/env bash
set -euo pipefail
version=0.0.26
case "$(uname -sm)" in
  "Linux x86_64") platform=linux-x86_64 ;;
  "Linux aarch64") platform=linux-arm64 ;;
  "Darwin arm64") platform=macos-arm64 ;;
  *) echo "Unsupported platform" >&2; exit 1 ;;
esac
archive="blood-$version-$platform.tar.gz"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
url="https://github.com/anomalyco/blood/releases/download/v$version"
curl --fail --silent --show-error --location "$url/$archive" -o "$tmp/$archive"
case "$platform" in
  linux-x86_64) checksum=48d8559540831112ae35d5699db990eec5176566eee8e3ac29505fd34e62c1e6 ;;
  linux-arm64) checksum=5dfb7513c951b806aa32caf6c2bfedefd07e509571634624f5f27062ad219870 ;;
  macos-arm64) checksum=d057a989731a975d68da322a5cee546b72dff5a0553ae9a7df0bf3cdbe2bf028 ;;
esac
(cd "$tmp"; printf '%s  %s\n' "$checksum" "$archive" > expected.sha256; if command -v sha256sum >/dev/null; then sha256sum -c expected.sha256; else shasum -a 256 -c expected.sha256; fi)
dest="${BLOOD_INSTALL_DIR:-$HOME/.local/blood-$version}"
mkdir -p "$(dirname "$dest")"
if [[ -e "$dest" ]]; then echo "Refusing to overwrite $dest" >&2; exit 1; fi
mkdir "$tmp/extracted"
tar -xzf "$tmp/$archive" -C "$tmp/extracted"
test -x "$tmp/extracted/blood"
test -s "$tmp/extracted/std-store/sysroot.k2"
mv "$tmp/extracted" "$dest"
"$dest/blood" --version
if [[ -n "${GITHUB_PATH:-}" ]]; then printf '%s\n' "$dest" >> "$GITHUB_PATH"; else printf 'Add %s to PATH\n' "$dest"; fi
