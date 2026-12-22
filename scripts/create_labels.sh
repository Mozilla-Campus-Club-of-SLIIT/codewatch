#!/usr/bin/env bash
# Create the project labels using the GitHub CLI (gh). Run once, as a maintainer.
# Usage: bash scripts/create_labels.sh Mozilla-Campus-Club-of-SLIIT/codewatch
set -euo pipefail
REPO="${1:?Usage: $0 <owner/repo>}"

create() { gh label create "$1" --color "$2" --description "$3" --repo "$REPO" --force; }

create "phase-1" "0e8a16" "Baseline MVP"
create "phase-2" "1d76db" "Perplexity layer"
create "phase-3" "5319e7" "Domain-tune"
create "squad:data" "fbca04" "Datasets and features"
create "squad:model" "d93f0b" "Classifier, evaluation, scoring"
create "area:cli" "0052cc" "CLI, packaging, CI (Dev team friendly)"
create "area:docs" "c5def5" "Documentation"
create "good-first-issue" "7057ff" "Good for newcomers"
create "help-wanted" "008672" "Open for anyone to claim"
create "needs-decision" "e99695" "Waiting on a team decision"
create "blocked" "b60205" "Blocked by another issue"
