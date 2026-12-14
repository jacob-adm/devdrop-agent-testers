# QA report: mehmet, dev.devdrop.proof.update

**Device:** Pixel 8, Android 15, font x1.0, dark theme, tr-TR (1080x2400).
**Result:** the app opens to one screen with a title bar ("update-new") and an empty body.
**Main problem:** the only content, "update 2.0", is in the UI tree but is not visible on screen.
**Persona goal:** not testable, because no text fields, buttons or other screens were found.
**Stability:** no crashes or errors were logged, including after Back and reopening.

## Issues (most severe first)

### 1. The screen's only content, "update 2.0", cannot be seen (blocker)
- **Screenshots:** 03, 04, 05, 06, 09
- **Steps:** Open "update-new" from the home screen and wait for it to load.
- **Actual:** The body below the title bar is completely blank. Tapping it (05), swiping down (06) and reopening the app (09) change nothing.
- **Expected:** "update 2.0" is readable below the title bar.
- **Evidence:** `03.xml` shows a TextView with text "update 2.0" and bounds `[0,0][1080,2400]`, the full screen. The title bar covers `[0,0][1080,279]`.
- **Likely cause (not verified):** The text is drawn at the top left of the view, behind the status and title bars, because the layout does not apply window insets. Android 15 enforces edge-to-edge for apps targeting SDK 35. A text colour too close to the background could also contribute. Check the layout and colour in the source.
- **Note:** The `centre=(540,1200)` that `screen.py` prints is the middle of the view, not where the text is drawn.

### 2. Dark theme is only partly applied (minor)
- **Screenshots:** 03 to 06, 09
- **Steps:** With the phone in dark theme, open the app.
- **Actual:** The status and title bars are dark, but the whole body is very light grey.
- **Expected:** A dark body that matches the system theme.

## Device-specific layout problems (Pixel 8, Android 15)
- **Cut or hidden text:** "update 2.0" is not visible (issue 1, screenshots 03 to 09).
- **Off-screen or hidden buttons:** none found; the app shows no buttons.
- **Title bar and gesture bar:** the title "update-new" fits and is not cut. Nothing visible collides with the gesture bar.

## Not tested
- **Turkish characters, emoji and very long text:** there are no text fields. Note for later runs: `scripts/android/type.py` strips accents and non-ASCII characters, so İ, ş, ğ and emoji cannot be entered with it as written (İ and ş lose their marks, emoji are dropped).
- **Keyboard overlap, wrong input, empty lists, onboarding:** none of these exist in the screens reached.
- **No network:** no network-dependent feature was visible, and the connection was not changed.
- **Large text:** this run used x1.0 only.

## Other observations
- Screenshots 02 and 08 were taken mid-launch and still show the home screen. This is capture timing, not an app bug.
- The accessibility warning on 01 and 07 is for the home-screen date widget, not this app.
- The app uses what looks like the default Android icon, and "update-new" reads like an internal name. Worth checking before a release.

## Mehmet's opinion
"I opened it and got a title and a blank page. There was nothing to type into, so I couldn't even try my İ and ğ. In dark mode the big light screen is annoying. I would uninstall it. **2/10.**"
