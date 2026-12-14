Reproduced: yes

## Summary
Device: Pixel 8 profile (model reports `sdk_gphone64_arm64`), Android 15 (API 35), 1080x2400, 420 dpi, font x1.0, dark theme, tr-TR.
App: `dev.devdrop.proof.update`, versionCode 2 (2.0), installed as an update (first install 13:19:36, last update 13:19:52).
I opened it once from the launcher and it closed at once with `NumberFormatException: For input string: "hourly"`.
No app screen was visible in any screenshot, so the persona goal (text fields) and the layout check could not be done.
No app data was cleared and nothing was reinstalled.

## Steps followed
1. The new build was already installed over the previous version. I checked versionCode 2 with `dumpsys package`. I did not see the earlier "opened once" run of version 1 myself. Screenshot 01 is the home screen.
2. Swiped up to the app drawer (02) and tapped the "update-new" icon (03).

No variations were tried, because the bug showed on the first launch.

## Issues

### 1. App closes at launch after the update (blocker)
- Screenshots: 02 (icon in the drawer), 03 (after the tap).
- Steps: with version 2 installed over version 1, open the app drawer and tap "update-new".
- Actual: the app process dies during start-up and the app drawer is what remains on screen. No crash dialog is visible in 03. Android records the exit as `APP CRASH(EXCEPTION)` at 13:20:17.
- Expected: the app opens its screen.

First lines of the crash (from `adb shell dumpsys dropbox --print data_app_crash`, entry 13:20:17.126):
```
java.lang.RuntimeException: Unable to start activity ComponentInfo{dev.devdrop.proof.update/dev.devdrop.proof.update.Main}: java.lang.NumberFormatException: For input string: "hourly"
	at android.app.ActivityThread.performLaunchActivity(ActivityThread.java:4048)
	at android.app.ActivityThread.handleLaunchActivity(ActivityThread.java:4235)
	at android.app.servertransaction.LaunchActivityItem.execute(LaunchActivityItem.java:112)
```
Cause lines (from logcat, pid 7146):
```
Caused by: java.lang.NumberFormatException: For input string: "hourly"
	at java.lang.Integer.parseInt(Integer.java:790)
	at java.lang.Integer.parseInt(Integer.java:908)
	at dev.devdrop.proof.update.Main.onCreate(Main.java:6)
```
Likely cause (inference, source and stored data not inspected): version 1 saved a text value such as "hourly" that version 2 reads as a number. If so, users who update are affected and each later launch would fail too.

The device's crash history also holds the same exception at 13:19:30, before the current install. I did not observe that run.

## Device-specific layout problems
Not assessed: the app never showed a screen. This is not a pass for cut text, off-screen buttons or dark-theme layout.

## Persona's opinion (Mehmet)
"I updated, tapped the icon and it was gone before I could type a single İ, ş or ğ. I would uninstall it. 1/10."
