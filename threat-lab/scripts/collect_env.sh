#!/usr/bin/env bash
set -euo pipefail
echo "=== Containers ==="
docker compose ps
echo "=== Listening Host Sockets ==="
ss -tulpn | grep -E '8080|8000|5432' || true
echo "=== API Runtime User ==="
docker compose exec -T api id
echo "=== HTTP Headers (Nginx 8080) ==="
curl -sI http://127.0.0.1:8080/health
