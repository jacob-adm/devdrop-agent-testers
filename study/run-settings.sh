#!/bin/zsh
# mobile-agent-testers' output (the app data its agent leaves) feeds devdrop's update check.
# E0 devdrop alone: old build opened, new build over it, nobody types.
# E1 mobile-agent-testers alone: new build on a wiped emulator.
# E2 together: their run_agent.sh (unmodified, default brief) explores the OLD build as persona mehmet;
#    the saved setting it left is read back; devdrop installs the NEW build over it (--json).
set -u
D="${0:A:h}"; REPO="$1"; WRAP="$2"; VENV="$3"
export ANDROID_HOME=$HOME/Library/Android/sdk
export PATH="$WRAP:$VENV/bin:$ANDROID_HOME/platform-tools:$ANDROID_HOME/emulator:$PATH"
T="$D/settings"; rm -rf "$T"; mkdir -p "$T"
fresh() {
  adb devices | awk 'NR>1 && /emulator/ {print $1}' | while read s; do adb -s $s emu kill; done; sleep 8
  emulator -avd devdrop_api35 -no-window -gpu swiftshader_indirect -no-snapshot -noaudio -no-boot-anim -wipe-data > "$1/emulator.log" 2>&1 &
  adb wait-for-device; until [ "$(adb shell getprop sys.boot_completed | tr -d '\r')" = 1 ]; do sleep 3; done
  for k in window_animation_scale transition_animation_scale animator_duration_scale; do adb shell settings put global $k 0; done
}
log() { print -r -- "$ $*" >> "$OUT/transcript.txt"; "$@" >> "$OUT/transcript.txt" 2>&1; print -r -- "[exit $?]" >> "$OUT/transcript.txt"; print >> "$OUT/transcript.txt"; }
apps() { print -r -- "$ adb shell pm list packages -3 | tr -d '\\r' | grep -c .   # apps on the emulator" >> "$OUT/transcript.txt"
         adb shell pm list packages -3 | tr -d '\r' | grep -c . >> "$OUT/transcript.txt"; print >> "$OUT/transcript.txt"; }
tester() {  # $1 = apk
  W=$(mktemp -d); cp -R "$REPO/." "$W/"; cp "$D/apks/$1" "$W/app.apk"
  print -r -- "$ PERSONA=mehmet ... BRIEF=AGENT_BRIEF.md bash scripts/android/run_agent.sh   # mobile-agent-testers, app.apk = $1" >> "$OUT/transcript.txt"
  ( cd "$W" && PERSONA=mehmet DEVICE="Pixel 8, Android 15" FONT_SCALE=1.0 THEME=dark INCREASE_CONTRAST=false \
      COLOR_FILTER= NETWORK= LOCALE=tr-TR GEO="41.0082,28.9784" APP_ID=dev.devdrop.proof.settings BRIEF=AGENT_BRIEF.md \
      MODEL=sonnet LLM_BASE_URL= LLM_API_KEY= BLOCK_HOSTS= RECORD_VIDEO=false REPLAY_PATH=false MAP=none REPLAY_TRACES= \
      bash scripts/android/run_agent.sh ) >> "$OUT/transcript.txt" 2>&1
  print -r -- "[exit $?]" >> "$OUT/transcript.txt"; print >> "$OUT/transcript.txt"
  cp -R "$W/results" "$OUT/results"
}
saved() { print -r -- "$ adb shell cat /data/data/dev.devdrop.proof.settings/shared_prefs/settings.xml   # what the app saved" >> "$OUT/transcript.txt"
          adb root >/dev/null 2>&1; sleep 2; adb wait-for-device
          adb shell cat /data/data/dev.devdrop.proof.settings/shared_prefs/settings.xml >> "$OUT/transcript.txt" 2>&1
          print -r -- "[exit $?]" >> "$OUT/transcript.txt"; print >> "$OUT/transcript.txt"; }
cd "$D"
# E0
OUT="$T/E0-devdrop-alone"; mkdir -p "$OUT"; fresh "$OUT"
log devdrop install apks/settings-old.apk --to android --clean --launch --logs "$OUT/logs-old"
saved
log devdrop install apks/settings-new.apk --to android --launch --screenshot "$OUT/shots" --logs "$OUT/logs-new"
# E1
OUT="$T/E1-testers-alone"; mkdir -p "$OUT"; fresh "$OUT"
apps; tester settings-new.apk
# E2
OUT="$T/E2-testers-feed-devdrop"; mkdir -p "$OUT"; fresh "$OUT"
apps; tester settings-old.apk
saved
print -r -- "$ devdrop install apks/settings-new.apk --to android --launch --logs $OUT/devdrop-logs --json > $OUT/devdrop.json" >> "$OUT/transcript.txt"
devdrop install apks/settings-new.apk --to android --launch --logs "$OUT/devdrop-logs" --json > "$OUT/devdrop.json" 2>>"$OUT/transcript.txt"
print -r -- "[exit $?]" >> "$OUT/transcript.txt"
adb devices | awk 'NR>1 && /emulator/ {print $1}' | while read s; do adb -s $s emu kill; done
print done > "$T/DONE"
