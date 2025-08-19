#!/usr/bin/env bash
set -euo pipefail

# Usage: ./check_openai_keys.sh /path/to/keys.txt
# Outputs CSV to stdout and /workspace/key_check_results.csv: index,key_hash8,status

KEYS_FILE="${1:-/workspace/keys.txt}"
API_URL="${OPENAI_API_URL:-https://api.openai.com/v1/models}"

if [[ ! -f "$KEYS_FILE" ]]; then
  echo "Keys file not found: $KEYS_FILE" >&2
  exit 1
fi

index=0
OUT_FILE=/workspace/key_check_results.csv
echo "index,key_hash8,status" > "$OUT_FILE"
echo "index,key_hash8,status"
# Extract tokens that look like OpenAI keys from the file, one per line
while IFS= read -r key; do
  [[ -z "$key" ]] && continue
  (( index++ ))

  # Derive a safe identifier that doesn't leak the key
  key_hash8=$(printf %s "$key" | sha256sum | awk '{print $1}' | cut -c1-8)

  http_code=$(curl -sS -o /dev/null -w "%{http_code}" \
    --max-time 8 --connect-timeout 4 --retry 0 \
    -H "Authorization: Bearer $key" \
    -H "Content-Type: application/json" \
    "$API_URL") || http_code="000"

  case "$http_code" in
    200) status="OK";;
    401) status="UNAUTHORIZED";;
    403) status="FORBIDDEN";;
    429) status="RATE_LIMITED";;
    5**) status="SERVER_ERROR";;
    000) status="NETWORK_ERROR";;
    *) status="HTTP_${http_code}";;
  esac

  echo "$index,$key_hash8,$status" | tee -a "$OUT_FILE"
  sleep 0.2
done < <(grep -oE 'sk-[A-Za-z0-9]+' "$KEYS_FILE")

