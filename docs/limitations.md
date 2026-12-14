# Limitations

What this study does not show.

- **The apps were built for the study.** Each is a few lines of Java with one deliberate bug, so
  every result is about that bug. It does not measure how often either tool finds bugs in real
  apps. devdrop's own docs report a separate trial of its update check on three published apps
  ([Checking an update](https://github.com/jacob-adm/devdrop/blob/main/docs/commands.md#checking-an-update)).
- **One persona, one model, mostly one run each.** The agent is not deterministic. The control in
  Part 3 answered `no` in the first round and `unclear` in the final one; both are published. A
  larger study would repeat each run.
- **Android emulators only.** No iOS, no physical phones. The testers ran on the Android 15
  emulator only; devdrop also ran on Android 17 in Part 1.
- **Not the testers' own pipeline.** Their script ran on a Mac instead of their GitHub workflow.
  [Method](method.md) lists the differences.
- **The glue script is a demonstration.** [feed.py](../study/feed.py) handles the records these
  runs produced, the first failed device only, and Android crash logs only.
- **The update check depends on the old version having run.** In the second attempt the old
  version had not saved its setting when the new one was installed over it, and devdrop correctly
  reported ok. devdrop's recipe opens the old version with `--logs`, which watches it for
  5 seconds; the final runs do the same.
- **The agent cleaned up after itself.** In Part 4 the agent typed the value that would crash the
  new version, then cleared it. Feeding an agent's data into devdrop's update check was not shown
  to work here.
- **The hidden text is a bug in the test app**, not in either tool. The two agent runs that found
  it suggested different causes, and neither was checked.
