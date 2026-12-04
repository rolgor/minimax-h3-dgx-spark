#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
case "${1:-}" in
  render)
    base=local/minimax-h3-comfyui:update-20261113-160320-741905-v0.45.0
    digest=sha256:5efff0ecf957f601eeb5f07c21323e7e46f2e719849d9a43d6852e84c69d02ba
    image=local/minimax-h3-comfyui:20261204-v0.47.0
    ;;
  music)
    base=html5-musik-modul:local
    digest=sha256:a062517c57a67c3e5f4360ff5527fc80a6fb6848c0f11eedb3cab1d3095f1d8e
    image=html5-musik-modul:20261204-v0.47.0
    ;;
  *) printf 'Aufruf: %s render|music\n' "$0" >&2; exit 2 ;;
esac
test "$(docker image inspect --format '{{.Id}}' "$base")" = "$digest"
docker build --target "$1" --build-arg "FLAVOR=$1" --build-arg "LEGACY_IMAGE=$base" --progress plain --tag "$image" .
