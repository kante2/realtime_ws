#!/usr/bin/env bash
set -euo pipefail

IMG_NAME="realtime-data:20.04-cuda11.8"
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"

docker build -t "${IMG_NAME}" "${SCRIPT_DIR}"
echo "✅ Built image: ${IMG_NAME}"
