"""Turn devdrop's --json result into bug_report.md, the input of
mobile-agent-testers' reproduce mode (briefs/reproduce.md).
Usage: python3 -I feed.py DEVDROP_JSON OUT_MD [--clean-install]
--clean-install: the build went onto a phone without the app (default: it
went over the previous version, versionCode 1, opened once)."""
import json, sys
clean = "--clean-install" in sys.argv
sys.argv = [a for a in sys.argv if a != "--clean-install"]
res = json.load(open(sys.argv[1], encoding="utf-8"))
bad = [r for r in res["results"] if r["result"] == "failed"]
if not bad:
    raise SystemExit("devdrop reported no failure: nothing to reproduce")
r = bad[0]
log = open(r["log"], encoding="utf-8").read().splitlines() if r.get("log") else []
# The app's own crash: AndroidRuntime lines from its FATAL EXCEPTION on, first 8.
start = next((i for i, l in enumerate(log) if "AndroidRuntime" in l and "FATAL EXCEPTION" in l), None)
crash = [] if start is None else [l for l in log[start:] if " AndroidRuntime: " in l][:8]
vc = r['installed']['version_code']
title = f"# App closes at launch (versionCode {vc}, clean install)" if clean else f"# App closes at launch after updating to versionCode {vc}"
build = (f"Build: {r['artifact']}, versionCode {vc}, installed on a phone that did not have the app." if clean
         else f"Build: {r['artifact']}, installed over the previous version (versionCode 1) that had been opened once.")
step1 = "1. The build is already installed." if clean else "1. The new build is already installed over the previous version."
out = [
    title,
    "",
    f"Found by devdrop on {r['manufacturer']} {r['model']}, Android {r['os_version']} (API {r['api']}).",
    build,
    "",
    "## Steps",
    step1,
    "2. Open the app from the launcher.",
    "",
    "## Expected",
    "The app opens its screen.",
    "",
    "## Actual",
    f"devdrop: {r['stage']}: {r['reason']}",
    "",
    "## Crash log (from devdrop's log of that device)",
    "```",
    *crash,
    "```",
]
open(sys.argv[2], "w", encoding="utf-8").write("\n".join(out) + "\n")
print(f"bug_report.md written from devdrop's record for {r['id']}")
