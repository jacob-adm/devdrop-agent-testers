#!/bin/zsh
# Runs each devdrop step of the proof and keeps a transcript with the exit codes.
set -u
P="${0:A:h}"
export ANDROID_HOME=$HOME/Library/Android/sdk
export PATH=$ANDROID_HOME/platform-tools:$ANDROID_HOME/emulator:$PATH
cd "$P" || exit 1
rm -rf out && mkdir -p out || exit 1
T=out/transcript.txt
step() {
  print -r -- "\$ devdrop ${*}" >> $T
  devdrop "$@" >> $T 2>&1
  print -r -- "[exit $?]" >> $T
  print "" >> $T
}
{ print "devdrop $(python -c 'import devdrop; print(devdrop.__version__)') on $(sw_vers -productName) $(sw_vers -productVersion), $(date -u +%Y-%m-%dT%H:%MZ)"; print ""; } > $T
step devices --to android
print "## 1. One build on every device: install, open, screenshot, log" >> $T
step install apks/hello.apk --to android --clean --launch --screenshot out/shots/hello --logs out/logs/hello
print "## 2. An app that dies right after launch" >> $T
step install apks/crash.apk --to android --clean --launch --logs out/logs/crash
print "## 3. A crash that only appears when the new build is installed over the old one" >> $T
step install apks/update-old.apk --to android --clean --launch --logs out/logs/update-old
step install apks/update-new.apk --to android --launch --logs out/logs/update-new
print "## 3b. Control: the same new build on a clean install starts normally" >> $T
step install apks/update-new.apk --to android --clean --launch --screenshot out/shots/update-new-clean --logs out/logs/update-new-clean
