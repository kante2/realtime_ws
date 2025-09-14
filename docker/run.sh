#!/usr/bin/env bash
set -euo pipefail

IMG_NAME="realtime-data:20.04-cuda11.8"
CONTAINER_NAME="realtime_data"
# docker/의 상위 폴더(= realtime_data_ws)를 /work로 마운트
WORKSPACE_DIR="$(cd "$(dirname "$0")/.." && pwd)"

docker run -it --rm \
  --name "${CONTAINER_NAME}" \
  --hostname "${CONTAINER_NAME}" \
  --gpus all \
  -e NVIDIA_VISIBLE_DEVICES=all \
  -e NVIDIA_DRIVER_CAPABILITIES=compute,utility \
  -e TZ=Asia/Seoul \
  -v "${WORKSPACE_DIR}:/work" \
  -v /etc/passwd:/etc/passwd:ro \
  -v /etc/group:/etc/group:ro \
  -u "$(id -u)":"$(id -g)" \
  "${IMG_NAME}" bash
