Reproduced: yes

## Summary
- Device: Pixel 8 profile emulator (sdk_gphone64_arm64), Android 15 (API 35), 1080x2400, font x1.0, dark, tr-TR.
- App: dev.devdrop.proof.update, versionCode 2 (2.0). Install and update times differ (13:46:46 and 13:47:06), so it was installed over an earlier install.
- Opening it from the launcher crashed it with `NumberFormatException: For input string: "hourly"`, as reported.
- It crashed again on a second launch, and Android showed "update-new sürekli olarak duruyor" (keeps stopping).
- No app screen ever appeared, so the persona goal (Turkish text, emoji, long text) and the app's layout could not be tested.

## Steps followed
1. Build already installed over the previous version. I did not reinstall or clear data, and did not see the old version being opened (stated by the report).
2. Opened the app drawer (02) and tapped "update-new" (03): the app closed and the drawer stayed on screen.
3. Extra launch to capture the start of the crash log (04): same crash, with the system dialog.

## Issues

### 1. Blocker: app crashes at every launch after the update
- Screenshots: 02, 03, 04
- Steps: with versionCode 2 installed over versionCode 1, open the app from the launcher.
- Actual: it closes before showing a screen. It happened on 2 of 2 launches.
- Expected: the app opens its screen.
- Crash log (second launch):
```
12-14 13:47:50.265  7161  7161 E AndroidRuntime: FATAL EXCEPTION: main
12-14 13:47:50.265  7161  7161 E AndroidRuntime: Process: dev.devdrop.proof.update, PID: 7161
12-14 13:47:50.265  7161  7161 E AndroidRuntime: java.lang.RuntimeException: Unable to start activity ComponentInfo{dev.devdrop.proof.update/dev.devdrop.proof.update.Main}: java.lang.NumberFormatException: For input string: "hourly"
...
12-14 13:47:50.265  7161  7161 E AndroidRuntime: Caused by: java.lang.NumberFormatException: For input string: "hourly"
12-14 13:47:50.265  7161  7161 E AndroidRuntime: 	at java.lang.Integer.parseInt(Integer.java:790)
12-14 13:47:50.265  7161  7161 E AndroidRuntime: 	at java.lang.Integer.parseInt(Integer.java:908)
12-14 13:47:50.265  7161  7161 E AndroidRuntime: 	at dev.devdrop.proof.update.Main.onCreate(Main.java:6)
```
- Likely cause (inferred from the trace, not checked in code): the old version saved a text value such as "hourly", and version 2 reads it as a number at `Main.java:6`.

### 2. Cosmetic: launcher shows "update-new" with the default Android icon
- Screenshots: 02, 04
- Actual: the app is listed as "update-new", which looks like a file name, with a generic icon.
- Expected: a product name and its own icon. This may be intended if it is only a test build.

## Device-specific layout problems
None found. The app never drew a screen, so its layout is untested on this device, not confirmed to be correct. The launcher label and the system crash dialog fit.

## Persona opinion (Mehmet)
"Güncellemeden sonra uygulama hiç açılmıyor. İ, ş, ğ denemeye sıra bile gelmedi. Böyle kalırsa silerim."
(After the update the app does not open at all. I never got to try İ, ş, ğ. If it stays like this, I delete it.)

Keep the app: no. Score: 1/10.
