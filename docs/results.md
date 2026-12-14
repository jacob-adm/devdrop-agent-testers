# Results

Every run of the study, in the order it was made on 14 December 2026. Each section links to the
run's folder under `study/`, where its full output is. Lines in quotation blocks are copied from
the run's files; the tests check that each one is there.

The test apps are in [study/apks](../study/apks), built by [study/build.py](../study/build.py):

| App | What it does |
|---|---|
| `hello.apk` | opens and stays open |
| `crash.apk` | throws in `onCreate`: dies right after launch |
| `update-old.apk` | versionCode 1: saves a setting as a word, `refresh=hourly` |
| `update-new.apk` | versionCode 2: reads that setting as a number. It starts on a clean install and crashes when installed over `update-old.apk`. Its only text cannot be seen on Android 15, a bug in the test app |
| `settings-old.apk` | versionCode 1: a minutes field that saves whatever is typed |
| `settings-new.apk` | versionCode 2: reads that saved value as a number |

## Part 1: devdrop alone

[study/out](../study/out), made by [run.sh](../study/run.sh) on two emulators, Android 15
(API 35) and Android 17 (API 37). [transcript.txt](../study/out/transcript.txt) has every command
and its exit code.

Crash on start, both emulators failed:

> failed   emulator-5554 devdrop_api35  running: app exited within 5s: java.lang.RuntimeException: crash at launch  (5.4s)

The new build installed over the old one, both emulators failed:

> failed   emulator-5554 devdrop_api35  running: app exited within 5s: java.lang.NumberFormatException: For input string: "hourly"  (5.5s)

The same new build on a clean install, both emulators ok, which shows the update caused it:

> ok       emulator-5554 devdrop_api35  launch  (5.7s)

## Part 2: mobile-agent-testers alone

Their `scripts/android/run_agent.sh`, unmodified, persona `mehmet` (Pixel 8, Android 15, dark
theme, Turkish), model Sonnet, on a wiped Android 15 emulator. Made by
[run-testers.sh](../study/run-testers.sh). Each folder has `run.txt` (what the script printed) and
`results/mehmet/` (the agent's report, findings and screenshots).

[testers/crash](../study/testers/crash), $0.14:

> ### 1. App crashes at launch, every time tried (blocker)

[testers/update-new](../study/testers/update-new), $0.18. The emulator had no app before the
install, so there was no old version to update from:

> **Stability:** no crashes or errors were logged, including after Back and reopening.

> ### 1. The screen's only content, "update 2.0", cannot be seen (blocker)

## Part 3: together, devdrop's output feeds mobile-agent-testers

devdrop runs with `--json`; [feed.py](../study/feed.py) writes `bug_report.md` from it; the
testers' `run_agent.sh` runs with `BRIEF=briefs/reproduce.md`. Each run is on one wiped Android 15
emulator. Made by [run-together.sh](../study/run-together.sh) (A, B) and
[run-together-2.sh](../study/run-together-2.sh) (C, D).

[together/A-devdrop-feeds-testers](../study/together/A-devdrop-feeds-testers), the update crash,
$0.16. devdrop failed the new build over the old one, feed.py wrote the bug report, devdrop put the
old version back, and the testers' script installed the new build over it:

> Reproduced: yes

> "note": "Opened the updated app (versionCode 2) from the launcher: it crashed with NumberFormatException \"hourly\", and crashed again on a second launch with the 'keeps stopping' dialog.",

[together/B-control-fresh-emulator](../study/together/B-control-fresh-emulator), the control,
$0.20. The same bug report on an emulator that never had the old version. An agent that only
repeated the report would answer yes:

> Reproduced: unclear

> "note": "4 launches of versionCode 2, no crash. The update over versionCode 1 could not be confirmed: firstInstallTime equals lastUpdateTime, which looks like a fresh install.",

[together/C-crash-on-start](../study/together/C-crash-on-start), $0.14. devdrop failed the
build on a clean install, and feed.py wrote the report with `--clean-install`:

> Reproduced: yes

[together/D-hidden-text](../study/together/D-hidden-text), no agent run. devdrop reported ok, so
feed.py had nothing to hand over. devdrop's own screenshot in `devdrop-shots/` shows the blank
screen; devdrop does not read it.

> devdrop reported no failure: nothing to reproduce

## Part 4: the agent's data feeds devdrop (not caught)

devdrop's [Checking an update](https://github.com/jacob-adm/devdrop/blob/main/docs/commands.md#checking-an-update)
notes that some update crashes need something the user saved, made by hand or with a UI test. This
tried the agent as that user. Made by [run-settings.sh](../study/run-settings.sh).

[settings/E0-devdrop-alone](../study/settings/E0-devdrop-alone): devdrop opened the old version,
nobody typed, nothing was saved, and the new version started. ok, as expected.

[settings/E1-testers-alone](../study/settings/E1-testers-alone), $0.21: the new version on a
wiped emulator, no crash, as expected.

[settings/E2-testers-feed-devdrop](../study/settings/E2-testers-feed-devdrop), $0.37: the agent
explored the old version, then devdrop installed the new version over what it left. The agent
found the cause:

> Minutes field accepts and saves invalid values such as -5abc; text keyboard instead of number pad

It rated that issue major. But it cleared the field before it finished:

> - The field was left empty, showing the grey "60" as at the start.

The saved value was empty, the new version reads an empty value as 60, and devdrop reported ok.
Not caught.

## Earlier attempts

Both rounds ran in `together/` and were moved to their own folders afterwards, so the paths
written inside their files still say `together/`.

[together-first-glue](../study/together-first-glue): the first round of Part 3, $0.56 for three
agent runs, with an older feed.py. It took the first 8 log lines that contained
`FATAL EXCEPTION`, `Exception` or a tab followed by `at `, from any process, so unrelated system
log lines reached the bug reports. In C all eight were from Google Play services. feed.py now keeps
only the `AndroidRuntime` lines from the app's `FATAL EXCEPTION` on, and Part 3 was run again
with it.

- [A](../study/together-first-glue/A-devdrop-feeds-testers): `Reproduced: yes`
- [B](../study/together-first-glue/B-control-fresh-emulator), the control: `Reproduced: no`
- [C](../study/together-first-glue/C-crash-on-start): `Reproduced: yes`
- [D](../study/together-first-glue/D-hidden-text): nothing to hand over

[together-attempt2-race](../study/together-attempt2-race): the second round of A and B, $0.31.
devdrop reported ok for the new build over the old one: the new build started, so the old version
had not saved its setting. The study's script had opened the old version with `--launch` but without
`--logs`, so the next install came straight after the launch, and the first round did the same.
feed.py correctly wrote no bug report, and the script ran the tester anyway, on
[A](../study/together-attempt2-race/A-devdrop-feeds-testers) and on
[B](../study/together-attempt2-race/B-control-fresh-emulator). Both answered `Reproduced: unclear`.
A's note begins:

> "note": "bug_report.md was not found, so no reported steps were done.

run-together.sh now opens the old version with `--logs`, which watches it for 5 seconds as
devdrop's recipe does, and stops when there is no bug report.

## Cost

Twelve agent runs, $2.27 in model usage, as each run printed it (`mehmet: finished (N turns, $X)`).
