# mehmet: dev.devdrop.proof.settings ("settings-old") 1.0

- Device: Pixel 8 (1080x2400), Android 15, font scale x1.0, system theme dark, tr-TR (theme, scale, locale and OS version checked on the device).
- The app is one screen: a title, one label and one field, "Refresh every (minutes)".
- Worst problem: the minutes field accepts any text (`-5abc`) and keeps it after the app is fully closed.
- At x1.0 nothing is cut or off screen on the normal view; the app ignores dark theme and Turkish.
- No crash was logged. **Real İ, ş, ğ were not tested** (see "Not tested").

## Issues

### 1. Minutes field accepts and saves invalid values (major)
- Screenshots: 18, 23, 24 (also 06, 09, 10 for other text)
- Steps: tap the field, replace the content with `-5abc`, leave the app, force-stop it, open it again.
- Actual: `-5abc` is accepted with no message and is still there after reopening. Names, emoji and long text can also be entered. A full text keyboard opens (06), not a number pad.
- Expected: a number pad, only positive whole numbers within a sensible range, and a message for anything else.

### 2. Field takes many lines with no length limit (minor)
- Screenshots: 10, 11, 16
- Steps: enter about 230 characters, then press Enter many times.
- Actual: Enter adds new lines and the field grows to fill the screen. It then scrolls inside itself.
- Expected: a single-line field with a short maximum length and a "Done" key.

### 3. Dark theme is ignored (minor)
- Screenshots: 03, 27
- Steps: set the system to dark and open the app.
- Actual: the top bar is dark, but the whole content area is near-white.
- Expected: a dark content area.

### 4. No Turkish translation (minor)
- Screenshots: 03, 27
- Steps: set the device to tr-TR and open the app.
- Actual: "Settings 1.0" and "Refresh every (minutes):" are in English.
- Expected: Turkish text.

### 5. No save button or confirmation (minor)
- Screenshots: 18, 23
- Steps: change the value and leave.
- Actual: nothing says whether or when it was saved. It was in fact kept.
- Expected: a Save button or a short "saved" message.

### 6. Development name shown to users (minor)
- Screenshots: 01, 03
- Actual: the launcher icon and the top bar say "settings-old", with a default-looking Android icon.
- Expected: the product's name and icon.

### 7. Field touch target under 48 dp (minor, accessibility)
- Screenshots: 03, 06, 18, 27
- Actual: the field is 45 dp high.
- Expected: at least 48 dp. It did not stop any task.

## Layout on this device
- Normal view (03, 27): no cut text, no off-screen controls, no overlap with the status or gesture bar. There are no buttons.
- With the keyboard open and very long content (11): the window shifts up, so the top bar and label leave the screen while typing. They come back once the keyboard closes (16). Cosmetic, and only with input that should not be allowed (issues 1 and 2).

## Mehmet's opinion
"Tek bir kutu var, ona da ne yazsam kabul ediyor. `-5abc` dakikada bir mi yenileyecek? Telefonum koyu temada ama ekran bembeyaz, yazılar da İngilizce. Bu haliyle tutmam."
(There is one box and it takes whatever I type. Will it refresh every `-5abc` minutes? My phone is dark but the screen is white, and it is all English. I would not keep it like this.)

**Score: 3/10**

## Not tested, and notes on the run
- **Turkish letters:** `scripts/android/type.py` strips accents, so "İsmail Şağlam" arrived as "Ismail Saglam" (06). That is the tool, not the app. The on-screen keyboard showed no İ, ş or ğ keys and I did not try long-press. Emoji entered from the keyboard displayed correctly (09).
- Whether emoji or long text survive a restart was not checked.
- What the refresh value actually controls is not visible in the app, so the effect of an invalid value is unknown.
- No network-dependent or empty-list screen was seen.
- The app was not open at the start; I opened it from the home screen.
- Besides the listed tools I used `adb shell am force-stop` (app data was not cleared), key combinations for select-all, and read-only `pm` / `dumpsys` / settings queries.
- Screenshot 15 was taken during the keyboard-closing animation and is not counted as a finding.
- The field was left empty, showing the grey "60" as at the start.
