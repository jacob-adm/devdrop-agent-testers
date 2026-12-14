Reproduced: no

**Summary**
- Device: Pixel 8 emulator (sdk_gphone64_arm64), Android 15, 1080x2400, font x1.0, dark theme, tr-TR.
- The app did not close at launch: first open, reopen after Back, cold start after removing it from recents, and open from the app drawer (02-05, 09-10, 12-13).
- `adb logcat -b crash -d` printed nothing after the first, second, third and fourth launches. No `NumberFormatException` seen.
- Limit: I could not check that versionCode 1 had been installed and opened before this build. I relied on the report's step 1; the screen reads "update 2.0" in the element list.
- Other problem found: the app's only content, "update 2.0", cannot be seen on the screen.

## Reproduction
| Step | Action | Result | Screens |
|---|---|---|---|
| 1 | New build already installed over the old one | Taken as given, not verified | 01 |
| 2 | Open from the launcher | Splash, then the app screen, still open on the next shot | 02, 03 |
| Variation 1 | Back, open again | Opens | 04, 05 |
| Variation 2 | Remove from recents, open again | Opens | 06-10 |
| Variation 3 | Open from the app drawer | Opens | 11-13 |

The report's device matches this one (same emulator image, API 35). The crash quotes the input string "hourly". My inference, not tested: it may be a value saved by the old version. If so, the crash would only happen when the old version had actually saved it, which opening it once on this device may or may not have done. Someone should confirm what was on the device before closing the report.

## Issues

### 1. Main screen looks empty: "update 2.0" is invisible (major)
- Screens: 03, 05, 10, 13
- Steps: with the phone in dark theme, open the app.
- Actual: dark title bar, then a blank off-white area. The element list reports the text "update 2.0" at the centre (540,1200), but nothing is visible there.
- Expected: the text is readable against its background.
- Likely cause (inference): light dark-theme text on a light background. Light theme was not tested, and pixel colours were not measured.

### 2. App is named "update-new" (cosmetic)
- Screens: 01, 03
- Steps: look at the launcher icon and the title bar.
- Actual: "update-new", which looks like a build file name. The icon is the default Android one.
- Expected: a product name and icon.

## Device-specific layout problems
- No cut text, off-screen buttons or overlapping elements seen. The screen has no buttons or text fields.
- Dark theme is only half applied: dark title bar, light body (issue 1).

## Persona goal
Not possible: there is no text field, so Turkish characters, emoji and long text could not be tried.

## Mehmet's opinion
"Açılıyor, çökmüyor, ama ekranda hiçbir şey göremiyorum." (It opens and does not crash, but I see nothing on the screen.) "I would not keep it." Score: 2/10
