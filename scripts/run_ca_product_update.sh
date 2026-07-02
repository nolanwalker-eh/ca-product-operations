#!/bin/bash
# Weekly CA Product Update runner — invoked by launchd (com.nolanwalker.ca-product-update).
# Pulls credentials from GCP Secret Manager (project cursor-project-479518) and
# runs update_ca_product_update.py to create the dated Confluence page + Slack DM.
set -euo pipefail

cd "$(dirname "$0")/.."

export PATH="/opt/homebrew/share/google-cloud-sdk/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:$PATH"

# Fix SSL cert verification on macOS by using certifi
export CERTIFI_PATH=$(python3 -c "import certifi; print(certifi.where())")
export SSL_CERT_FILE="$CERTIFI_PATH"
export REQUESTS_CA_BUNDLE="$CERTIFI_PATH"

ATLASSIAN_TOKEN=$(gcloud secrets versions access latest --secret=atlassian-token --project=cursor-project-479518)
SLACK_TOKEN=$(gcloud secrets versions access latest --secret=slack-access-token --project=cursor-project-479518)
SLACK_COOKIE_D=$(gcloud secrets versions access latest --secret=slack-cookie-d --project=cursor-project-479518)

python3 scripts/update_ca_product_update.py \
  --atlassian-email nolan.walker@employmenthero.com \
  --atlassian-token "$ATLASSIAN_TOKEN" \
  --slack-token "$SLACK_TOKEN" \
  --slack-cookie-d "$SLACK_COOKIE_D"
