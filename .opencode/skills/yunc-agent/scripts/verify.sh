#!/usr/bin/env bash
# verify.sh — Run verification command and capture result

set -euo pipefail

VERIFY_CMD="${1:-}"
LOG_FILE="${2:-yunc-log.tsv}"
PHASE="${3:-unknown}"
ITERATION="${4:-0}"
DESCRIPTION="${5:-}"

if [ -z "$VERIFY_CMD" ]; then
    echo "Error: No verify command provided" >&2
    exit 1
fi

# Run verify command, capture output and exit code
OUTPUT=$(eval "$VERIFY_CMD" 2>&1) || EXIT_CODE=$?
EXIT_CODE=${EXIT_CODE:-0}

# Try to extract a metric (number) from the output
METRIC=$(echo "$OUTPUT" | grep -oP '\d+(\.\d+)?' | tail -n 1 || echo "0")

# Determine status
if [ "$EXIT_CODE" -eq 0 ]; then
    STATUS="pass"
else
    STATUS="fail"
fi

# Log result (append to TSV)
TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ" 2>/dev/null || date -u +"%Y-%m-%dT%H:%M:%SZ")
printf "%s\t%s\t%s\t%s\t%s\t%s\t%s\n" "$TIMESTAMP" "$PHASE" "$ITERATION" "-" "$METRIC" "$STATUS" "$DESCRIPTION" >> "$LOG_FILE"

echo "---"
echo "phase: $PHASE"
echo "iteration: $ITERATION"
echo "exit_code: $EXIT_CODE"
echo "metric: $METRIC"
echo "status: $STATUS"
echo "output:"
echo "$OUTPUT"
echo "---"

exit "$EXIT_CODE"
