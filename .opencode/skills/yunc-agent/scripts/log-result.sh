#!/usr/bin/env bash
# log-result.sh — Append a structured result to yunc-log.tsv

set -euo pipefail

LOG_FILE="${1:-yunc-log.tsv}"
PHASE="${2:-unknown}"
ITERATION="${3:-0}"
COMMIT="${4:-}" 
METRIC="${5:-0}"
DELTA="${6:-0}"
STATUS="${7:-unknown}"
DESCRIPTION="${8:-}"

# Create log file with header if it doesn't exist
if [ ! -f "$LOG_FILE" ]; then
    printf "timestamp\tphase\titeration\tcommit\tmetric\tdelta\tstatus\tdescription\n" > "$LOG_FILE"
fi

TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ" 2>/dev/null || date -u +"%Y-%m-%dT%H:%M:%SZ")
printf "%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n" "$TIMESTAMP" "$PHASE" "$ITERATION" "$COMMIT" "$METRIC" "$DELTA" "$STATUS" "$DESCRIPTION" >> "$LOG_FILE"

echo "Logged: $PHASE iteration $ITERATION → $STATUS"
