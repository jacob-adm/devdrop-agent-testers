# App closes at launch after updating to versionCode 2

Found by devdrop on Google sdk_gphone64_arm64, Android 15 (API 35).
Build: apks/update-new.apk, installed over the previous version (versionCode 1) that had been opened once.

## Steps
1. The new build is already installed over the previous version.
2. Open the app from the launcher.

## Expected
The app opens its screen.

## Actual
devdrop: running: app exited within 5s: java.lang.NumberFormatException: For input string: "hourly"

## Crash log (from devdrop's log of that device)
```
12-14 13:46:41.580  3494  3494 E AndroidRuntime: FATAL EXCEPTION: main
12-14 13:46:41.580  3494  3494 E AndroidRuntime: Process: dev.devdrop.proof.update, PID: 3494
12-14 13:46:41.580  3494  3494 E AndroidRuntime: java.lang.RuntimeException: Unable to start activity ComponentInfo{dev.devdrop.proof.update/dev.devdrop.proof.update.Main}: java.lang.NumberFormatException: For input string: "hourly"
12-14 13:46:41.580  3494  3494 E AndroidRuntime: 	at android.app.ActivityThread.performLaunchActivity(ActivityThread.java:4048)
12-14 13:46:41.580  3494  3494 E AndroidRuntime: 	at android.app.ActivityThread.handleLaunchActivity(ActivityThread.java:4235)
12-14 13:46:41.580  3494  3494 E AndroidRuntime: 	at android.app.servertransaction.LaunchActivityItem.execute(LaunchActivityItem.java:112)
12-14 13:46:41.580  3494  3494 E AndroidRuntime: 	at android.app.servertransaction.TransactionExecutor.executeNonLifecycleItem(TransactionExecutor.java:174)
12-14 13:46:41.580  3494  3494 E AndroidRuntime: 	at android.app.servertransaction.TransactionExecutor.executeTransactionItems(TransactionExecutor.java:109)
```
