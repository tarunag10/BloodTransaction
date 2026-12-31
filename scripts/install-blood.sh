#!/usr/bin/env bash
set -euo pipefail
version=0.0.28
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
  linux-x86_64) checksum=6722f48ec0407017595c0539682077132385607710f1657e3766884a6483365b ;;
  linux-arm64) checksum=657610f36a2c0b04148a651f2f1308f58ef304e11f2991a4b7e0ad2207db1bce ;;
  macos-arm64) checksum=67037f4b13d6e8eacfd9f320dac2a02f9f6fe393263bed06d02ba281db2d9ee1 ;;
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
