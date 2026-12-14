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
12-14 13:36:58.805  2655  2655 E AndroidRuntime: FATAL EXCEPTION: main
12-14 13:36:58.805  2655  2655 E AndroidRuntime: Process: dev.devdrop.proof.crash, PID: 2655
12-14 13:36:58.805  2655  2655 E AndroidRuntime: java.lang.RuntimeException: Unable to start activity ComponentInfo{dev.devdrop.proof.crash/dev.devdrop.proof.crash.Main}: java.lang.RuntimeException: crash at launch
12-14 13:36:58.805  2655  2655 E AndroidRuntime: 	at android.app.ActivityThread.performLaunchActivity(ActivityThread.java:4048)
12-14 13:36:58.805  2655  2655 E AndroidRuntime: 	at android.app.ActivityThread.handleLaunchActivity(ActivityThread.java:4235)
12-14 13:36:58.805  2655  2655 E AndroidRuntime: 	at android.app.servertransaction.LaunchActivityItem.execute(LaunchActivityItem.java:112)
12-14 13:36:58.805  2655  2655 E AndroidRuntime: 	at android.app.servertransaction.TransactionExecutor.executeNonLifecycleItem(TransactionExecutor.java:174)
12-14 13:36:58.805  2655  2655 E AndroidRuntime: 	at android.app.servertransaction.TransactionExecutor.executeTransactionItems(TransactionExecutor.java:109)
```
