#!/usr/bin/env bash
set -Eeuo pipefail

# Keep Manager and future pip installs in the same persistent Python environment.
# No package installs or updates at boot; provisioning is explicit.
test -x /opt/comfy-env/bin/python
/opt/comfy-env/bin/python -c 'import importlib.metadata; importlib.metadata.version("comfyui-manager")'
export PATH="/opt/comfy-env/bin:$PATH"
export COMFYUI_EXTRA_ARGS="${COMFYUI_EXTRA_ARGS:-} --enable-manager --enable-manager-legacy-ui"
exec /usr/local/bin/h3-entrypoint
