# mehmet: dev.devdrop.proof.settings ("settings-new")

## Summary
- Device: Pixel 8, Android 15, 1080x2400, font x1.0, dark theme, tr-TR.
- The app is a single screen with a title bar and two lines of text: "Settings 2.0" and "Refreshing every 60 minutes".
- **Goal not testable:** there are no text fields, so Turkish characters, emoji and very long text were not tried.
- Fit: no cut text, off-screen elements or broken layout seen in portrait. The problems are theme, language and missing content.
- No crash seen across first open, taps, swipe, long press, Back, reopen and resume from recents.

## Issues (most severe first)

### 1. The content area stays light in dark theme (major)
- Screenshots: 03-07, 09-12
- Steps: with the system in dark theme (`cmd uimode night` reports "yes"), open the app.
- Actual: the title bar is dark, but everything below it is a near-white background.
- Expected: a dark background with light text.

### 2. Screen text is in English on a Turkish phone (major)
- Screenshots: 03-07, 09-12
- Steps: with the phone language set to tr-TR, open the app.
- Actual: "Settings 2.0" and "Refreshing every 60 minutes" are in English, while the phone's own screens are in Turkish (01).
- Expected: Turkish text, if Turkish is meant to be supported.

### 3. "Settings" screen offers no settings (major, confirm whether intended)
- Screenshots: 03-07
- Steps: open the app, then tap each line, swipe up and long-press the middle of the screen.
- Actual: nothing responds. The 60-minute refresh interval cannot be changed, and there is no field, button or menu.
- Expected: controls to change the settings, or a title and text that make clear this is information only.

### 4. Placeholder app name and icon (minor)
- Screenshots: 01, 02, 03, 11
- Steps: look at the home screen icon, then open the app.
- Actual: the name is "settings-new" and the icon is the default Android robot on a grid. The home screen element list gives the name as "settings-new".
- Expected: a product name and its own icon.

### 5. Grey text looks faint (cosmetic)
- Screenshots: 03, 12
- Actual: both lines are mid-grey on off-white and look like disabled text. This is a visual judgement; the contrast ratio was not measured.
- Expected: the normal primary text colour.

## Device-specific layout problems
- **Cut text:** none seen.
- **Off-screen buttons:** none seen; the app has no buttons.
- **Status bar, camera area and home bar:** no overlap seen.
- **Broken layout:** none. The large empty area below the two lines follows from the lack of content.
- **Dark theme:** see issue 1.
- The `accessibility check` warning on 01 and 08 (date widget under 48 dp) belongs to the Android home screen, not the app.

## Not tested
- Text input of any kind (no fields). Note that `scripts/android/type.py` strips accents and non-ASCII characters, so it could not have entered İ, ş, ğ or emoji correctly: "İ" and "ş" become "I" and "s", and emoji are dropped. A future run on an app with fields needs another input method.
- Landscape, other font sizes, and behaviour with the network turned off.
- Whether the content really refreshes every 60 minutes.

## Notes on this run
- The app was not open at the start (home screen, 01), so I opened it from its icon.
- 02 shows the splash screen although its element list already shows the app. This is capture timing, not counted as a bug.
- I stopped before the 30-action budget because there was nothing else to interact with.

## Mehmet's opinion
"I came to type my name with İ, ş and ğ, and there is nowhere to type anything. The screen says Settings but I cannot set anything, it is in English, and it lights up my face in dark mode. Nothing crashed and nothing is cut off, but I would not keep it."

**Score: 3/10**
