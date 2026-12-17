#!/bin/sh
# Post-deploy check: BASE_URL=http://<repo>.app-<repo>.svc.cluster.local ./smoke.sh
set -eu
: "${BASE_URL:?BASE_URL is required}"
curl -fsS --retry 10 --retry-delay 3 --retry-connrefused --max-time 10 "$BASE_URL/healthz" >/dev/null
echo "smoke ok: $BASE_URL"
