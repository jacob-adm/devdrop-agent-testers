# App closes at launch (versionCode 1, clean install)

Found by devdrop on Google sdk_gphone64_arm64, Android 15 (API 35).
Build: apks/crash.apk, versionCode 1, installed on a phone that did not have the app.

## Steps
1. The build is already installed.
2. Open the app from the launcher.

## Expected
The app opens its screen.

## Actual
devdrop: running: app exited within 5s: java.lang.RuntimeException: crash at launch

## Crash log (from devdrop's log of that device)
```
12-14 13:29:56.983  1261  1717 E czvx    : 	at czwp.a(:com.google.android.gms@242335038@24.23.35 (190400-646585959):111)
12-14 13:29:56.983  1261  1717 E czvx    : 	at czwc.b(:com.google.android.gms@242335038@24.23.35 (190400-646585959):106)
12-14 13:29:56.983  1261  1717 E czvx    : 	at czwb.i(:com.google.android.gms@242335038@24.23.35 (190400-646585959):3)
12-14 13:29:56.983  1261  1717 E czvx    : 	at czvx.h(:com.google.android.gms@242335038@24.23.35 (190400-646585959):18)
12-14 13:29:56.983  1261  1717 E czvx    : 	at czvx.f(:com.google.android.gms@242335038@24.23.35 (190400-646585959):11)
12-14 13:29:56.983  1261  1717 E czvx    : 	at boey.hj(:com.google.android.gms@242335038@24.23.35 (190400-646585959):1)
12-14 13:29:56.983  1261  1717 E czvx    : 	at bofh.run(:com.google.android.gms@242335038@24.23.35 (190400-646585959):97)
12-14 13:29:56.983  1261  1717 E czvx    : 	at emsz.run(:com.google.android.gms@242335038@24.23.35 (190400-646585959):21)
```
