#!/bin/zsh
# Runs mobile-agent-testers' own scripts/android/run_agent.sh (commit 9c921cb, unmodified)
# on this Mac, once per app, each time on a freshly wiped emulator started with the
# options of their workflow (agent-testers.yml line 363). Persona: mehmet (Pixel 8, Android 15).
# Differences from their GitHub workflow, all on purpose: runs on a Mac (arm64 image, not
# x86_64 on Linux); results are kept in plain text, not encrypted; their `claude -p` gets
# --setting-sources project so the operator's own CLAUDE.md, hooks and settings stay out.
set -u
D="${0:A:h}"; REPO="$1"; WRAP="$2"; VENV="$3"
export ANDROID_HOME=$HOME/Library/Android/sdk
export PATH="$WRAP:$VENV/bin:$ANDROID_HOME/platform-tools:$ANDROID_HOME/emulator:$PATH"
mkdir -p "$D/testers"
for APP in crash update-new; do
  OUT="$D/testers/$APP"; rm -rf "$OUT"; mkdir -p "$OUT"
  W=$(mktemp -d); cp -R "$REPO/." "$W/"; cp "$D/apks/$APP.apk" "$W/app.apk"
  adb devices | awk 'NR>1 && /emulator/ {print $1}' | while read s; do adb -s $s emu kill; done; sleep 8
  emulator -avd devdrop_api35 -no-window -gpu swiftshader_indirect -no-snapshot -noaudio -no-boot-anim -wipe-data > "$OUT/emulator.log" 2>&1 &
  adb wait-for-device; until [ "$(adb shell getprop sys.boot_completed | tr -d '\r')" = 1 ]; do sleep 3; done
  for k in window_animation_scale transition_animation_scale animator_duration_scale; do adb shell settings put global $k 0; done
  print "fresh emulator: $(adb shell pm list packages -3 | tr -d '\r' | grep -c . ) third-party packages before install" > "$OUT/run.txt"
  ( cd "$W" && PERSONA=mehmet DEVICE="Pixel 8, Android 15" FONT_SCALE=1.0 THEME=dark INCREASE_CONTRAST=false \
      COLOR_FILTER= NETWORK= LOCALE=tr-TR GEO="41.0082,28.9784" APP_ID=$(basename $APP) BRIEF=AGENT_BRIEF.md \
      MODEL=sonnet LLM_BASE_URL= LLM_API_KEY= BLOCK_HOSTS= RECORD_VIDEO=false REPLAY_PATH=false MAP=none REPLAY_TRACES= \
      bash scripts/android/run_agent.sh ) >> "$OUT/run.txt" 2>&1
  print "[run_agent.sh exit $?]" >> "$OUT/run.txt"
  cp -R "$W/results" "$OUT/results"
done
adb devices | awk 'NR>1 && /emulator/ {print $1}' | while read s; do adb -s $s emu kill; done
print done > "$D/testers/DONE"
