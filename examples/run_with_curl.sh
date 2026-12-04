#!/usr/bin/env bash
# Runs the Actor synchronously and prints the dataset as JSON.
# export APIFY_TOKEN=...
set -euo pipefail
curl -s -X POST \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  --data @"$(dirname "$0")/input-fintech-hiring-summary.json" \
  "https://api.apify.com/v2/acts/webdoc~company-hiring-signals/run-sync-get-dataset-items?format=json"
