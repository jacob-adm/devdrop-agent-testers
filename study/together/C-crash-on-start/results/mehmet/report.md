Reproduced: yes

- Device: Pixel 8 profile (model reports `sdk_gphone64_arm64`), Android 15 (API 35), 1080x2400, font x1.0, dark, tr-TR.
- Build: `dev.devdrop.proof.crash`, versionCode 1 (versionName 1.0), already installed.
- Opened "crash" from the launcher: the app closed at once, without showing a screen of its own (03).
- Opened it a second time: same exception, and Android showed "crash sürekli olarak duruyor" (crash keeps stopping) (04).
- The persona's goal and the app's layout could not be tested, because no app screen ever appears.

## Issues

### 1. App crashes at launch (blocker)
- Screenshots: 02 (app drawer), 03 (after first launch), 04 (after second launch)
- Steps: 1. Open the app drawer. 2. Tap "crash".
- Actual: the app exits immediately and the app drawer is left on screen. On the second launch a system dialog says the app keeps stopping.
- Expected: the app opens its screen.
- Severity: blocker

Crash log (`adb logcat -b crash -d`, second launch):

```
12-14 13:37:54.248  7095  7095 E AndroidRuntime: FATAL EXCEPTION: main
12-14 13:37:54.248  7095  7095 E AndroidRuntime: Process: dev.devdrop.proof.crash, PID: 7095
12-14 13:37:54.248  7095  7095 E AndroidRuntime: java.lang.RuntimeException: Unable to start activity ComponentInfo{dev.devdrop.proof.crash/dev.devdrop.proof.crash.Main}: java.lang.RuntimeException: crash at launch
12-14 13:37:54.248  7095  7095 E AndroidRuntime: 	at android.app.ActivityThread.performLaunchActivity(ActivityThread.java:4048)
...
12-14 13:37:54.248  7095  7095 E AndroidRuntime: Caused by: java.lang.RuntimeException: crash at launch
12-14 13:37:54.248  7095  7095 E AndroidRuntime: 	at dev.devdrop.proof.crash.Main.onCreate(Main.java:6)
```

The first launch (PID 7008, 13:37:43) ended with the same cause, at `Main.java:6`.

## Differences from the report's conditions
- I did not reinstall (not allowed). Android shows first install at 13:36:57 and last update at 13:37:18, so this was not a fresh clean install. The crash still happens.

## Device-specific layout problems
None seen, but none could be checked: the app draws no screen. The system crash dialog in 04 fits the screen and its text is not cut.

## Persona's opinion (Mehmet)
"I could not type a single İ, ş or ğ. The app closes as soon as I touch it. I would uninstall it." Score: 0/10.
