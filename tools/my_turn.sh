#!/bin/sh
# Waits until the shared game-turn file names this agent on its Now line and no game is running.
# usage: sh tools/my_turn.sh <turn file> <name>
TURN="$1"; NAME="$2"
while :; do
  if grep -qi "^Now: *$NAME" "$TURN" 2>/dev/null && ! tasklist //FI "IMAGENAME eq Lethal Company.exe" //NH | grep -qi "lethal company"; then
    exit 0
  fi
  echo "$(date +%H:%M) not our turn yet"
  sleep 60
done
