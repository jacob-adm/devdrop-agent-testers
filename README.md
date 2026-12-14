# devdrop-agent-testers

[![devdrop](https://img.shields.io/badge/devdrop-0.5.0-0F6378?style=flat-square)](https://github.com/jacob-adm/devdrop) [![mobile-agent-testers](https://img.shields.io/badge/mobile--agent--testers-9c921cb-0F6378?style=flat-square)](https://github.com/pierridotite/mobile-agent-testers/tree/9c921cbf3fcb0012d61cb6aa94cc4f94e1714cac) [![Licence](https://img.shields.io/badge/licence-Apache--2.0-0F6378?style=flat-square)](LICENSE)

Two mobile testing tools, run on the same apps, each alone and then together.
[devdrop](https://github.com/jacob-adm/devdrop) installs one build on every attached phone,
tablet and emulator and checks that the app keeps running.
[mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers) gives an emulator to
an AI agent that uses the app as a new user would and reports what gets in the way.

Each tool misses something the other finds. The testers' workflow starts each emulator with no
saved state ([agent-testers.yml line 363](https://github.com/pierridotite/mobile-agent-testers/blob/9c921cbf3fcb0012d61cb6aa94cc4f94e1714cac/.github/workflows/agent-testers.yml#L363)),
and in these runs no app was installed before its own. So it did not see a crash that only happens
when a new build is installed over an old one. devdrop checks that the app runs, not what it shows,
so it passed an app whose only text cannot be seen.
Connected through devdrop's JSON output, the tester reproduced the update crash that it missed on
its own.

Every run is published here, including the ones that did not work: the commands, their output,
devdrop's logs and screenshots, and the agents' reports and screenshots. This is an independent
study. It is not affiliated with mobile-agent-testers or its author. The test apps were built for
this study and are deliberately small.

<p align="center"><img src="docs/images/result.png" alt="Result grid. Crash on start: devdrop caught, mobile-agent-testers caught, together reproduced. Crash only after updating over the old version: devdrop caught, mobile-agent-testers missed, together reproduced with a control that answered unclear. Only text hidden on Android 15: devdrop did not check, mobile-agent-testers caught, together nothing to hand over." width="720"></p>

## Results

Android emulators, 14 December 2026. Each cell links to the run it comes from.

| Test app | devdrop alone | mobile-agent-testers alone | Together |
|---|---|---|---|
| Crashes on start | caught, on both emulators ([run](study/out/transcript.txt)) | caught ([run](study/testers/crash)) | reproduced ([run C](study/together/C-crash-on-start)) |
| Crashes only after updating over the old version | caught, on both emulators; the same build on a clean install starts ([run](study/out/transcript.txt)) | missed: its emulator starts empty ([run](study/testers/update-new)) | reproduced ([run A](study/together/A-devdrop-feeds-testers)); the control without the old version answered unclear ([run B](study/together/B-control-fresh-emulator)) |
| Only text hidden on Android 15 | not checked: devdrop reported ok and saved a screenshot of the blank screen ([run D](study/together/D-hidden-text)) | caught ([run](study/testers/update-new)) | nothing to hand over, because devdrop reported no failure ([run D](study/together/D-hidden-text)) |

[Results](docs/results.md) goes through every run, with the lines each one printed.

## How the two were connected

devdrop finds the failure and writes it as JSON. [feed.py](study/feed.py), 45 lines written for
this study, turns that JSON and the app's crash lines from devdrop's log into `bug_report.md`, the
input of the testers' reproduce mode ([briefs/reproduce.md](https://github.com/pierridotite/mobile-agent-testers/blob/9c921cbf3fcb0012d61cb6aa94cc4f94e1714cac/briefs/reproduce.md)).
For an update, devdrop then puts the old version back on the phone, opened once. The testers' own
script installs the new build over it, and its agent tries to reproduce the report.

```sh
devdrop install apks/update-old.apk --to android --clean --launch --logs logs-old
devdrop install apks/update-new.apk --to android --launch --logs logs --json > devdrop.json
python3 -I feed.py devdrop.json bug_report.md      # writes nothing and exits 1 when devdrop found no failure
devdrop install apks/update-old.apk --to android --clean --launch --logs logs-old2
bash scripts/android/run_agent.sh                  # in a clone of mobile-agent-testers, BRIEF=briefs/reproduce.md
```

The update check follows devdrop's own recipe, [Checking an update](https://github.com/jacob-adm/devdrop/blob/main/docs/commands.md#checking-an-update).
[run-together.sh](study/run-together.sh) has every setting.

## What did not work

- **The agent as the user who sets up an update crash.** devdrop's recipe notes that some update
  crashes need a setting the user saved. Here the agent used an old version that saves whatever is
  typed in a minutes field, and devdrop then installed a new version that reads it as a number.
  The agent typed `-5abc` and reported the field as a major issue, but it cleared the field
  before it finished, so the new version started and devdrop reported ok
  ([settings](study/settings)).
- **Two earlier attempts at the combined runs.** In the first, an older feed.py let unrelated log
  lines into the bug report. In the second, the study's script opened the old version without
  `--logs`, and the old version had not saved its setting when the new one went over it; devdrop
  correctly reported ok, and the tester ran without a bug report. Both are kept
  ([together-first-glue](study/together-first-glue), [together-attempt2-race](study/together-attempt2-race)).

## Run it again

You need a Mac with Apple silicon, the Android SDK with the `google_apis` arm64 images for API 35
and 37 and two AVDs named `devdrop_api35` and `devdrop_api37`, Python 3.11 or later, devdrop 0.5.0,
Pillow, Claude Code signed in, and a clone of mobile-agent-testers at commit `9c921cb`.
[Method](docs/method.md) lists the commands, and what differs from the testers' own GitHub
workflow.

The agent runs cost $2.27 in model usage in all, for twelve runs.

## Documentation

- [Results](docs/results.md): every run, its result and the lines it printed.
- [Method](docs/method.md): versions, settings, how to run it again, and what differs from the testers' own workflow.
- [Limitations](docs/limitations.md): what this study does not show.
- [Full record](docs/images/full-record.png): one long image of every run, built from the run files by [build_evidence.py](study/build_evidence.py).

## License

Apache-2.0. mobile-agent-testers is a separate project under the MIT licence. None of its code
is in this repository: the runs used a clone at commit `9c921cb`, and its agents' reports and
screenshots are published as the output of those runs.
