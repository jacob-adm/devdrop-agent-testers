"""Builds evidence.html from the runs' own files. Text is copied, not retyped.
Paths inside the proof folder are shown relative to it."""
import html, json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
e = html.escape
def rel(s): return s.replace(D + "/", "")
def read(p): return rel(open(os.path.join(D, p)).read())
def c(l):
    if l.startswith("$ "): return "cmd"
    if l.startswith("## "): return "h"
    if l.startswith("failed"): return "bad"
    if l.startswith("ok "): return "ok"
    if l.startswith(("[exit", "# ")): return "dim"
    return ""
def pre(lines, cls=None):
    return "<pre>" + "\n".join(f'<span class="{cls or c(l)}">{e(l)}</span>' for l in lines) + "</pre>"
def note(s): return f'<div class="note">{e(s)}</div>'
def sub(s): return f'<div class="sub">{e(s)}</div>'
def shots(items):
    return '<div class="shots">' + "".join(
        f'<figure><img src="{p}"><figcaption>{cap}</figcaption></figure>' for p, cap in items) + "</div>"
P = []
# ---------- PART 1
P.append('<div class="band dd">PART 1 · devdrop on its own (two emulators, Android 15 and 17)</div>')
T = read("out/transcript.txt").splitlines()
P.append(note("out/transcript.txt, unedited from section 2 on:"))
P.append(pre(T[next(i for i, l in enumerate(T) if l.startswith("## 2.")):]))
# ---------- PART 2
P.append('<div class="band mat">PART 2 · mobile-agent-testers on its own (its own script, unmodified, on a wiped Android 15 emulator)</div>')
cmd = ['$ PERSONA=mehmet DEVICE="Pixel 8, Android 15" THEME=dark LOCALE=tr-TR MODEL=sonnet \\',
       '    BRIEF=AGENT_BRIEF.md bash scripts/android/run_agent.sh',
       '# shortened: the full command, with every setting, is in run-testers.sh']
for app, label in (("crash", "crash.apk: the app that crashes on start"),
                   ("update-new", "update-new.apk: the new build, on an emulator that never had the old one")):
    run = read(f"testers/{app}/run.txt").splitlines()
    fj = read(f"testers/{app}/results/mehmet/findings.json").strip().splitlines()
    rep = [l for l in read(f"testers/{app}/results/mehmet/report.md").splitlines() if l.startswith(("**Result:**", "**Stability:**"))]
    P.append(sub(label))
    P.append(note("Before the run, my check that the emulator is empty:"))
    P.append(pre(["$ adb shell pm list packages -3 | tr -d '\\r' | grep -c .   # apps installed on the emulator",
                  run[0].replace("fresh emulator: ", "").split()[0]]))
    P.append(note("▶ mobile-agent-testers starts here. Its script installs the app, sets the persona's phone, then its AI agent uses the app:"))
    P.append(pre(cmd) + pre(run[1:], "out"))
    P.append(note("▶ What the mobile-agent-testers agent reported (its own files, unedited):"))
    P.append(pre(["$ cat results/mehmet/findings.json"]) + pre(fj, "out")
             + pre(["$ grep -E 'Result|Stability' results/mehmet/report.md"]) + pre(rep, "out"))
P.append(note("▶ Screenshots the mobile-agent-testers agent took during those two runs. The phone is in Turkish and dark mode because that is the persona's phone:"))
P.append(shots([
    ("testers/crash/results/mehmet/03.png",
     "<b>crash.apk.</b> The agent tapped the app twice and it died both times. Android's crash dialog: "
     "<i>crash sürekli olarak duruyor</i> = \"crash keeps stopping\" (\"crash\" is the app's name)."),
    ("testers/update-new/results/mehmet/03.png",
     "<b>update-new.apk, fresh phone.</b> The app opens and stays open: no crash. \"update-new\" is the app's name. "
     "The text \"update 2.0\" should show below it but cannot be seen: a bug in my test app, which the agent found."),
]))
# ---------- PART 3
P.append('<div class="band both">PART 3 · together: devdrop\'s output feeds mobile-agent-testers</div>')
P.append('<div class="flow"><span class="fdd">devdrop --json</span> → <span class="fglue">feed.py</span> → '
         '<span class="fglue">bug_report.md</span> → <span class="fmat">mobile-agent-testers, reproduce mode</span> → '
         '<span class="fmat">"Reproduced: yes / no / unclear"</span></div>')
nlines = sum(1 for _ in open(os.path.join(D, "feed.py")))
P.append(note(f"devdrop finds the crash and writes JSON. feed.py ({nlines} lines, in this folder) turns that JSON and the app's crash lines from devdrop's log "
              "into bug_report.md, the input of mobile-agent-testers' reproduce mode (briefs/reproduce.md). When devdrop reports no failure, feed.py writes nothing "
              "and the pipeline stops. For an update, devdrop also sets the phone up: the old version, opened once. Then mobile-agent-testers' own script "
              "installs the build and its agent checks the report."))
def run_section(R, title, devdrop_note, setup_note):
    T_ = read(f"{R}/transcript.txt").splitlines()
    i_feed = next(i for i, l in enumerate(T_) if l.startswith("$ python3 -I feed.py"))
    i_pm = next((i for i, l in enumerate(T_) if l.startswith("$ adb shell pm list")), len(T_))
    i_back = next((i for i, l in enumerate(T_) if l.startswith("# devdrop puts")), i_pm)
    P.append(sub(title))
    P.append(note(devdrop_note)); P.append(pre(T_[:i_feed]))
    j = json.load(open(os.path.join(D, R, "devdrop.json")))["results"][0]
    P.append(note("② devdrop's output. devdrop.json, excerpt: the fields feed.py reads (full file in " + R + "/devdrop.json):"))
    P.append(pre(json.dumps({x: (rel(j[x]) if isinstance(j.get(x), str) else j.get(x)) for x in
                             ("result", "stage", "reason", "installed", "log", "artifact", "os_version", "api") if x in j}, indent=2).splitlines(), "out"))
    P.append(note("③ feed.py turns devdrop's output into a bug report for mobile-agent-testers:"))
    P.append(pre(T_[i_feed:i_back]))
    bug = os.path.join(D, R, "bug_report.md") if os.path.exists(os.path.join(D, R, "bug_report.md")) else os.path.join(D, "together/bug_report.md")
    if i_pm < len(T_):
        P.append(note("bug_report.md, as feed.py wrote it, unedited:"))
        P.append(pre(rel(open(bug).read()).rstrip().splitlines(), "out"))
        if i_back < i_pm:
            P.append(note(setup_note)); P.append(pre(T_[i_back:i_pm]))
        P.append(note("⑤ ▶ mobile-agent-testers takes over, with that bug_report.md:"))
        P.append(pre(T_[i_pm:] + ["# shortened: the full command is in the run script"]))
        P.append(note("⑥ ▶ What the mobile-agent-testers agent reported (its own file, unedited):"))
        P.append(pre(["$ cat results/mehmet/findings.json"]) + pre(read(f"{R}/results/mehmet/findings.json").strip().splitlines(), "out"))
A = "together/A-devdrop-feeds-testers"
run_section(A, "Run A · update crash: devdrop → mobile-agent-testers, one wiped Android 15 emulator",
            "① devdrop: the old version (opened and watched), then the new one over it, with --json:",
            "④ devdrop sets the phone up for the tester: the old version again, opened and watched:")
B = "together/B-control-fresh-emulator"
P.append(sub("Run B, control: the same bug_report.md on a wiped emulator that never had the old version"))
P.append(note("If the agent only repeated the report, it would say yes here too."))
P.append(pre(read(f"{B}/transcript.txt").strip().splitlines() + ["# shortened: the full command is in run-together.sh"]))
P.append(pre(["$ cat results/mehmet/findings.json"]) + pre(read(f"{B}/results/mehmet/findings.json").strip().splitlines(), "out"))
C = "together/C-crash-on-start"
run_section(C, "Run C · crash on start: devdrop → mobile-agent-testers, one wiped Android 15 emulator",
            "① devdrop: the build on a clean install, with --json:", "")
Dd = "together/D-hidden-text"
P.append(sub("Run D · hidden text: devdrop passes the build, so there is nothing to hand over"))
P.append(note("devdrop checks that the app keeps running. The app does keep running, so devdrop reports ok and feed.py writes no bug report:"))
P.append(pre(read(f"{Dd}/transcript.txt").strip().splitlines()))
P.append(note("▶ Screenshots from Part 3. The first two were taken by the mobile-agent-testers agent; the third by devdrop:"))
P.append(shots([
    (f"{A}/results/mehmet/04.png", "<b>Run A.</b> After devdrop put the old version on the phone, the agent installed the update and opened it twice. "
                                   "Android: <i>update-new sürekli olarak duruyor</i> = \"update-new keeps stopping\". <b>Reproduced: yes.</b>"),
    (f"{B}/results/mehmet/13.png", "<b>Run B, control.</b> Same report, but this phone never had the old version. The app opens after 4 launches. "
                                   "The agent saw the install was not an update and answered <b>unclear</b>, not yes."),
    (f"{Dd}/devdrop-shots/emulator-5554.png", "<b>Run D, devdrop's own screenshot.</b> The same blank screen. devdrop saved it, but it checks that the app runs, "
                                              "not what it shows, so it reported ok."),
]))
# ---------- PART 4
P.append('<div class="band none">PART 4 · a combined run that did not catch the crash</div>')
P.append(note("devdrop's docs say some update crashes need something the user saved, made \"by hand or with your own UI test\". This tried the agent as that "
              "UI test, the other way round: mobile-agent-testers' output (the data its agent leaves on the phone) feeds devdrop. settings-old saves whatever "
              "is typed in a minutes field; settings-new reads it as a number."))
for R, title in (("settings/E0-devdrop-alone", "E0 · devdrop alone: old version opened, new one over it, nobody types"),
                 ("settings/E1-testers-alone", "E1 · mobile-agent-testers alone: the new version on a wiped emulator"),
                 ("settings/E2-testers-feed-devdrop", "E2 · together: the agent explores the old version, then devdrop installs the new one over what it left")):
    P.append(sub(title)); P.append(pre(read(f"{R}/transcript.txt").strip().splitlines()))
P.append(note("Result: not caught. The agent typed -5abc and other text, and reported \"Minutes field accepts and saves invalid values such as -5abc\" as major, "
              "but it cleared the field before it finished (its report: “The field was left empty, showing the grey \"60\" as at the start”). The new version "
              "reads an empty value as 60, so it started and devdrop reported ok."))
P.append(note("Earlier attempts are kept, unedited, in together-first-glue/ (an older feed.py that let unrelated log lines into the bug report) and "
              "together-attempt2-race/ (my script launched the old version without --logs, so it was replaced before it saved its setting; devdrop then "
              "correctly reported ok and the tester ran without a report)."))
doc = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
body{margin:0;background:#0d1117;font:15px/1.45 Menlo,monospace;color:#c9d1d9;padding:20px 32px;width:1640px}
pre{margin:2px 0 10px;white-space:pre-wrap}
.cmd{color:#79c0ff} .h{color:#e3b341;font-weight:bold} .bad{color:#ff7b72} .ok{color:#7ee787} .dim{color:#8b949e} .out{color:#e6edf3}
.band{font:bold 21px/1.3 -apple-system,Helvetica,sans-serif;padding:12px 16px;margin:26px 0 10px;border-radius:6px;color:#0d1117}
.dd{background:#7ee787} .mat{background:#d2a8ff} .both{background:linear-gradient(90deg,#7ee787,#d2a8ff)} .none{background:#8b949e}
.sub{font:bold 17px -apple-system,Helvetica,sans-serif;color:#f0f6fc;margin:20px 0 6px;border-bottom:1px solid #30363d;padding-bottom:4px}
.note{font:15px -apple-system,Helvetica,sans-serif;color:#d2a8ff;margin:8px 0 2px;max-width:1500px}
.flow{font:bold 18px -apple-system,Helvetica,sans-serif;margin:8px 0 10px;color:#c9d1d9}
.flow span{padding:4px 10px;border-radius:5px;color:#0d1117} .fdd{background:#7ee787} .fmat{background:#d2a8ff} .fglue{background:#e3b341}
.shots{display:flex;gap:28px;margin:6px 0 10px} figure{margin:0;width:300px} img{height:600px;border:2px solid #d2a8ff;border-radius:6px}
figcaption{font:14px/1.4 -apple-system,Helvetica,sans-serif;color:#c9d1d9;margin-top:6px}
</style></head><body>
""" + "\n".join(P) + "\n</body></html>\n"
open(os.path.join(D, "evidence.html"), "w").write(doc)
print("evidence.html written")
