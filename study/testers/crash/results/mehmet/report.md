# Test report: mehmet, Android

**Device:** Pixel 8, Android 15, font scale x1.0, dark theme, tr-TR. **App:** dev.devdrop.proof.crash 1.0 (versionCode 1).
**Result:** blocker. The app crashed at launch on both attempts, and no app screen beyond the splash was seen.
**Goal not reached:** no text field could be tried (Turkish characters, emoji, very long text).
**Layout on this device:** not testable, because the app's main screen never appeared.
**Stopped early:** after the second crash, as the mission rules allow. 2 launch attempts.

## Issues

### 1. App crashes at launch, every time tried (blocker)
- **Screenshots:** 01 (home screen), 02 (splash, first attempt), 03 (system crash dialog, second attempt)
- **Steps:** on the home screen, tap the "crash" icon. After it fails, tap the icon again.
- **Actual:** the splash icon shows, then the process dies. After the second attempt Android shows "crash sürekli olarak duruyor" ("crash keeps stopping") with "Uygulama bilgileri" and "Uygulamayı kapat".
- **Expected:** the app opens its first screen.
- **Evidence:** 2 of 2 launches threw the same exception (13:05:42, PID 5778; 13:05:50, PID 5881):

```
FATAL EXCEPTION: main
Process: dev.devdrop.proof.crash
java.lang.RuntimeException: Unable to start activity ComponentInfo{dev.devdrop.proof.crash/dev.devdrop.proof.crash.Main}: java.lang.RuntimeException: crash at launch
Caused by: java.lang.RuntimeException: crash at launch
    at dev.devdrop.proof.crash.Main.onCreate(Main.java:6)
```

- **Where to look:** `Main.onCreate`, `Main.java` line 6. The message "crash at launch" suggests the exception is thrown on purpose, for example in a test build. This is an inference from the message and package name; the source was not read.

## Device-specific layout problems
None observed, and none ruled out. No app screen rendered, so cut text, off-screen buttons, keyboard overlap and dark mode contrast were not checked. The splash icon (02) is centred and whole.

## Not tested
- Onboarding, main screen, text fields, error and empty states, accessibility of app controls.
- Other locales, themes or a cleared app state (app data was not cleared, per the rules).
- **Tool limit for the next run:** `scripts/android/type.py` strips accents and non-ASCII characters. "ş" and "ğ" would arrive as "s" and "g", "İ" as "I", and emoji would be dropped. This persona's goal needs another input method even once the crash is fixed.

## Persona's opinion
"I wanted to type my name with İ, ş and ğ and then throw strange things at the fields. I never got a field. I tapped it twice, it died twice, and my phone told me it keeps stopping. I would uninstall it."

**Keep the app?** No. **Score: 1/10**
