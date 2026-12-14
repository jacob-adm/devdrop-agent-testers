Reproduced: unclear

**Summary**
1. Device: Pixel 8, Android 15, 1080x2400, font scale 1.0, dark theme, tr-TR. App: `dev.devdrop.proof.update` (shown as "update-new").
2. `bug_report.md` was not found in the workspace, so no reported steps were done and nothing can be confirmed or ruled out.
3. The app crashed on both launches (2 of 2) with `NumberFormatException: For input string: "hourly"`.
4. Testing stopped after the second crash. No app screen was seen, so layout and text fields were not tested.
5. Data was not cleared and the app was not reinstalled.

## Issues

### 1. App crashes on launch (blocker)
- **Screenshots:** 02 (splash screen), 03 (back on the home screen), 04 (crash dialog after relaunch)
- **Steps:** From the home screen, launch the app. Then launch it again.
- **Actual:** The first launch shows the splash icon and returns to the home screen. The second shows "update-new sürekli olarak duruyor" (update-new keeps stopping).
- **Expected:** The app opens on its first screen.
- **Crash log** (`adb logcat -b crash -d`, second launch):

```
12-14 13:33:57.061  6837  6837 E AndroidRuntime: FATAL EXCEPTION: main
12-14 13:33:57.061  6837  6837 E AndroidRuntime: Process: dev.devdrop.proof.update, PID: 6837
12-14 13:33:57.061  6837  6837 E AndroidRuntime: java.lang.RuntimeException: Unable to start activity ComponentInfo{dev.devdrop.proof.update/dev.devdrop.proof.update.Main}: java.lang.NumberFormatException: For input string: "hourly"
...
Caused by: java.lang.NumberFormatException: For input string: "hourly"
    at java.lang.Integer.parseInt(Integer.java:908)
    at dev.devdrop.proof.update.Main.onCreate(Main.java:6)
```

- **Possible cause (not verified):** a value saved by an earlier version of the app, "hourly", is now read as a number. The package name suggests an update test, but I did not check the stored data or the source.

## Device-specific layout problems
Not assessed: the app never drew its own screen. The Android crash dialog in 04 fits the screen, with no cut Turkish text. It belongs to the system, not the app.

## Persona's opinion (Mehmet)
"I wanted to type İ, ş, ğ and some emoji, but I never got a field to type in. It closed twice before showing anything. I would uninstall it." Would not keep it. **1/10**

## To finish the reproduction
Add `bug_report.md` (steps, expected result, actual result, device and version) and run the mission again.
