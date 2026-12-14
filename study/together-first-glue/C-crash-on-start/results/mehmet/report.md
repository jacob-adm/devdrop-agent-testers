Reproduced: yes

## Summary
- Device: Pixel 8 profile (`sdk_gphone64_arm64` emulator), Android 15 (API 35), 1080x2400, font x1.0, dark theme, tr-TR.
- Build: `dev.devdrop.proof.crash`, versionCode 1 (1.0).
- Opening the app from the launcher crashed it at once. No app screen appeared.
- The log shows `java.lang.RuntimeException: crash at launch` at `Main.onCreate(Main.java:6)`.
- The persona goal (Turkish, emoji and very long text in every field) and the layout check could not be done.

## Reproduction
| Step | Screenshot | Result |
|---|---|---|
| Start: home screen, app not running | 01 | Crash buffer empty |
| Swipe up to the app drawer | 02 | "crash" icon present |
| Tap "crash" | 03 | App crashed; the app drawer is left on screen, with no crash dialog |

Expected: the app opens its screen. Actual: it crashes during startup.
No variations were needed, because the bug showed on the first attempt.

## Crash log (this device, 13:30:46, from `adb shell dumpsys dropbox --print data_app_crash`)
```
Process: dev.devdrop.proof.crash
Package: dev.devdrop.proof.crash v1 (1.0)
java.lang.RuntimeException: Unable to start activity ComponentInfo{dev.devdrop.proof.crash/dev.devdrop.proof.crash.Main}: java.lang.RuntimeException: crash at launch
	at android.app.ActivityThread.performLaunchActivity(ActivityThread.java:4048)
	...
Caused by: java.lang.RuntimeException: crash at launch
	at dev.devdrop.proof.crash.Main.onCreate(Main.java:6)
	at android.app.Activity.performCreate(Activity.java:9002)
```
The same log also holds a crash with the same exception at 13:29:57, before my first action.

## Issues
### 1. App crashes at launch (blocker)
- Screenshots: 02, 03
- Steps: open the app drawer, tap "crash".
- Actual: the app crashes during startup (process runtime 69 ms) without showing a screen or a message.
- Expected: the app opens its screen.

## Device-specific layout problems
Not checked: the app never drew a screen. This is not a pass. I tested only this device.

## Notes on the bug report
- The "Crash log" in `bug_report.md` shows only Google Play services (`com.google.android.gms`) frames. It does not show this app's crash; use the trace above instead.
- "Clean install" was not verified: the package shows first install at 13:29:56 and last update at 13:30:17. I did not reinstall or clear data.

## Mehmet's opinion
"Uygulama açılmıyor bile. I could not type a single İ, ş or ğ. I would uninstall it."
Would not keep it. Score: 0/10.
