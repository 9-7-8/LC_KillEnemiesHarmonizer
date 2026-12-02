#!/bin/sh
# Usage: sh tools/keh_test.sh KEH-<profile> <steps file> [without]
# One game test in a KEH- test profile: waits until no Lethal Company is running (another test may be using the game), puts this
# build of the harmonizer in the profile (or takes it out, with "without"), copies the kill steps to BepInEx/mb-kill.txt, and runs
# the Modpack Builder smoke test with --mb-kill. Results (mb-smoke.txt, LogOutput.log, our config) go to results/<profile>-<time>/.
PROFILE="$1"; STEPS="$2"; MODE="$3"
case "$PROFILE" in KEH-*) ;; *) echo "Only profiles called KEH-something"; exit 2;; esac
HERE="$(cd "$(dirname "$0")/.." && pwd)"
BASE="$APPDATA/Thunderstore Mod Manager/DataFolder/LethalCompany/profiles/$PROFILE"
[ -d "$BASE" ] || { echo "No $PROFILE profile"; exit 2; }
running() { tasklist //FI "IMAGENAME eq Lethal Company.exe" //NH | grep -qi "lethal company"; }
while running; do echo "$(date +%H:%M) Lethal Company is running: waiting"; sleep 120; done
DLL="$HERE/src/KillEnemiesHarmonizer/bin/Release/netstandard2.1/KillEnemiesHarmonizer.dll"
rm -rf "$BASE/BepInEx/plugins/KillEnemiesHarmonizer"
if [ "$MODE" != "without" ]; then
  mkdir -p "$BASE/BepInEx/plugins/KillEnemiesHarmonizer" && cp "$DLL" "$BASE/BepInEx/plugins/KillEnemiesHarmonizer/" || exit 2
fi
cp "$STEPS" "$BASE/BepInEx/mb-kill.txt" || exit 2
sh "$HERE/../modpack-builder/tools/smoketest/run.sh" "$PROFILE" --mb-kill
OUT="$HERE/results/$PROFILE-$(date +%Y%m%d-%H%M)"
mkdir -p "$OUT"
cp "$BASE/BepInEx/mb-smoke.txt" "$BASE/BepInEx/LogOutput.log" "$OUT/" 2>/dev/null
cp "$BASE/BepInEx/config/nine78.killenemiesharmonizer.cfg" "$OUT/" 2>/dev/null
sha256sum "$DLL" > "$OUT/dll.sha256"
echo "RESULTS $OUT"
