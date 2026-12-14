# Method

How the runs were made, and how to make them again.

## Setup

| | |
|---|---|
| Machine | Mac with Apple silicon (arm64), macOS 26.7.3 |
| Android emulator | 37.2.13.0, images `system-images;android-35;google_apis;arm64-v8a` (revision 9) and `system-images;android-37.0;google_apis;arm64-v8a` (revision 7) |
| AVDs | `devdrop_api35` (Android 15) and `devdrop_api37` (Android 17) |
| adb | 37.0.1; build-tools 35.0.1 for building the test apps |
| devdrop | 0.5.0, installed from its `v0.5.0` tag |
| mobile-agent-testers | a clone at commit `9c921cb`, unmodified |
| Claude Code | 2.1.346, model `sonnet` (the testers' default) |
| Python | 3.15.2 in a virtual environment with Pillow 13.0.0, which the testers' `screen.py` needs |

The study folder is [study/](../study). Its scripts take paths to the clone, the wrapper folder and
the virtual environment as arguments, and write their output next to themselves.

## The runs

Part 1, devdrop alone ([run.sh](../study/run.sh)). Both AVDs are started with
`devdrop boot --to 'api>=35'`, then each step is one `devdrop` command; the transcript records the
command, its output and its exit code.

Parts 2 to 4 ([run-testers.sh](../study/run-testers.sh), [run-together.sh](../study/run-together.sh),
[run-together-2.sh](../study/run-together-2.sh), [run-settings.sh](../study/run-settings.sh)).
Before each run, the API 35 AVD is started with the emulator options of the testers' workflow
(`-no-window -gpu swiftshader_indirect -no-snapshot -noaudio -no-boot-anim`) plus `-wipe-data`,
and animations are turned off, as their workflow's `disable-animations` does. The clone is copied
to a new temporary folder for each run, the app is copied in as `app.apk`, and their script runs
with the persona's settings:

```sh
PERSONA=mehmet DEVICE="Pixel 8, Android 15" FONT_SCALE=1.0 THEME=dark INCREASE_CONTRAST=false \
COLOR_FILTER= NETWORK= LOCALE=tr-TR GEO="41.0082,28.9784" APP_ID=<package> BRIEF=<brief> \
MODEL=sonnet LLM_BASE_URL= LLM_API_KEY= BLOCK_HOSTS= RECORD_VIDEO=false REPLAY_PATH=false \
MAP=none REPLAY_TRACES= bash scripts/android/run_agent.sh
```

The persona's values are those of `mehmet` in their `personas.json`. `BRIEF` is
`AGENT_BRIEF.md` (explore as a new user) or `briefs/reproduce.md` (reproduce `bug_report.md`).

The agent's `claude -p` runs through [wrap/claude](../study/wrap/claude), which adds
`--setting-sources project`, so the operator's own instructions, hooks and settings for Claude
Code do not load. Their tool allowlist and prompt are unchanged.

## What differs from the testers' own workflow

Their workflow runs on GitHub Actions. Here their script ran on a Mac:

- The emulator is an arm64 image on macOS, where their workflow uses an x86_64 image on a Linux
  runner through android-emulator-runner.
- The app is a prebuilt APK copied in as `app.apk`; their workflow builds it from a repository.
- The results are kept as plain files; their workflow encrypts them.
- One persona per run, and the wrapper described above.
- In Part 2, `APP_ID` was the app's file name, not its package; their script reads the package
  from the APK when the two differ, and printed `Package read from the APK (differs from app_id)`. Later runs pass the
  package.

## What was left out of the published files

- Each agent run's `agent-output.json`, because it holds account details of the Claude Code
  session. The turns and cost of each run are in the line its script printed.
- The emulators' own logs (`emulator.log`), which hold local paths and are not part of any result.

Paths into the local run folder were shortened to paths relative to `study/`, temporary folders to
`<tmp>`, and the home folder to `~`. Nothing else was changed.

## Run it again

```sh
git clone https://github.com/pierridotite/mobile-agent-testers mat
git -C mat checkout 9c921cbf3fcb0012d61cb6aa94cc4f94e1714cac
python3 -m venv venv
venv/bin/pip install pillow "git+https://github.com/jacob-adm/devdrop@v0.5.0"
export PATH="$PWD/venv/bin:$PATH"

cd study
python3 -I build.py apks                          # the four apps of Parts 1 to 3
python3 -I build.py apks settings-old settings-new  # the two apps of Part 4
devdrop boot --to 'api>=35' && zsh run.sh         # Part 1
zsh run-testers.sh ../mat wrap ../venv           # Part 2
zsh run-together.sh ../mat wrap ../venv          # Part 3, runs A and B
zsh run-together-2.sh ../mat wrap ../venv        # Part 3, runs C and D
zsh run-settings.sh ../mat wrap ../venv          # Part 4
```

Each script removes the output of its own earlier runs before it starts. `build.py` makes a new
signing key each time, so rebuilt apps are signed differently from the published ones; the old and
new build of each pair are signed with the same key, as the update needs. The wrapper calls
`/opt/homebrew/bin/claude`; change that line if Claude Code is elsewhere. The images in
`docs/images` were made by rendering `evidence.html`, which `python3 -I build_evidence.py` writes
from the run files (full record), and `card.html` at 1200 by 1500 (result grid). The three phone
pictures in the grid, `card-*.png`, are the agents' screenshots scaled to 520 pixels high.
