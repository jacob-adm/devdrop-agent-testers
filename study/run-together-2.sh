#!/bin/zsh
# The two remaining "together" cells.
# Run C: crash on start. devdrop finds it (--json), feed.py writes bug_report.md (--clean-install),
#        then mobile-agent-testers' run_agent.sh (unmodified, reproduce mode) tries to reproduce it.
# Run D: hidden text. devdrop runs the same way; feed.py only writes a report when devdrop failed.
set -u
D="${0:A:h}"; REPO="$1"; WRAP="$2"; VENV="$3"
export ANDROID_HOME=$HOME/Library/Android/sdk
export PATH="$WRAP:$VENV/bin:$ANDROID_HOME/platform-tools:$ANDROID_HOME/emulator:$PATH"
T="$D/together"; rm -rf "$T/C-crash-on-start" "$T/D-hidden-text" "$T/DONE2"
fresh() {
  adb devices | awk 'NR>1 && /emulator/ {print $1}' | while read s; do adb -s $s emu kill; done; sleep 8
  emulator -avd devdrop_api35 -no-window -gpu swiftshader_indirect -no-snapshot -noaudio -no-boot-anim -wipe-data > "$1/emulator.log" 2>&1 &
  adb wait-for-device; until [ "$(adb shell getprop sys.boot_completed | tr -d '\r')" = 1 ]; do sleep 3; done
  for k in window_animation_scale transition_animation_scale animator_duration_scale; do adb shell settings put global $k 0; done
}
log() { print -r -- "$ $*" >> "$OUT/transcript.txt"; "$@" >> "$OUT/transcript.txt" 2>&1; print -r -- "[exit $?]" >> "$OUT/transcript.txt"; print >> "$OUT/transcript.txt"; }
# ---- Run C
OUT="$T/C-crash-on-start"; mkdir -p "$OUT"; fresh "$OUT"; cd "$D"
print -r -- "$ devdrop install apks/crash.apk --to android --clean --launch --logs $OUT/devdrop-logs --json > $OUT/devdrop.json" >> "$OUT/transcript.txt"
devdrop install apks/crash.apk --to android --clean --launch --logs "$OUT/devdrop-logs" --json > "$OUT/devdrop.json" 2>>"$OUT/transcript.txt"
print -r -- "[exit $?]" >> "$OUT/transcript.txt"; print >> "$OUT/transcript.txt"
log python3 -I feed.py "$OUT/devdrop.json" "$OUT/bug_report.md" --clean-install
W=$(mktemp -d); cp -R "$REPO/." "$W/"; cp "$D/apks/crash.apk" "$W/app.apk"; cp "$OUT/bug_report.md" "$W/bug_report.md"
print -r -- "$ adb shell pm list packages -3 | tr -d '\\r' | grep -c .   # apps on the emulator" >> "$OUT/transcript.txt"
adb shell pm list packages -3 | tr -d '\r' | grep -c . >> "$OUT/transcript.txt"; adb shell pm list packages -3 | tr -d '\r' >> "$OUT/transcript.txt"; print >> "$OUT/transcript.txt"
print -r -- "$ PERSONA=mehmet ... BRIEF=briefs/reproduce.md bash scripts/android/run_agent.sh   # mobile-agent-testers, with bug_report.md from devdrop" >> "$OUT/transcript.txt"
( cd "$W" && PERSONA=mehmet DEVICE="Pixel 8, Android 15" FONT_SCALE=1.0 THEME=dark INCREASE_CONTRAST=false \
    COLOR_FILTER= NETWORK= LOCALE=tr-TR GEO="41.0082,28.9784" APP_ID=dev.devdrop.proof.crash BRIEF=briefs/reproduce.md \
    MODEL=sonnet LLM_BASE_URL= LLM_API_KEY= BLOCK_HOSTS= RECORD_VIDEO=false REPLAY_PATH=false MAP=none REPLAY_TRACES= \
    bash scripts/android/run_agent.sh ) >> "$OUT/transcript.txt" 2>&1
print -r -- "[exit $?]" >> "$OUT/transcript.txt"
cp -R "$W/results" "$OUT/results"
# ---- Run D
OUT="$T/D-hidden-text"; mkdir -p "$OUT"; fresh "$OUT"; cd "$D"
print -r -- "$ devdrop install apks/update-new.apk --to android --clean --launch --screenshot $OUT/devdrop-shots --logs $OUT/devdrop-logs --json > $OUT/devdrop.json" >> "$OUT/transcript.txt"
devdrop install apks/update-new.apk --to android --clean --launch --screenshot "$OUT/devdrop-shots" --logs "$OUT/devdrop-logs" --json > "$OUT/devdrop.json" 2>>"$OUT/transcript.txt"
print -r -- "[exit $?]" >> "$OUT/transcript.txt"; print >> "$OUT/transcript.txt"
log python3 -I feed.py "$OUT/devdrop.json" "$OUT/bug_report.md" --clean-install
print -r -- "$ ls $OUT/bug_report.md" >> "$OUT/transcript.txt"; ls "$OUT/bug_report.md" >> "$OUT/transcript.txt" 2>&1; print -r -- "[exit $?]" >> "$OUT/transcript.txt"
adb devices | awk 'NR>1 && /emulator/ {print $1}' | while read s; do adb -s $s emu kill; done
print done > "$T/DONE2"
