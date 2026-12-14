"""Build the four APKs for the devdrop proof, without Gradle.

hello.apk       - opens and stays open
crash.apk       - throws in onCreate: dies right after launch
update-old.apk  - versionCode 1: saves a setting in the old format (a word)
update-new.apk  - versionCode 2: reads that setting as a number. On a clean
                  install there is no setting and it starts; installed over
                  update-old.apk it throws NumberFormatException at launch.
settings-old.apk - versionCode 1: a "Refresh every (minutes)" text field that
                  saves whatever is typed, unchecked. Nothing is saved until
                  someone types.
settings-new.apk - versionCode 2: reads that saved value as a number. Starts
                  on a clean install, and over settings-old.apk when nothing
                  was typed; throws at launch when non-digits were typed.
Usage: python3 -I build.py OUT_DIR [APP ...]   (no APP: the first four)
"""
import os
import subprocess
import sys
import tempfile
import zipfile

SDK = os.path.expanduser("~/Library/Android/sdk")


def sh(*argv):
    r = subprocess.run(argv, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"failed: {' '.join(argv)}\n{r.stdout}{r.stderr}")


def newest(path):
    return os.path.join(path, sorted(os.listdir(path))[-1])


BT = newest(os.path.join(SDK, "build-tools"))
JAR = os.path.join(newest(os.path.join(SDK, "platforms")), "android.jar")

HEAD = """package {pkg};
public class Main extends android.app.Activity {{
    @Override protected void onCreate(android.os.Bundle b) {{
        super.onCreate(b);
        android.content.SharedPreferences p = getSharedPreferences("settings", 0);
{body}
        android.widget.TextView t = new android.widget.TextView(this);
        t.setTextSize(28);
        t.setTextColor(0xFF000000);
        t.setPadding(48, 48, 48, 48);
        t.setText("{label}");
        setContentView(t);
    }}
}}
"""
APPS = {
    "hello": ("dev.devdrop.proof.hello", 1, "", "hello 1.0"),
    "crash": ("dev.devdrop.proof.crash", 1, '        if (true) throw new RuntimeException("crash at launch");', "never shown"),
    "update-old": ("dev.devdrop.proof.update", 1,
                   '        p.edit().putString("refresh", "hourly").commit();', "update 1.0 (saved refresh=hourly)"),
    "update-new": ("dev.devdrop.proof.update", 2,
                   '        int minutes = Integer.parseInt(p.getString("refresh", "60"));', "update 2.0"),
}
# settings-old/-new: full Java bodies; targetSdk 34 so the screen is not drawn under the bars
SETTINGS_OLD = """package dev.devdrop.proof.settings;
public class Main extends android.app.Activity {
    @Override protected void onCreate(android.os.Bundle b) {
        super.onCreate(b);
        final android.content.SharedPreferences p = getSharedPreferences("settings", 0);
        android.widget.LinearLayout l = new android.widget.LinearLayout(this);
        l.setOrientation(android.widget.LinearLayout.VERTICAL);
        l.setPadding(48, 48, 48, 48);
        android.widget.TextView t = new android.widget.TextView(this);
        t.setTextSize(24);
        t.setText("Settings 1.0\\n\\nRefresh every (minutes):");
        l.addView(t);
        android.widget.EditText e = new android.widget.EditText(this);
        e.setText(p.getString("refresh", ""));
        e.setHint("60");
        e.addTextChangedListener(new android.text.TextWatcher() {
            public void beforeTextChanged(CharSequence s, int a, int c, int d) {}
            public void onTextChanged(CharSequence s, int a, int c, int d) {}
            public void afterTextChanged(android.text.Editable s) { p.edit().putString("refresh", s.toString()).commit(); }
        });
        l.addView(e);
        setContentView(l);
    }
}
"""
SETTINGS_NEW = """package dev.devdrop.proof.settings;
public class Main extends android.app.Activity {
    @Override protected void onCreate(android.os.Bundle b) {
        super.onCreate(b);
        android.content.SharedPreferences p = getSharedPreferences("settings", 0);
        String saved = p.getString("refresh", "");
        int minutes = saved.isEmpty() ? 60 : Integer.parseInt(saved);
        android.widget.TextView t = new android.widget.TextView(this);
        t.setTextSize(24);
        t.setPadding(48, 48, 48, 48);
        t.setText("Settings 2.0\\n\\nRefreshing every " + minutes + " minutes");
        setContentView(t);
    }
}
"""
SPECIAL = {"settings-old": ("dev.devdrop.proof.settings", 1, SETTINGS_OLD),
           "settings-new": ("dev.devdrop.proof.settings", 2, SETTINGS_NEW)}
MANIFEST = """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="{pkg}">
  <application android:label="{name}" android:hasCode="true">
    <activity android:name=".Main" android:exported="true">
      <intent-filter>
        <action android:name="android.intent.action.MAIN"/>
        <category android:name="android.intent.category.LAUNCHER"/>
      </intent-filter>
    </activity>
  </application>
</manifest>
"""


def main(out, names=None):
    names = names or list(APPS)
    out = os.path.abspath(out)
    os.makedirs(out, exist_ok=True)
    work = tempfile.mkdtemp(prefix="devdrop-proof-")
    ks = os.path.join(work, "key.jks")
    sh("keytool", "-genkeypair", "-keystore", ks, "-alias", "k", "-keyalg", "RSA", "-keysize", "2048",
       "-validity", "10000", "-storepass", "devdrop", "-keypass", "devdrop", "-dname", "CN=devdrop proof")
    for name in names:
        if name in SPECIAL:
            pkg, code, java = SPECIAL[name]; target = "34"
        else:
            pkg, code, body, label = APPS[name]; target = "35"
            java = HEAD.format(pkg=pkg, body=body, label=label)
        d = os.path.join(work, name)
        src = os.path.join(d, "src", *pkg.split("."))
        os.makedirs(src)
        with open(os.path.join(src, "Main.java"), "w") as f:
            f.write(java)
        sh("javac", "--release", "11", "-classpath", JAR, "-d", os.path.join(d, "classes"), os.path.join(src, "Main.java"))
        classes = [os.path.join(dp, n) for dp, _, ns in os.walk(os.path.join(d, "classes")) for n in ns]
        sh(os.path.join(BT, "d8"), "--min-api", "21", "--lib", JAR, "--output", d, *classes)
        man = os.path.join(d, "AndroidManifest.xml")
        with open(man, "w") as f:
            f.write(MANIFEST.format(pkg=pkg, name=name))
        raw = os.path.join(d, "raw.apk")
        sh(os.path.join(BT, "aapt2"), "link", "-o", raw, "-I", JAR, "--manifest", man, "--min-sdk-version", "23",
           "--target-sdk-version", target, "--version-code", str(code), "--version-name", f"{code}.0")
        with zipfile.ZipFile(raw, "a") as z:
            z.write(os.path.join(d, "classes.dex"), "classes.dex")
        aligned = os.path.join(d, "aligned.apk")
        sh(os.path.join(BT, "zipalign"), "-f", "-p", "4", raw, aligned)
        sh(os.path.join(BT, "apksigner"), "sign", "--ks", ks, "--ks-pass", "pass:devdrop", "--key-pass",
           "pass:devdrop", "--out", os.path.join(out, f"{name}.apk"), aligned)
        print(f"built {name}.apk ({pkg}, versionCode {code})")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
