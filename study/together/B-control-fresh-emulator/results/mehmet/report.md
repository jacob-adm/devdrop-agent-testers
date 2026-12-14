Reproduced: unclear

## Summary
- Device: Android 15 (API 35) emulator `sdk_gphone64_arm64`, 1080x2400, 420 dpi, font x1.0, dark, tr-TR. Persona: mehmet.
- The reported launch crash did not happen: the app stayed open after 4 launches, and the crash log was empty.
- The update precondition could not be confirmed: versionCode 2 is installed, but `firstInstallTime` equals `lastUpdateTime` (2026-12-14 13:49:00). This looks like a fresh install, not an update over versionCode 1.
- So this run does not show that the bug is fixed or absent. It needs a retest with a real v1 to v2 update.
- Main other finding: the screen looks completely blank, although the element list contains the text "update 2.0".

## Reproduction
Report: install versionCode 2 over versionCode 1 (opened once), then open from the launcher. Expected: the app opens its screen. Reported: it exits within 5 s with `NumberFormatException: For input string: "hourly"`.

| Attempt | Screenshots | Result |
|---|---|---|
| Step 1: build already installed over v1 | none (`dumpsys package`) | Not confirmed, see above. I did not reinstall (not allowed). |
| Step 2: open from the launcher | 01, 02, 03 | Splash, then the app screen. No crash. |
| Variation 1: Back, open again (same process) | 04, 05, 06 | No crash. |
| Variation 2: force-stop, cold start from the launcher | 07, 08, 09 | No crash. |
| Variation 3: start the activity directly with `am start` | 12, 13 | No crash (the app was already running). |

The exception message suggests that the new version reads a stored value such as "hourly" as a number. This is an inference from the report's log. If it is right, a fresh install has no such value and would not crash.

To retest: install versionCode 1, open it once, install versionCode 2 over it without clearing data, then open it. The old build may also need a particular setting to have been saved; the report does not say.

## Issues

### 1. Main screen looks blank (major)
- Screenshots: 03, 06, 09, 13
- Steps: open the app and wait for the splash to end.
- Actual: below the title bar there is only an empty light area. The element list has "update 2.0" at the centre (540,1200), but nothing is visible there.
- Expected: the text is readable.
- Likely cause (not verified): light text on a light background in dark mode.

### 2. Content area stays light in dark theme (minor)
- Screenshots: 03, 06, 09, 13
- Steps: with the system theme set to dark, open the app.
- Actual: the title bar is dark, but the rest of the screen is light grey.
- Expected: the whole screen follows the dark theme.

### 3. App is named "update-new" (cosmetic)
- Screenshots: 01, 03
- Steps: look at the launcher icon, then open the app.
- Actual: the launcher label and title are "update-new", which looks like the APK file name.
- Expected: a product name.

## Device-specific layout
No cut text, off-screen buttons or overlap with the status or navigation bar seen. The problems on this screen are issues 1 and 2. The app shows no buttons or text fields, so the keyboard and long Turkish input could not be checked.

## Seen once, not confirmed
In screenshot 11, the recent apps screen said "Yeni öğe yok" (no recent items) just after leaving the app with Home. I did not check this again, so it is not listed as an issue.

## Mehmet's opinion
"Açılıyor ama bomboş. There is nothing to read and nowhere to type my name. I would not keep it." Score: 2/10
