#!/usr/bin/env bash
# Record a run of the whole pipeline from a clean data directory. The milestone completion
# report, docs/milestones/vertical-slice-completion.md, cites this transcript.
#
# Usage: scripts/reproduction-transcript.sh RUN_DIR > docs/milestones/vertical-slice-reproduction.txt
#
# RUN_DIR must not exist. The store is RUN_DIR/data. A shim named claude comes first on PATH
# and logs each model call. In R1 it passes each call to the real claude. In R2 it refuses each
# call, so a count of zero shows that the restart made no model call.
set -uo pipefail

work=${1:?usage: $0 RUN_DIR}
[ -e "$work" ] && { echo "$work exists. The run needs a clean directory." >&2; exit 2; }
mkdir -p "$work"
work=$(cd "$work" && pwd)
repo=$(cd "$(dirname "$0")/.." && pwd)
cd "$repo"
python=.venv/bin/python
calls="$work/model-calls.log"
real_claude=$(command -v claude)
store="$work/data"

mkdir -p "$work/bin"
cat > "$work/bin/claude" <<EOF
#!/bin/sh
# One line per call. A refused call counts even when it is only the version check, because a
# stage checks the version only when it needs the model.
if [ -f "$work/refuse" ]; then
  echo "refused" >> "$calls"
  echo "model call refused by the reproduction transcript" >&2
  exit 1
fi
[ "\$1" = "--version" ] || echo "called" >> "$calls"
exec "$real_claude" "\$@"
EOF
chmod +x "$work/bin/claude"
export PATH="$work/bin:$PATH"
: > "$calls"

hide() { sed -e "s|$work|\$RUN|g" -e "s|$HOME|~|g"; }
run() {
  printf '\n$ %s\n' "$*" | hide
  "$@" 2>&1 | hide
  local status=${PIPESTATUS[0]}
  printf '[exit %s]\n' "$status"
  return "$status"
}
section() { printf '\n\n== %s\n' "$*"; }
listing() {
  if [ -d "$1/artifacts" ]; then "$python" scripts/transcript_store.py listing "$1"; fi
}
model_calls() { printf 'model calls in this section: %s\n' "$(wc -l < "$calls" | tr -d ' ')"; : > "$calls"; }
new_artifacts() {
  printf 'new artifacts, by name:\n'
  comm -13 "$1" "$2" | awk '{print "  " $1}' | sort | uniq -c
  printf 'artifacts in the store before: %s, after: %s\n' "$(wc -l < "$1" | tr -d ' ')" "$(wc -l < "$2" | tr -d ' ')"
}
# The stages that `task pipeline` runs after the corrections stage. `task pipeline` stops at the
# first failure, so these run one at a time when the corrections stage fails.
after_corrections=(pattern-discovery weighted-report)

section "R0 Context"
printf 'commit: %s\n' "$(git rev-parse --short HEAD)"
printf 'working copy differs from the commit in: %s\n' "$(git status --porcelain | wc -l | tr -d ' ') paths"
printf 'store: $RUN/data, which does not exist before R1\n'
printf 'claude: %s\n' "$("$real_claude" --version 2>&1)"
printf 'correction files: %s\n' "$(ls corrections | tr '\n' ' ')"
: > "$work/L0"

section "R1 Run every stage from the clean data directory, with the real model"
rm -f "$work/refuse"
if ! run task pipeline DATA_DIR="$store"; then
  printf '\n`task pipeline` stopped at a failed stage. The later stages run one at a time:\n'
  for task in "${after_corrections[@]}"; do run task "$task" DATA_DIR="$store"; done
fi
listing "$store" > "$work/L1"
new_artifacts "$work/L0" "$work/L1"
model_calls

section "R2 Restart: run every stage again, with each model call refused"
touch "$work/refuse"
if ! run task pipeline DATA_DIR="$store"; then
  printf '\n`task pipeline` stopped at a failed stage. The later stages run one at a time:\n'
  for task in "${after_corrections[@]}"; do run task "$task" DATA_DIR="$store"; done
fi
listing "$store" > "$work/L2"
new_artifacts "$work/L1" "$work/L2"
if cmp -s "$work/L1" "$work/L2"; then echo "the store is unchanged"; else echo "THE STORE CHANGED"; fi
model_calls
