#!/bin/zsh
# Opens the 3 CP6 worker agents (A2, A3, A4) as cmux splits next to the current pane.
# Run it from a cmux terminal, at the repo root:  zsh research/agents/start-cmux.sh
# The current pane stays a plain shell for monitoring (git log, tests).
set -e
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"

command -v cmux >/dev/null || { echo "cmux CLI non trovato: lancia lo script da un terminale cmux."; exit 1; }
CLAUDE_BIN="${CLAUDE_BIN:-/opt/homebrew/bin/claude}"   # explicit path: avoids other claude wrappers in PATH
[ -x "$CLAUDE_BIN" ] || { echo "claude non trovato in $CLAUDE_BIN (imposta CLAUDE_BIN)."; exit 1; }
for n in laws listing qa; do
  [ -d ".worktrees/$n" ] || { echo "Manca .worktrees/$n (crealo con: git worktree add .worktrees/$n -b cp6/$n)"; exit 1; }
done

start_agent() {  # $1 worktree  $2 model  $3 brief  $4 split direction
  local prompt="Read research/agents/COMMON.md, then research/agents/$3, and do the work it describes. Talk to me in Italian."
  cmux new-split "$4" --command "cd '$ROOT/.worktrees/$1' && '$CLAUDE_BIN' --model $2 --permission-mode auto '$prompt'"
  sleep 1
}

start_agent laws    opus   A2-laws.md    right
start_agent listing sonnet A3-listing.md down
start_agent qa      sonnet A4-qa.md      down
echo "Avviati A2 (laws, opus), A3 (listing, sonnet), A4 (qa, sonnet)."
